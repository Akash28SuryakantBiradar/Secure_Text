"""
SecureText - Cryptographic Utility Module
=========================================
This module provides beginner-friendly, secure cryptographic operations using
the official Python 'cryptography' library and Fernet authenticated symmetric encryption.

Fernet Specification:
- Symmetric encryption (same secret key for encryption and decryption).
- AES-128 in CBC mode for confidentiality.
- PKCS7 padding.
- HMAC-SHA256 for integrity and authenticity verification.
- 128-bit AES encryption key + 128-bit HMAC signing key (256 bits / 32 bytes total).
- Encoded using URL-safe Base64.
"""

from typing import Tuple
from cryptography.fernet import Fernet, InvalidToken


def generate_key() -> str:
    """
    Generate a cryptographically secure, random Fernet encryption key.

    Returns:
        str: A 32-byte URL-safe base64-encoded secret key as a UTF-8 string.
    """
    key_bytes = Fernet.generate_key()
    return key_bytes.decode("utf-8")


def validate_key(key: str) -> Tuple[bool, str]:
    """
    Validate whether a given string is a valid Fernet secret key.

    Args:
        key (str): The key string to validate.

    Returns:
        Tuple[bool, str]: (True, "") if valid, or (False, error_message) if invalid.
    """
    if not isinstance(key, str):
        return False, "Key must be a string."

    stripped_key = key.strip()
    if not stripped_key:
        return False, "Secret key cannot be empty."

    try:
        # Fernet expects 32 url-safe base64-encoded bytes
        Fernet(stripped_key.encode("utf-8"))
        return True, ""
    except Exception as exc:
        return (
            False,
            "Invalid Fernet key format. A valid key must be 32 URL-safe base64-encoded bytes (44 characters ending with '=').",
        )


def encrypt_message(plaintext: str, key: str) -> str:
    """
    Encrypt a plaintext string using a secret Fernet key.

    Args:
        plaintext (str): The original message to encrypt.
        key (str): The Fernet secret key.

    Raises:
        ValueError: If plaintext is empty, key is invalid, or encryption fails.

    Returns:
        str: The encrypted ciphertext token as a UTF-8 string.
    """
    if plaintext is None or not isinstance(plaintext, str) or not plaintext.strip():
        raise ValueError("Message cannot be empty. Please enter text to encrypt.")

    is_valid, error_msg = validate_key(key)
    if not is_valid:
        raise ValueError(f"Cannot encrypt: {error_msg}")

    try:
        # Convert message string to bytes using UTF-8 encoding
        message_bytes = plaintext.encode("utf-8")
        
        # Initialize Fernet cipher with the secret key
        cipher = Fernet(key.strip().encode("utf-8"))
        
        # Encrypt message bytes into an authenticated Fernet token
        ciphertext_bytes = cipher.encrypt(message_bytes)
        
        # Return ciphertext token as a readable string
        return ciphertext_bytes.decode("utf-8")
    except Exception as exc:
        raise ValueError(f"Encryption failed unexpectedly: {str(exc)}") from exc


def decrypt_message(ciphertext: str, key: str) -> str:
    """
    Decrypt an authenticated Fernet ciphertext token back into plaintext.

    Args:
        ciphertext (str): The encrypted token to decrypt.
        key (str): The matching secret Fernet key used during encryption.

    Raises:
        ValueError: If ciphertext is empty, key is invalid, key is incorrect,
                    or ciphertext was tampered with or corrupted.

    Returns:
        str: The original decrypted plaintext message.
    """
    if ciphertext is None or not isinstance(ciphertext, str) or not ciphertext.strip():
        raise ValueError("Ciphertext cannot be empty. Please enter ciphertext to decrypt.")

    is_valid, error_msg = validate_key(key)
    if not is_valid:
        raise ValueError(f"Cannot decrypt: {error_msg}")

    clean_ciphertext = ciphertext.strip()
    clean_key = key.strip()

    try:
        cipher = Fernet(clean_key.encode("utf-8"))
        # Fernet decrypt verifies HMAC-SHA256 signature and decrypts AES-128-CBC
        decrypted_bytes = cipher.decrypt(clean_ciphertext.encode("utf-8"))
        return decrypted_bytes.decode("utf-8")
    except InvalidToken as exc:
        # InvalidToken is raised if the key is wrong OR if ciphertext was altered
        raise ValueError(
            "Decryption failed. The secret key is incorrect, or the ciphertext has been modified or corrupted."
        ) from exc
    except Exception as exc:
        raise ValueError(
            f"Decryption failed due to invalid ciphertext format: {str(exc)}"
        ) from exc
