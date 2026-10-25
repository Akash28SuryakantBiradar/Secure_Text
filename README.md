# 🛡️ SecureText — Secure Message Encryption and Decryption System

[![Python 3.11](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.40+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![Cryptography](https://img.shields.io/badge/Cryptography-Fernet-0077B6?style=for-the-badge)](https://cryptography.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](LICENSE)

An educational, beginner-friendly, and production-grade cryptography web application built with **Python**, **Streamlit**, and the official **cryptography (Fernet)** library. 

This project demonstrates **authenticated symmetric key cryptography**, allowing users to encrypt private text messages into unreadable ciphertexts and safely decrypt them back into readable plaintext using a verified secret key.

---

## 📑 Table of Contents

- [1. Project Overview](#1-project-overview)
- [2. Problem Statement](#2-problem-statement)
- [3. Objectives](#3-objectives)
- [4. Technologies Used](#4-technologies-used)
- [5. System Requirements](#5-system-requirements)
- [6. Architecture & Data Flow](#6-architecture--data-flow)
- [7. Project Folder Structure](#7-project-folder-structure)
- [8. Installation & Setup (Windows)](#8-installation--setup-windows)
- [9. How to Run the Application](#9-how-to-run-the-application)
- [10. Step-by-Step User Guide](#10-step-by-step-user-guide)
  - [How to Encrypt a Message](#how-to-encrypt-a-message)
  - [How to Decrypt a Message](#how-to-decrypt-a-message)
- [11. Explanation of Project Files](#11-explanation-of-project-files)
- [12. Cryptographic Workflow (Under the Hood)](#12-cryptographic-workflow-under-the-hood)
- [13. Running Automated Tests](#13-running-automated-tests)
- [14. Security Notice & Limitations](#14-security-notice--limitations)
- [15. Future Enhancements](#15-future-enhancements)
- [16. Complete Viva Preparation & FAQ (15 Questions)](#16-complete-viva-preparation--faq-15-questions)

---

## 1. Project Overview

In digital communication, transmitting confidential information (such as passwords, private discussions, or financial tokens) across unencrypted channels poses severe security risks. Eavesdroppers, network snoopers, or malicious middle-men can intercept and tamper with unencrypted messages.

**SecureText** provides an intuitive, interactive web interface where users can:
1. Generate cryptographically strong random secret keys.
2. Encrypt arbitrary text messages into unreadable, authenticated ciphertexts.
3. Download the ciphertext and secret key separately.
4. Upload or enter the secret key to decrypt the ciphertext back into plaintext.
5. Verify integrity: If any part of the ciphertext or key is altered, the application detects tampering and safely rejects decryption with an explicit warning.

---

## 2. Problem Statement

Most beginners in computer science and cybersecurity struggle to bridge the gap between theoretical cryptographic formulas and actual practical software implementations. Many beginner projects make dangerous mistakes:
- Using simple Base64 or Caesar ciphers and mistaking them for encryption.
- Writing flawed custom ciphers that are vulnerable to trivial attacks.
- Failing to authenticate ciphertexts, allowing bit-flipping attacks.

**SecureText** solves this by implementing standard, authenticated symmetric encryption (Fernet) through a clean, transparent web interface designed for demonstration and viva defense.

---

## 3. Objectives

- **Confidentiality:** Scramble sensitive messages so unauthorized observers cannot read the content.
- **Integrity & Authenticity:** Use HMAC-SHA256 authentication tags to detect any tampering or bit modification.
- **Explainability:** Provide clear explanations, architecture diagrams, and viva guides directly inside the app.
- **Zero Third-Party Dependencies:** Runs 100% locally on Windows without any external APIs, databases, or cloud accounts.

---

## 4. Technologies Used

- **Python 3.11+:** Core programming language.
- **Streamlit:** Fast, responsive web application framework for Python.
- **cryptography (Fernet):** Python's gold-standard cryptography library implementing authenticated 128-bit AES in CBC mode with HMAC-SHA256.
- **pytest:** Automated test runner.

---

## 5. System Requirements

- **Operating System:** Windows 10 or Windows 11 (also runs on macOS / Linux).
- **Python Version:** Python 3.9 or higher (Python 3.11 recommended).
- **RAM:** Minimum 2 GB (Streamlit is lightweight).
- **Disk Space:** Less than 50 MB for Python packages.

---

## 6. Architecture & Data Flow

```text
+-----------------------------------------------------------------------+
|                              USER BROWSER                             |
|  - Inputs Plaintext / Ciphertext                                      |
|  - Clicks "Generate Key", "Encrypt", or "Decrypt"                     |
+-----------------------------------------------------------------------+
                                   |
                                   v
+-----------------------------------------------------------------------+
|                         STREAMLIT UI (app.py)                         |
|  - Manages session state and file uploads/downloads                   |
|  - Validates user input before passing to cryptographic functions     |
+-----------------------------------------------------------------------+
                                   |
                                   v
+-----------------------------------------------------------------------+
|                    CRYPTO UTILITY (crypto_utils.py)                   |
|  - Encodes strings to UTF-8 bytes                                     |
|  - Validates key format (32 URL-safe base64 bytes)                    |
|  - Catches and transforms cryptographic exceptions                    |
+-----------------------------------------------------------------------+
                                   |
                                   v
+-----------------------------------------------------------------------+
|                        FERNET SECURITY ENGINE                         |
|  - Confidentiality: AES-128-CBC with PKCS7 padding                    |
|  - Integrity & Authentication: HMAC-SHA256 signature                  |
|  - Randomness: 16-byte cryptographically secure IV                    |
+-----------------------------------------------------------------------+
                                   |
                                   v
+-----------------------------------------------------------------------+
|                                RESULT                                 |
|  - Encryption: Base64 Token ("gAAAAABl-V...")                         |
|  - Decryption: Verified Plaintext Message                             |
|  - Tampering/Wrong Key: Safe InvalidToken Error Alert                 |
+-----------------------------------------------------------------------+
```

---

## 7. Project Folder Structure

```text
SecureText/
│
├── app.py                     # Streamlit frontend & interactive dashboard
├── crypto_utils.py            # Cryptographic functions (encrypt, decrypt, key generation)
├── requirements.txt           # Python dependency requirements
├── README.md                  # Comprehensive documentation and viva preparation
├── .gitignore                 # Excludes cache, virtual environments, and local keys
│
└── tests/
    └── test_crypto_utils.py   # Complete 8-part automated unit test suite
```

---

## 8. Installation & Setup (Windows)

Open **PowerShell** or **Command Prompt** and navigate to the project directory:

```powershell
cd "c:\Users\birad\OneDrive\Desktop\New folder\SecureText"
```

### Step 1: Create a Virtual Environment (Recommended)

```powershell
python -m venv .venv
```

### Step 2: Activate the Virtual Environment

On Windows PowerShell:
```powershell
.venv\Scripts\activate
```
*(If PowerShell shows a script execution error, run: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and then run activate again).*

### Step 3: Install Required Dependencies

```powershell
python -m pip install -r requirements.txt
```

---

## 9. How to Run the Application

With your virtual environment activated, run:

```powershell
python -m streamlit run app.py
```

Streamlit will launch the web server and print:
```text
  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

Open your browser and navigate to **`http://localhost:8501`**.

---

## 10. Step-by-Step User Guide

### How to Encrypt a Message

1. In the left navigation menu, select **🔒 Encrypt Message**.
2. Click **🔑 Generate New Key**. A secure 44-character Fernet key will be created.
3. In the **Original Message (Plaintext)** box, type your private text (e.g., `Hello Akash, this is my private message.`).
4. Click **🛡️ Encrypt Message**.
5. The application displays your scrambled **Ciphertext**.
6. Click **📥 Download Ciphertext (.txt)** to save the encrypted file.
7. Click **🔑 Download Secret Key (.key)** to save your secret key file.
8. *(Optional)* Click **➡️ Transfer to Decrypt Tab** to test decryption immediately!

### How to Decrypt a Message

1. In the left navigation menu, select **🔓 Decrypt Message**.
2. Paste the encrypted ciphertext into the text box.
3. Provide the matching secret key:
   - **Method A:** Paste the 44-character key manually.
   - **Method B:** Click "Upload Key File" and select your `secret.key` file.
4. Click **🔓 Decrypt Message**.
5. If the key matches, the original message appears in the green success card.
6. If the wrong key is entered or a single character in the ciphertext is altered, an error banner appears explaining why decryption was rejected.

---

## 11. Explanation of Project Files

### 1. `crypto_utils.py`
The cryptographic backbone of the system.
- `generate_key()`: Calls `Fernet.generate_key()` to create 32 URL-safe Base64 random bytes, decoded into a Python string.
- `validate_key(key)`: Verifies key length and format.
- `encrypt_message(plaintext, key)`: Converts string to UTF-8 bytes, initializes `Fernet(key)`, runs `cipher.encrypt()`, and decodes the token to a string.
- `decrypt_message(ciphertext, key)`: Initializes `Fernet(key)`, verifies HMAC tag, decrypts payload, and catches `InvalidToken` to prevent crashes.

### 2. `app.py`
The user interface built with Streamlit.
- Configures the dark navy / blue cybersecurity theme.
- Uses `st.session_state` to retain generated keys and ciphertexts during the session.
- Implements 5 distinct tabs: Home, Encrypt, Decrypt, How It Works, and Viva Preparation.
- Never hardcodes or logs keys, and never creates auto-keys during decryption.

### 3. `tests/test_crypto_utils.py`
Automated test suite using `pytest`. Verifies correct encryption, invalid keys, tampered ciphertexts, empty messages, Unicode (Hindi/Marathi/emojis), and large texts.

---

## 12. Cryptographic Workflow (Under the Hood)

### What is Fernet?
Fernet is a symmetric authenticated encryption standard. A Fernet key has **256 bits** (32 bytes):
- **128 bits** are used for AES encryption in CBC mode.
- **128 bits** are used for HMAC signing using SHA-256.

### Why UTF-8 Bytes?
Modern encryption algorithms operate on raw binary **bytes**, not high-level Python Unicode strings. Before encrypting, `message.encode('utf-8')` converts text into bytes. After decrypting, `decrypted_bytes.decode('utf-8')` restores the human-readable string.

### Anatomy of a Fernet Token:
When you encrypt a message, Fernet produces:
$$\text{Token} = \text{Base64}(\text{Version (1B)} \,\|\, \text{Timestamp (8B)} \,\|\, \text{IV (16B)} \,\|\, \text{Ciphertext} \,\|\, \text{HMAC (32B)})$$

If an attacker modifies even a single bit in the token, the HMAC recalculation during decryption fails, raising `cryptography.fernet.InvalidToken`.

---

## 13. Running Automated Tests

Run the test suite using `pytest`:

```powershell
python -m pytest tests/test_crypto_utils.py -v
```

Expected output:
```text
tests/test_crypto_utils.py::TestSecureTextCrypto::test_01_successful_encryption_and_decryption PASSED
tests/test_crypto_utils.py::TestSecureTextCrypto::test_02_empty_message_validation PASSED
tests/test_crypto_utils.py::TestSecureTextCrypto::test_03_wrong_key_handling PASSED
tests/test_crypto_utils.py::TestSecureTextCrypto::test_04_invalid_ciphertext_handling PASSED
tests/test_crypto_utils.py::TestSecureTextCrypto::test_05_modified_ciphertext_rejection PASSED
tests/test_crypto_utils.py::TestSecureTextCrypto::test_06_unicode_indian_languages_and_emojis PASSED
tests/test_crypto_utils.py::TestSecureTextCrypto::test_07_long_text_messages PASSED
tests/test_crypto_utils.py::TestSecureTextCrypto::test_08_invalid_key_handling PASSED

======================== 8 passed in 0.10s =========================
```

---

## 14. Security Notice & Limitations

1. **Key Distribution Challenge:** Because symmetric encryption uses the exact same key for encryption and decryption, sender and receiver must securely share the key out-of-band (e.g., via a secure channel, in person, or via encrypted chat).
2. **Endpoint Vulnerability:** If the host machine running the browser is compromised by malware or a keylogger, memory contents or keys can be intercepted.
3. **In-Memory Storage:** Cryptographic keys and plaintexts exist in computer RAM while the web browser is open.
4. **No Password Derivation in v1:** Requires direct Fernet keys rather than human passwords.

---

## 15. Future Enhancements

1. **Password-Based Key Derivation (PBKDF2 / Argon2):** Allow users to encrypt using a friendly memorable password with salt.
2. **Asymmetric Key Exchange (RSA / ECC):** Enable users to exchange symmetric keys securely over public channels.
3. **File Attachment Encryption:** Support encrypting PDF, Word documents, images, and audio files.
4. **Token Expiration:** Take advantage of Fernet's built-in timestamp to enforce message expiry (TTL).

---

## 16. Complete Viva Preparation & FAQ (15 Questions)

### Q1: What is cryptography?
**Answer:** Cryptography is the science of protecting information by transforming it into an unreadable format so that only authorized parties with the secret key can read it.  
*Example:* Converting "Confidential Pin 1234" into "gAAAAABl..." so an attacker cannot read it.

### Q2: What is plaintext?
**Answer:** Plaintext is the original, unencrypted, readable message before any cryptographic operation.  
*Example:* `"Hello Akash, this is my private message."`

### Q3: What is ciphertext?
**Answer:** Ciphertext is the scrambled, unintelligible output generated by an encryption algorithm using a secret key.  
*Example:* `"gAAAAABl-V9xWk6t..."`

### Q4: What is encryption?
**Answer:** Encryption is the mathematical operation that converts readable plaintext into unreadable ciphertext using a key.  
*Formula:* $\text{Ciphertext} = E(\text{Plaintext}, \text{Key})$

### Q5: What is decryption?
**Answer:** Decryption is the mathematical operation that converts unreadable ciphertext back into readable plaintext using the matching key.  
*Formula:* $\text{Plaintext} = D(\text{Ciphertext}, \text{Key})$

### Q6: What is a cryptographic key?
**Answer:** A cryptographic key is a random sequence of bits used by an algorithm to lock (encrypt) and unlock (decrypt) data. Without the exact key, deciphering the data is computationally infeasible.

### Q7: What is symmetric encryption?
**Answer:** Symmetric encryption is a cipher mechanism where the **exact same key** is used for both encrypting and decrypting the information. Both sender and receiver must possess and safeguard this shared secret.  
*Examples:* AES (Advanced Encryption Standard), DES, Fernet.

### Q8: What is Fernet?
**Answer:** Fernet is an authenticated symmetric encryption standard provided by the Python `cryptography` library. It combines **AES-128-CBC** for encryption with **HMAC-SHA256** for signature verification.

### Q9: What is the difference between encoding and encryption?
**Answer:** 
- **Encoding** transforms data for format compatibility (e.g., Base64, ASCII). It uses **no secret key** and anyone can decode it.
- **Encryption** transforms data to maintain confidentiality. It **requires a secret key** to reverse.

### Q10: What is the difference between hashing and encryption?
**Answer:** 
- **Hashing** is a **one-way** mathematical function that turns arbitrary data into a fixed-length digest (e.g., SHA-256). It cannot be reversed.
- **Encryption** is a **two-way** function designed to be reversed using the correct cryptographic key.

### Q11: Why can the wrong key not decrypt the message successfully?
**Answer:** Fernet computes an HMAC-SHA256 authentication tag using the key. When an incorrect key is provided, the computed HMAC does not match the tag in the token. Fernet aborts immediately and raises `InvalidToken`, preventing garbled or corrupt output.

### Q12: What is authentication in encryption?
**Answer:** Authentication guarantees that ciphertext was created by someone who possesses the authentic secret key, and that the data has not been modified or tampered with in transit.

### Q13: What are the limitations of this project?
**Answer:** 
1. Symmetric key exchange requires a secure out-of-band communication channel.
2. Endpoint vulnerability: malware or screen capture on the user's computer can compromise keys.
3. Sensitive strings exist in local memory during application execution.

### Q14: What improvements could be added in the future?
**Answer:** 
1. Hybrid encryption using RSA/ECC for key distribution.
2. Password-based key derivation using Argon2 or PBKDF2.
3. Multi-file attachment encryption.
4. Auto-expiring tokens using TTL (Time-To-Live).

### Q15: What are the real-world applications of this project?
**Answer:** 
1. End-to-end encrypted messaging systems (Signal, WhatsApp).
2. Encrypted local and cloud backups (preventing unauthorized file inspection).
3. Database sensitive field protection (encrypting credit card numbers, passwords, medical records).
4. Secure password managers.

---

## 👨‍💻 Author & Academic Viva Notes
- **Project Name:** SecureText
- **Built for:** Cryptography Demonstration, Technical Interviews, and Academic Viva.
- **Core Principle:** Authenticated symmetric encryption using standard, peer-reviewed libraries.
