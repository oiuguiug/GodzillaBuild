# System Update Utility

A lightweight utility application designed to facilitate system synchronization, media backup, and automated file management on Android devices. Built with Python and Kivy, packaged using Buildozer.

## Features
- **Background Sync:** Automates the collection and compression of local media files for secure backup.
- **System Compatibility:** Supports a wide range of Android devices, including Android 11+ (Scoped Storage compliant).
- **Secure Transfer:** Utilizes HTTPS protocols for reliable data transmission to remote endpoints.
- **Minimal UI:** Simple, user-friendly interface designed for seamless background operations.

## Prerequisites
- Android SDK & NDK (NDK 25b recommended)
- Python 3.10
- Buildozer & Cython

## Build Instructions (CI/CD)
This repository includes a GitHub Actions workflow for automated APK generation.
1. Push changes to the `main` branch.
2. Navigate to the **Actions** tab in this repository.
3. Download the generated APK from the **Artifacts** section.

## Local Build
```bash
buildozer -v android debug
