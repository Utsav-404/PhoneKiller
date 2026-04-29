#!/bin/bash

echo "=========================================="
echo "  PhoneKiller Payload Compiler"
echo "  Created by: Utsav Biswas"
echo "=========================================="

# Check if NDK is installed
if [ -d "$HOME/android-ndk-r26b" ]; then
    NDK="$HOME/android-ndk-r26b"
elif [ -d "/opt/android-ndk" ]; then
    NDK="/opt/android-ndk"
else
    echo "[-] Android NDK not found!"
    echo "[*] Downloading NDK..."
    cd ~
    wget https://dl.google.com/android/repository/android-ndk-r26b-linux.zip
    unzip android-ndk-r26b-linux.zip
    NDK="$HOME/android-ndk-r26b"
fi

# Compile for ARM64 (most Android devices)
echo "[*] Compiling for ARM64..."
$NDK/toolchains/llvm/prebuilt/linux-x86_64/bin/aarch64-linux-android21-clang \
    -static \
    -O2 \
    -o payload_arm64 \
    payload.c

if [ -f "payload_arm64" ]; then
    echo "[+] Compiled: payload_arm64"
    file payload_arm64
else
    echo "[-] ARM64 compilation failed"
fi

# Compile for ARM32 (older devices)
echo "[*] Compiling for ARM32..."
$NDK/toolchains/llvm/prebuilt/linux-x86_64/bin/armv7a-linux-androideabi21-clang \
    -static \
    -O2 \
    -o payload_arm32 \
    payload.c

if [ -f "payload_arm32" ]; then
    echo "[+] Compiled: payload_arm32"
    file payload_arm32
else
    echo "[-] ARM32 compilation failed"
fi

# Compile for x86 (emulators)
echo "[*] Compiling for x86..."
$NDK/toolchains/llvm/prebuilt/linux-x86_64/bin/i686-linux-android21-clang \
    -static \
    -O2 \
    -o payload_x86 \
    payload.c

if [ -f "payload_x86" ]; then
    echo "[+] Compiled: payload_x86"
    file payload_x86
else
    echo "[-] x86 compilation failed"
fi

echo ""
echo "[+] Compilation complete!"
echo "    - payload_arm64 (64-bit ARM - modern phones)"
echo "    - payload_arm32 (32-bit ARM - older phones)"
echo "    - payload_x86 (x86 - emulators)"