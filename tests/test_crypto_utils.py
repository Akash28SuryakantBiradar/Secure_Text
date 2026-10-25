"""
SecureText - Unit Tests for Cryptographic Utility Functions
===========================================================
This test suite verifies the correctness, security, and edge-case behavior
of the encryption, decryption, and key validation functions in crypto_utils.py.

Test Coverage:
1. Successful encryption and decryption.
2. Empty-message validation.
3. Wrong-key handling (rejection of incorrect keys).
4. Invalid ciphertext handling.
5. Modified ciphertext rejection (tampered token detection).
6. Unicode text, including Indian languages and emojis.
7. Long text messages.
8. Invalid key handling (malformed, short, empty keys).
"""

import pytest
import sys
import os

# Add parent directory to sys.path so we can import crypto_utils
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from crypto_utils import (
    generate_key,
    validate_key,
    encrypt_message,
    decrypt_message,
)


class TestSecureTextCrypto:
    """Test suite for SecureText cryptographic functions."""

    def test_01_successful_encryption_and_decryption(self):
        """Test standard encryption and subsequent decryption with matching key."""
        original_message = "Hello Akash, this is my private message."
        key = generate_key()

        # Encrypt
        ciphertext = encrypt_message(original_message, key)
        assert ciphertext != original_message
        assert len(ciphertext) > len(original_message)

        # Decrypt
        decrypted_message = decrypt_message(ciphertext, key)
        assert decrypted_message == original_message

    def test_02_empty_message_validation(self):
        """Test that empty, whitespace-only, or None messages are rejected."""
        key = generate_key()

        with pytest.raises(ValueError, match="Message cannot be empty"):
            encrypt_message("", key)

        with pytest.raises(ValueError, match="Message cannot be empty"):
            encrypt_message("     ", key)

        with pytest.raises(ValueError, match="Message cannot be empty"):
            encrypt_message(None, key)

    def test_03_wrong_key_handling(self):
        """Test that decrypting with a different valid key fails securely."""
        message = "Confidential financial report for Q4"
        key_1 = generate_key()
        key_2 = generate_key()

        assert key_1 != key_2

        ciphertext = encrypt_message(message, key_1)

        # Decrypting with key_2 should fail
        with pytest.raises(ValueError, match="Decryption failed"):
            decrypt_message(ciphertext, key_2)

    def test_04_invalid_ciphertext_handling(self):
        """Test that malformed or non-Fernet ciphertext strings are rejected."""
        key = generate_key()

        # Completely random junk string
        with pytest.raises(ValueError, match="Decryption failed"):
            decrypt_message("this_is_not_a_valid_fernet_token", key)

        # Empty ciphertext
        with pytest.raises(ValueError, match="Ciphertext cannot be empty"):
            decrypt_message("", key)

        with pytest.raises(ValueError, match="Ciphertext cannot be empty"):
            decrypt_message("   ", key)

    def test_05_modified_ciphertext_rejection(self):
        """
        Test that tampering with even a single character in the ciphertext
        causes Fernet's HMAC authentication check to fail.
        """
        original_message = "Transfer $1,000 to Alice"
        key = generate_key()
        ciphertext = encrypt_message(original_message, key)

        # Tamper with the ciphertext by flipping a character in the middle
        mid = len(ciphertext) // 2
        tampered_char = "A" if ciphertext[mid] != "A" else "B"
        tampered_ciphertext = (
            ciphertext[:mid] + tampered_char + ciphertext[mid + 1 :]
        )

        with pytest.raises(ValueError, match="Decryption failed"):
            decrypt_message(tampered_ciphertext, key)

    def test_06_unicode_indian_languages_and_emojis(self):
        """
        Test handling of complex Unicode strings including Hindi, Marathi,
        Tamil, Telugu, Kannada, Gujarati, and emojis.
        """
        key = generate_key()
        test_phrases = [
            "नमस्ते आकाश, यह एक गुप्त संदेश है। 🛡️🔐",
            "नमस्कार! हा अत्यंत सुरक्षित संदेश आहे. 🇮🇳",
            "வணக்கம் ஆகாஷ், இது ஒரு ரகசிய செய்தி! 🔒✨",
            "నమస్కారం! ఇది రహస్య సందేశం 🚀",
            "Special characters: !@#$%^&*()_+-=[]{}|;':\",./<>?`~",
            "Mix: English + हिंदी + Emojis 🔐🛡️⚡🎉✨",
        ]

        for phrase in test_phrases:
            ciphertext = encrypt_message(phrase, key)
            decrypted = decrypt_message(ciphertext, key)
            assert decrypted == phrase, f"Failed for phrase: {phrase}"

    def test_07_long_text_messages(self):
        """Test encryption and decryption of large, multi-paragraph text."""
        key = generate_key()
        paragraphs = [
            f"Paragraph {i}: Cryptography is the practice and study of techniques for secure communication in the presence of adversarial third parties. Modern cryptography heavily relies on mathematical theory and computer science practice."
            for i in range(100)
        ]
        long_message = "\n\n".join(paragraphs)

        assert len(long_message) > 20000

        ciphertext = encrypt_message(long_message, key)
        decrypted = decrypt_message(ciphertext, key)
        assert decrypted == long_message
        assert len(decrypted) == len(long_message)

    def test_08_invalid_key_handling(self):
        """Test that invalid keys (empty, too short, corrupted) are rejected during both encrypt and decrypt."""
        message = "Test message"
        invalid_keys = [
            "",
            "   ",
            "short_key",
            "12345",
            "ThisKeyIsNot32BytesUrlSafeBase64Encoded!!=",
            "gAAAAABl-InvalidKeyLength==",
        ]

        for bad_key in invalid_keys:
            # Key validation helper
            is_valid, msg = validate_key(bad_key)
            assert is_valid is False
            assert len(msg) > 0

            # Encrypt should reject
            with pytest.raises(ValueError, match="Cannot encrypt"):
                encrypt_message(message, bad_key)

            # Decrypt should reject
            with pytest.raises(ValueError, match="Cannot decrypt"):
                decrypt_message("dummy_ciphertext", bad_key)
