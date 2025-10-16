# ChaCha20 File Encryptor

This project is a simple file encryption and decryption tool.  
It uses the **ChaCha20-Poly1305** algorithm for strong and safe encryption.

## Features
- Encrypt and decrypt files easily  
- Uses ChaCha20-Poly1305 for secure encryption  
- Supports extra data for verification (AAD)  
- Creates and loads encryption keys automatically  

## How It Works
1. The program creates a 32-byte key (`secret.key`).  
2. It encrypts files with a random 12-byte number (nonce).  
3. It saves the encrypted data so you can decrypt it later.

##  How To Use
Run the program with:
```bash
python ChaCha20-File-Encryptor.py
