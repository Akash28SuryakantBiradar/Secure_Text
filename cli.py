"""
SecureText - Command-Line Interface (CLI)
=========================================
Run SecureText directly inside your terminal or console without needing a web browser.
"""

import sys
import os

# Ensure Windows console supports UTF-8 characters and emojis
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
        sys.stderr.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

from crypto_utils import generate_key, validate_key, encrypt_message, decrypt_message


def print_banner():
    print("=" * 60)
    print(" 🛡️  SecureText — Terminal Cryptography Console")
    print("    Authenticated Symmetric Encryption (Fernet AES-128)")
    print("=" * 60)


def run_demo():
    print("\n>>> RUNNING LIVE DEMONSTRATION RIGHT HERE <<<\n")
    
    # 1. Key Generation
    print("[1] Generating Secure 256-bit Fernet Key...")
    key = generate_key()
    print(f"    Secret Key: {key}")
    
    # 2. Encryption
    message = "Hello Akash, this is my private message."
    print(f"\n[2] Original Plaintext Message:\n    \"{message}\"")
    
    ciphertext = encrypt_message(message, key)
    print(f"\n[3] Encrypted Ciphertext (AES-128-CBC + HMAC-SHA256):\n    {ciphertext}")
    
    # 3. Decryption with Correct Key
    print(f"\n[4] Decrypting with the MATCHING Key...")
    decrypted = decrypt_message(ciphertext, key)
    print(f"    Restored Plaintext:\n    \"{decrypted}\"")
    assert decrypted == message
    print("    Status: [SUCCESS] Decryption matches original plaintext!")
    
    # 4. Decryption with Wrong Key
    print(f"\n[5] Testing Security: Decrypting with an INCORRECT Key...")
    wrong_key = generate_key()
    print(f"    Wrong Key:  {wrong_key}")
    try:
        decrypt_message(ciphertext, wrong_key)
        print("    Status: [FAILED] Should have rejected wrong key!")
    except ValueError as e:
        print(f"    Caught Safe Error: {e}")
        print("    Status: [PROTECTED] Wrong key safely rejected!")
        
    # 5. Tampered Ciphertext
    print(f"\n[6] Testing Integrity: Decrypting TAMPERED Ciphertext...")
    # Change a character in the ciphertext
    mid = len(ciphertext) // 2
    tampered_char = "X" if ciphertext[mid] != "X" else "Y"
    tampered_token = ciphertext[:mid] + tampered_char + ciphertext[mid+1:]
    try:
        decrypt_message(tampered_token, key)
        print("    Status: [FAILED] Should have detected tampering!")
    except ValueError as e:
        print(f"    Caught Safe Error: {e}")
        print("    Status: [PROTECTED] Tampering detected and rejected!")

    # 6. Unicode / Indian Languages & Emojis
    print(f"\n[7] Testing Unicode & Indian Language Support...")
    hindi_msg = "नमस्ते आकाश, यह एक अत्यंत सुरक्षित संदेश है! 🛡️🔐"
    hindi_ct = encrypt_message(hindi_msg, key)
    hindi_dec = decrypt_message(hindi_ct, key)
    print(f"    Original Hindi:   {hindi_msg}")
    print(f"    Decrypted Output: {hindi_dec}")
    assert hindi_dec == hindi_msg
    print("    Status: [SUCCESS] Full UTF-8 Unicode support verified!")

    print("\n" + "=" * 60)
    print(" All cryptographic operations executed successfully!")
    print("=" * 60 + "\n")


def interactive_menu():
    print_banner()
    current_key = ""
    
    while True:
        print("\nPlease select an option:")
        print(" 1. Generate New Secret Key")
        print(" 2. Encrypt a Plaintext Message")
        print(" 3. Decrypt a Ciphertext Token")
        print(" 4. Run Automated Cryptographic Demonstration")
        print(" 5. Exit")
        
        choice = input("\nEnter choice (1-5): ").strip()
        
        if choice == "1":
            current_key = generate_key()
            print(f"\n[+] Generated New Key:\n    {current_key}")
            print("    (Keep this secret!)")
            
        elif choice == "2":
            msg = input("\nEnter plaintext message: ").strip()
            if not msg:
                print("[-] Error: Message cannot be empty.")
                continue
                
            if not current_key:
                use_gen = input("No active key in memory. Generate one now? (y/n): ").strip().lower()
                if use_gen == 'y':
                    current_key = generate_key()
                    print(f"[+] Generated Key: {current_key}")
                else:
                    k_input = input("Enter your secret key: ").strip()
                    is_valid, err = validate_key(k_input)
                    if not is_valid:
                        print(f"[-] Error: {err}")
                        continue
                    current_key = k_input
                    
            try:
                ct = encrypt_message(msg, current_key)
                print(f"\n[+] Encrypted Ciphertext:\n{ct}")
            except Exception as e:
                print(f"[-] Encryption failed: {e}")
                
        elif choice == "3":
            ct = input("\nEnter encrypted ciphertext: ").strip()
            if not ct:
                print("[-] Error: Ciphertext cannot be empty.")
                continue
            k = input("Enter secret key: ").strip()
            if not k:
                print("[-] Error: Secret key cannot be empty.")
                continue
            try:
                pt = decrypt_message(ct, k)
                print(f"\n[+] Decrypted Plaintext:\n\"{pt}\"")
            except Exception as e:
                print(f"[-] Decryption error: {e}")
                
        elif choice == "4":
            run_demo()
            
        elif choice == "5":
            print("\nExiting SecureText CLI. Goodbye!\n")
            break
        else:
            print("[-] Invalid selection. Please enter 1 to 5.")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in ("--demo", "-d"):
        run_demo()
    else:
        # Default to running the full demonstration if piped or run directly
        if not sys.stdin.isatty():
            run_demo()
        else:
            interactive_menu()
