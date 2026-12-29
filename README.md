# 📱 Virtual Mobile Studio

Run and manage a virtual Android phone on your PC using the official Android Emulator: check your PC, choose 1–16 GB RAM, generate AVD commands and launch safely.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Copyright](https://img.shields.io/badge/Copyright-All%20Rights%20Reserved-red?style=for-the-badge)

## ⚠️ Honest limits
This is a professional launcher/manager and configuration tool. It does not contain Android, iOS, Windows or macOS. You must install the official emulator/hypervisor and use operating-system images you are licensed to use. iOS cannot legally/practically be virtualized on a Windows PC; iPhone cannot run a virtual Android phone; macOS may only be virtualized on Apple hardware under Apple's licence.

## ⚡ Terminal Mode — computer terminal-এর ভিতরে Android, third-party viewer ছাড়া

Latest Android (API বেছে নেওয়া যায়), RAM 1–16 GB:

```bash
git clone https://github.com/talha441/virtual-mobile-studio.git
```

```bash
cd virtual-mobile-studio
```

```bash
python virtualmobile.py --terminal --ram 8 --api 35
```

Android headless চলবে আর `adb shell` দিয়ে Android-এর terminal সরাসরি এই terminal-এর ভিতরেই open হবে। Android-এর graphical screen terminal-এর ভিতরে আসা সম্ভব না — screen চাইলে `--launch` দিয়ে emulator window। আগে Android Studio/SDK install লাগবে।

## 🚀 Usage
```bash
python virtualmobile.py --check --name CyberPhone --ram 8
python virtualmobile.py --launch --ram 8
```

## 🧪 Tests
```bash
python -m unittest discover -s tests -v
```


## 📘 Run Guide / চালানোর গাইডলাইন

### Requirements
- Python 3.10 or newer
- No extra packages to install (standard library only)

### Step 1 — Download
Click **Code → Download ZIP** on GitHub, then unzip the folder. Or clone:
```bash
git clone <this-repository-url>
cd <repository-folder>
```

### Step 2 — Run
Use the exact command in the **Usage** section above. On Windows use `python`, on Mac/Linux/Termux use `python3` if `python` does not work.

### Step 3 — Test (optional, proves it works)
```bash
python -m unittest discover -s tests -v
```
All tests should show **OK**.


### Extra install for this tool
- Install **Android Studio** (includes Android Emulator, SDK, adb): https://developer.android.com/studio
- In SDK Manager install a system image, then create the AVD with the commands from `--check` plan output.
- Enable virtualization (VT-x/AMD-V) in BIOS and keep at least the chosen RAM free.

### Troubleshooting
- **Python not found:** install Python from python.org and tick “Add Python to PATH”.
- **Permission error:** run from your own user folder, not a system folder.
- **Network tools:** check internet connection and that the website/API is online.
- **Safety:** only scan/test your own website, app, files or systems you have written permission to test.

### সাহায্য
সমস্যা হলে GitHub-এ Issue খুলুন: https://github.com/talha441

## © Copyright
Copyright © 2026 Abu Talha — Cyber Solution BD. **All Rights Reserved.**

## 📖 বিস্তারিত গাইডলাইন / Detailed Guideline

### আগে যা install লাগবে / Prerequisites
- **Python 3.10+** — computer: https://www.python.org/downloads/ ; মোবাইলে Termux (F-Droid থেকে), তারপর:
```bash
pkg install python git -y
```
- আর কোনো package লাগবে না (standard library only), যদি উপরে অন্য কিছু না বলা থাকে।

### Step 1 — Download
```bash
git clone https://github.com/talha441/virtual-mobile-studio.git
```

### Step 2 — Folder-এ ঢোকো
```bash
cd virtual-mobile-studio
```

### Step 3 — Run করো
```bash
python virtualmobile.py --help
```
Help দেখে নিজের দরকারমতো command দাও। উপরের Usage-এ ready example দেওয়া আছে। Windows-এ `python`, Mac/Linux/Termux-এ কাজ না করলে `python3`।

### Step 4 — Test
```bash
python -m unittest discover -s tests -v
```
`OK` আসলে সব ঠিক।

### সমস্যা হলে / Troubleshooting
- `python not found` → Python install করো; Termux-এ `pkg install python -y`
- `git not found` → Termux-এ `pkg install git -y`; computer-এ https://git-scm.com
- তবু সমস্যা হলে এই repo-র **Issues**-এ screenshot দিয়ে লেখো।
