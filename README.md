# Custom Data Encryption & Decryption Tool

A secure, Python-based Command Line Interface (CLI) application designed to encrypt and decrypt text data using a custom cryptographic algorithm.

## How the Custom Algorithm Works
Instead of relying purely on standard Base64 encoding, this tool uses a multi-layered custom logic:
1. **Key-Based Character Shifting:** It takes a user-defined password/key. Based on the characters of the key, it calculates a dynamic shift value for each character of the plain text.
2. **XOR Operation:** After shifting, an XOR bitwise operation (`^ 5`) is applied to each character to alter its binary structure.
3. **Obfuscation:** Finally, the modified string is encoded into Base64 format so it becomes completely non-readable to human eyes.
4. **Reversible Logic:** The decryption process reverses these steps exactly (Base64 Decode -> Reverse XOR -> Reverse Shift) using the correct secret key to retrieve the original text.

## Features
- Secure Custom Encryption & Decryption
- Password / Key-based protection (Bonus Feature)
- Robust File Handling (Saves and Loads data via JSON)
- Complete Error Handling (Prevents crashes on invalid keys or missing files)

## How to Run
1. Open your terminal in the project directory.
2. Run the following command:
   ```bash
   python crypto_tool.py