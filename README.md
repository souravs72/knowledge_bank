# knowledge_bank

Personal notes, scripts, and reusable setup guides.

## Contents

| File / Folder | Description |
|---------------|-------------|
| [`setup-react-native-dev.sh`](./setup-react-native-dev.sh) | One-shot Ubuntu 24.04 setup for React Native Android development |
| [`erpnext-accounting/`](./erpnext-accounting/) | ERPNext Accounting module guides (beginner to pro) |

### ERPNext Accounting guides

| File | Description |
|------|-------------|
| [`ERPNext-Accounting-Master-Guide.md`](./erpnext-accounting/ERPNext-Accounting-Master-Guide.md) | Part 1 — concepts, terms, module map, transactions, reports, glossary |
| [`ERPNext-Accounting-Workbook-Part2.md`](./erpnext-accounting/ERPNext-Accounting-Workbook-Part2.md) | Part 2 — scenarios, UI walkthroughs, exercises with answers |

Based on the ERPNext codebase and [official docs](https://docs.erpnext.com/docs/user/manual/en/accounts).

---

## `setup-react-native-dev.sh`

Automates the full Android/React Native development environment on **Ubuntu 24.04**.

### What it does

1. **Installs system packages** (requires `sudo`)
   - JDK 17, build tools, 32-bit libs for Android tooling
   - `adb`, `fastboot`, QEMU/KVM for emulator acceleration

2. **Configures hardware acceleration**
   - Adds your user to the `kvm` and `plugdev` groups so the Android emulator runs fast

3. **Installs Android Studio** via Snap (if not already installed)

4. **Installs Node.js 22 LTS** via nvm (recommended for React Native 0.78+)

5. **Downloads and configures the Android SDK** at `~/Android/Sdk`
   - Command-line tools
   - Platform Tools (`adb`)
   - Android API 35 platform
   - Build Tools 35.0.0
   - NDK 27.1.12297006
   - Android Emulator
   - Google Play system image (x86_64)

6. **Creates a test emulator**
   - AVD name: `Pixel_7_API_35`
   - Device profile: Pixel 7, Android API 35

7. **Writes environment variables** to `~/.bashrc`
   - `JAVA_HOME`
   - `ANDROID_HOME` / `ANDROID_SDK_ROOT`
   - Paths for emulator, platform-tools, and sdkmanager

8. **Records completion** in `~/.config/react-native-dev-setup.done` so re-runs are safe

### Prerequisites

- Ubuntu 24.04 (or similar Debian-based distro)
- Internet connection
- `sudo` access
- [nvm](https://github.com/nvm-sh/nvm) installed (for Node.js step)
- CPU virtualization enabled in BIOS (for fast emulator)

### Usage

```bash
git clone https://github.com/souravs72/knowledge_bank.git
cd knowledge_bank
chmod +x setup-react-native-dev.sh
./setup-react-native-dev.sh
```

After it finishes:

```bash
# Reload shell config (or open a new terminal)
source ~/.bashrc

# Optional: log out and back in so kvm group membership applies

# Verify setup
npx react-native doctor

# Start emulator
emulator -avd Pixel_7_API_35

# In your React Native project
npm install
npm start          # Metro bundler
npm run android    # Build and run on emulator/device
```

### What it does NOT do

- **iOS development** — requires macOS and Xcode
- **Release signing** — you still need `android/app/key.properties` and a keystore from your team for Play Store builds
- **Install project dependencies** — run `npm install` inside your React Native app separately

### Test APK for local testing

Debug builds use `debug.keystore` and do not need the production keystore. If Gradle fails because `key.properties` is missing, create a local file for testing:

```properties
# android/app/key.properties
MYAPP_UPLOAD_STORE_FILE=debug.keystore
MYAPP_UPLOAD_KEY_ALIAS=androiddebugkey
MYAPP_UPLOAD_STORE_PASSWORD=android
MYAPP_UPLOAD_KEY_PASSWORD=android
```

Then build:

```bash
cd android && ./gradlew assembleDebug
# Output: android/app/build/outputs/apk/debug/app-debug.apk
```

### Target stack

Written for React Native **0.78** projects using:

- `compileSdkVersion 35`
- `buildToolsVersion 35.0.0`
- `ndkVersion 27.1.12297006`
- JDK 17

Adjust SDK package versions in the script if your project uses different values.
