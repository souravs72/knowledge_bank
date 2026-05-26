#!/usr/bin/env bash
# React Native / Android native development setup for Ubuntu 24.04
# Tested with React Native 0.78 (compileSdk 35, NDK 27.1.12297006, JDK 17)
#
# Usage:
#   chmod +x setup-react-native-dev.sh
#   ./setup-react-native-dev.sh

set -euo pipefail

ANDROID_SDK_ROOT="${ANDROID_SDK_ROOT:-$HOME/Android/Sdk}"
CMDLINE_TOOLS_ZIP="commandlinetools-linux-11076708_latest.zip"
CMDLINE_TOOLS_URL="https://dl.google.com/android/repository/${CMDLINE_TOOLS_ZIP}"
MARKER_FILE="$HOME/.config/react-native-dev-setup.done"

log() { printf '\n==> %s\n' "$*"; }

if [[ -f "$MARKER_FILE" ]]; then
  log "Setup marker found at $MARKER_FILE"
  log "Re-running to ensure SDK components and env are up to date."
fi

log "Installing system packages (requires sudo)..."
sudo apt-get update -qq
sudo apt-get install -y \
  openjdk-17-jdk \
  unzip zip curl wget git \
  build-essential \
  libc6-dev \
  lib32stdc++6 lib32z1 \
  qemu-kvm libvirt-daemon-system libvirt-clients bridge-utils \
  adb fastboot \
  libgl1-mesa-dev

log "Adding user to kvm and plugdev groups for fast Android emulator..."
sudo usermod -aG kvm,plugdev "$USER" || true

log "Installing Android Studio (snap)..."
if ! snap list android-studio >/dev/null 2>&1; then
  sudo snap install android-studio --classic
else
  log "Android Studio already installed via snap."
fi

log "Installing Node.js 22 LTS via nvm (stable for React Native)..."
export NVM_DIR="$HOME/.nvm"
# shellcheck disable=SC1090
[ -s "$NVM_DIR/nvm.sh" ] && . "$NVM_DIR/nvm.sh"
if command -v nvm >/dev/null 2>&1; then
  nvm install 22
  nvm alias default 22
  nvm use 22
else
  log "nvm not found; skipping Node install. Ensure Node >= 18 is active."
fi

log "Setting up Android SDK at $ANDROID_SDK_ROOT..."
mkdir -p "$ANDROID_SDK_ROOT/cmdline-tools"

if [[ ! -d "$ANDROID_SDK_ROOT/cmdline-tools/latest/bin" ]]; then
  TMP_DIR="$(mktemp -d)"
  curl -fsSL "$CMDLINE_TOOLS_URL" -o "$TMP_DIR/$CMDLINE_TOOLS_ZIP"
  unzip -q "$TMP_DIR/$CMDLINE_TOOLS_ZIP" -d "$TMP_DIR"
  rm -rf "$ANDROID_SDK_ROOT/cmdline-tools/latest"
  mv "$TMP_DIR/cmdline-tools" "$ANDROID_SDK_ROOT/cmdline-tools/latest"
  rm -rf "$TMP_DIR"
fi

export ANDROID_HOME="$ANDROID_SDK_ROOT"
export ANDROID_SDK_ROOT="$ANDROID_SDK_ROOT"
export PATH="$PATH:$ANDROID_SDK_ROOT/cmdline-tools/latest/bin:$ANDROID_SDK_ROOT/platform-tools:$ANDROID_SDK_ROOT/emulator"

JAVA_HOME_PATH="$(dirname "$(dirname "$(readlink -f "$(command -v javac)")")")"
export JAVA_HOME="$JAVA_HOME_PATH"

log "Accepting Android SDK licenses..."
yes | sdkmanager --licenses >/dev/null || yes | sdkmanager --licenses

log "Installing Android SDK packages..."
sdkmanager --install \
  "platform-tools" \
  "platforms;android-35" \
  "build-tools;35.0.0" \
  "ndk;27.1.12297006" \
  "emulator" \
  "system-images;android-35;google_apis_playstore;x86_64"

log "Creating Android Virtual Device (Pixel 7, API 35)..."
if ! avdmanager list avd 2>/dev/null | grep -q "Pixel_7_API_35"; then
  echo "no" | avdmanager create avd \
    -n Pixel_7_API_35 \
    -k "system-images;android-35;google_apis_playstore;x86_64" \
    -d pixel_7 \
    --force
else
  log "AVD Pixel_7_API_35 already exists."
fi

ENV_BLOCK='# --- React Native / Android development ---'
BASHRC="$HOME/.bashrc"

if ! grep -q "$ENV_BLOCK" "$BASHRC" 2>/dev/null; then
  log "Writing environment variables to $BASHRC..."
  cat >>"$BASHRC" <<EOF

$ENV_BLOCK
export JAVA_HOME="$JAVA_HOME_PATH"
export ANDROID_HOME="\$HOME/Android/Sdk"
export ANDROID_SDK_ROOT="\$ANDROID_HOME"
export PATH="\$PATH:\$ANDROID_HOME/emulator"
export PATH="\$PATH:\$ANDROID_HOME/platform-tools"
export PATH="\$PATH:\$ANDROID_HOME/cmdline-tools/latest/bin"
export PATH="\$PATH:/snap/bin"
# End React Native / Android development
EOF
else
  log "Environment block already present in $BASHRC"
fi

mkdir -p "$(dirname "$MARKER_FILE")"
date -Iseconds >"$MARKER_FILE"

log "Setup complete."
log "IMPORTANT: Log out and back in (or run: newgrp kvm) so kvm group membership applies."
log "Then verify with:"
log "  source ~/.bashrc && npx react-native doctor"
