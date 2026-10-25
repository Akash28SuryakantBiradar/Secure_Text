"""
SecureText - Secure Message Encryption and Decryption System
============================================================
Streamlit Web Application
-------------------------
A clean, modern, cybersecurity-themed application demonstrating authenticated
symmetric encryption and decryption using Python's 'cryptography' Fernet module.

Designed for beginners, college viva demonstrations, and technical interviews.
"""

import streamlit as st
from crypto_utils import (
    generate_key,
    validate_key,
    encrypt_message,
    decrypt_message,
)

# -----------------------------------------------------------------------------
# 1. PAGE CONFIGURATION & THEME STYLING
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="SecureText — Cryptography System",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for Dark Navy & Blue Cybersecurity Theme
CUSTOM_CSS = """
<style>
    /* Global styles */
    .stApp {
        background: linear-gradient(135deg, #0b132b 0%, #1c2541 50%, #0b132b 100%);
        color: #e2e8f0;
        font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif;
    }

    /* Headings */
    h1, h2, h3, h4, h5, h6 {
        color: #48cae4 !important;
        font-weight: 600 !important;
        letter-spacing: -0.5px;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #0d1b2a !important;
        border-right: 1px solid #1f2d3d;
    }

    /* Card styling */
    .cyber-card {
        background: rgba(28, 37, 65, 0.7);
        border: 1px solid #3a506b;
        border-radius: 10px;
        padding: 20px;
        margin-bottom: 20px;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
    }

    .cyber-card-highlight {
        background: rgba(11, 19, 43, 0.85);
        border-left: 4px solid #48cae4;
        border-radius: 6px;
        padding: 16px;
        margin: 14px 0;
    }

    /* Warning box */
    .cyber-warning {
        background: rgba(120, 53, 15, 0.25);
        border: 1px solid #f59e0b;
        border-left: 5px solid #f59e0b;
        color: #fef3c7;
        padding: 14px 18px;
        border-radius: 8px;
        font-size: 0.95rem;
        margin: 15px 0;
    }

    /* Success box */
    .cyber-success {
        background: rgba(6, 78, 59, 0.35);
        border: 1px solid #10b981;
        border-left: 5px solid #10b981;
        color: #d1fae5;
        padding: 14px 18px;
        border-radius: 8px;
        font-size: 0.95rem;
        margin: 15px 0;
    }

    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #0077b6 0%, #0096c7 100%) !important;
        color: white !important;
        font-weight: 600 !important;
        border: 1px solid #48cae4 !important;
        border-radius: 6px !important;
        padding: 8px 20px !important;
        transition: all 0.2s ease-in-out !important;
    }

    .stButton > button:hover {
        background: linear-gradient(135deg, #0096c7 0%, #48cae4 100%) !important;
        color: #0b132b !important;
        box-shadow: 0 0 12px rgba(72, 202, 228, 0.5) !important;
    }

    /* Text areas and inputs */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        background-color: #111d33 !important;
        color: #f8fafc !important;
        border: 1px solid #3a506b !important;
        border-radius: 6px !important;
    }

    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: #48cae4 !important;
        box-shadow: 0 0 6px rgba(72, 202, 228, 0.4) !important;
    }

    /* Pill Badges */
    .badge {
        display: inline-block;
        padding: 3px 10px;
        border-radius: 12px;
        font-size: 0.82rem;
        font-weight: 600;
        margin-right: 6px;
    }
    .badge-blue { background-color: #0077b6; color: #ffffff; }
    .badge-green { background-color: #059669; color: #ffffff; }
    .badge-amber { background-color: #d97706; color: #ffffff; }
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 2. SESSION STATE INITIALIZATION
# -----------------------------------------------------------------------------
if "encryption_key" not in st.session_state:
    st.session_state.encryption_key = ""

if "encrypted_ciphertext" not in st.session_state:
    st.session_state.encrypted_ciphertext = ""

if "decrypt_ciphertext_input" not in st.session_state:
    st.session_state.decrypt_ciphertext_input = ""

if "decrypt_key_input" not in st.session_state:
    st.session_state.decrypt_key_input = ""


# -----------------------------------------------------------------------------
# 3. SIDEBAR NAVIGATION
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown("## 🛡️ SecureText")
    st.markdown(
        "**Cryptography & Security System**  \n"
        "<span class='badge badge-blue'>Python 3.11</span> "
        "<span class='badge badge-green'>Fernet AES-128</span>",
        unsafe_allow_html=True,
    )
    st.markdown("---")

    nav_selection = st.radio(
        "Navigation Menu:",
        [
            "🏠 Home",
            "🔒 Encrypt Message",
            "🔓 Decrypt Message",
            "⚙️ How It Works",
            "🎓 Viva Preparation",
        ],
        index=0,
    )

    st.markdown("---")
    st.markdown("### 📌 Quick Status")
    if st.session_state.encryption_key:
        st.success("Active Key in Memory: Loaded")
    else:
        st.info("No active key generated yet.")

    st.caption("SecureText v1.0 • Built with Streamlit & Fernet")


# -----------------------------------------------------------------------------
# SECTION A: HOME
# -----------------------------------------------------------------------------
if nav_selection == "🏠 Home":
    st.title("🛡️ SecureText — Secure Message Encryption System")
    st.markdown(
        "### *Protecting Private Communication using Authenticated Symmetric Encryption*"
    )

    st.markdown(
        """
        <div class='cyber-card'>
            <h4>👋 Welcome to SecureText</h4>
            <p>
                <b>SecureText</b> is an educational, production-grade cryptography application designed to 
                demonstrate how confidential text messages can be securely encrypted into unreadable ciphertext 
                and subsequently restored back to their original plaintext using a verified cryptographic secret key.
            </p>
            <p>
                Whether you are demonstrating this project in a college viva, technical interview, or learning cybersecurity fundamentals, 
                this application illustrates <b>authenticated symmetric cryptography (Fernet AES-128-CBC + HMAC-SHA256)</b> in action.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            """
            <div class='cyber-card'>
                <h4>🔍 What is Cryptography?</h4>
                <p>
                    <b>Cryptography</b> is the scientific discipline of protecting information and communications 
                    by transforming readable data into an unintelligible format that can only be deciphered by individuals 
                    who possess the correct cryptographic secret key.
                </p>
                <p>
                    It provides four core security pillars:
                </p>
                <ul>
                    <li><b>Confidentiality:</b> Unauthorized parties cannot read the secret data.</li>
                    <li><b>Integrity:</b> Any tampering or alteration of data is immediately detected.</li>
                    <li><b>Authentication:</b> Confirms that the message came from an authorized sender.</li>
                    <li><b>Non-repudiation:</b> Senders cannot deny having sent the message.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
            <div class='cyber-card'>
                <h4>⚙️ How Does SecureText Work?</h4>
                <ol>
                    <li><b>Plaintext:</b> The user writes a private text message.</li>
                    <li><b>Key Generation:</b> A cryptographically secure 256-bit Fernet key is generated.</li>
                    <li><b>Encryption:</b> The plaintext is converted into bytes and encrypted using <b>AES-128-CBC</b> with an <b>HMAC-SHA256</b> authentication tag.</li>
                    <li><b>Ciphertext:</b> An unreadable URL-safe string is produced and can be shared.</li>
                    <li><b>Decryption:</b> The recipient provides the exact same key to decrypt and authenticate the ciphertext back to plaintext.</li>
                </ol>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("### 📚 Core Cryptographic Vocabulary")

    vocab_col1, vocab_col2, vocab_col3 = st.columns(3)

    with vocab_col1:
        st.markdown(
            """
            <div class='cyber-card-highlight'>
                <h5>📄 Plaintext</h5>
                <p>The original, human-readable message before any transformation.</p>
                <code>"Hello Akash, this is my private message."</code>
            </div>
            <div class='cyber-card-highlight'>
                <h5>🔐 Encryption</h5>
                <p>The mathematical process of converting plaintext into unreadable ciphertext using a key.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with vocab_col2:
        st.markdown(
            """
            <div class='cyber-card-highlight'>
                <h5>🔒 Ciphertext</h5>
                <p>The scrambled, unreadable output produced after encryption.</p>
                <code>gAAAAABl-V9x...</code>
            </div>
            <div class='cyber-card-highlight'>
                <h5>🔓 Decryption</h5>
                <p>The reverse process of restoring ciphertext back into readable plaintext using the correct key.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with vocab_col3:
        st.markdown(
            """
            <div class='cyber-card-highlight'>
                <h5>🔑 Cryptographic Key</h5>
                <p>A secret string of random bits required to lock (encrypt) and unlock (decrypt) the data.</p>
                <code>kQ9Xwz4Lp9m...=</code>
            </div>
            <div class='cyber-card-highlight'>
                <h5>🤝 Symmetric Encryption</h5>
                <p>A cipher where the <b>exact same key</b> is used for both encryption and decryption.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )


# -----------------------------------------------------------------------------
# SECTION B: ENCRYPT MESSAGE
# -----------------------------------------------------------------------------
elif nav_selection == "🔒 Encrypt Message":
    st.title("🔒 Encrypt Private Message")
    st.markdown(
        "Convert your confidential plaintext into authenticated Fernet ciphertext."
    )

    st.markdown(
        """
        <div class='cyber-warning'>
            ⚠️ <b>Security Notice:</b> Anyone with access to your encryption key will be able to decrypt your message.
            Store your key securely and never transmit it over the same unencrypted channel as your ciphertext.
        </div>
        """,
        unsafe_allow_html=True,
    )

    col_key_left, col_key_right = st.columns([3, 1])

    with col_key_left:
        # Current key display or input
        current_key_display = st.text_input(
            "Secret Encryption Key (Fernet 32-byte Base64):",
            value=st.session_state.encryption_key,
            placeholder="Click 'Generate New Key' below or paste an existing valid key...",
            help="Fernet requires a 32 URL-safe base64-encoded byte key.",
        )
        if current_key_display != st.session_state.encryption_key:
            st.session_state.encryption_key = current_key_display

    with col_key_right:
        st.write("")  # Vertical spacing
        st.write("")
        if st.button("🔑 Generate New Key", use_container_width=True):
            new_key = generate_key()
            st.session_state.encryption_key = new_key
            st.rerun()

    # Plaintext message input
    plaintext_input = st.text_area(
        "Original Message (Plaintext):",
        height=140,
        placeholder="Enter your confidential message here (e.g. 'Hello Akash, this is my private message.'). Supports Unicode, Hindi, emojis, etc.",
    )

    col_btn, _ = st.columns([1, 4])
    with col_btn:
        encrypt_clicked = st.button("🛡️ Encrypt Message", use_container_width=True)

    if encrypt_clicked:
        if not plaintext_input.strip():
            st.error("❌ Please enter a message to encrypt.")
        elif not st.session_state.encryption_key.strip():
            st.error(
                "❌ Please generate or provide an encryption key before encrypting."
            )
        else:
            try:
                ciphertext = encrypt_message(
                    plaintext_input, st.session_state.encryption_key
                )
                st.session_state.encrypted_ciphertext = ciphertext
                st.success("✅ Message successfully encrypted!")
            except Exception as exc:
                st.error(f"❌ Encryption Error: {str(exc)}")

    # Display Results if ciphertext exists
    if st.session_state.encrypted_ciphertext:
        st.markdown("---")
        st.markdown("### 📋 Encryption Output")

        st.markdown(
            """
            <div class='cyber-card'>
                <h4>🔒 Encrypted Ciphertext</h4>
                <p>This token is safe to transmit across insecure channels:</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.code(st.session_state.encrypted_ciphertext, language="text")

        col_dl1, col_dl2, col_transfer = st.columns(3)

        with col_dl1:
            st.download_button(
                label="📥 Download Ciphertext (.txt)",
                data=st.session_state.encrypted_ciphertext,
                file_name="ciphertext.txt",
                mime="text/plain",
                use_container_width=True,
            )

        with col_dl2:
            st.download_button(
                label="🔑 Download Secret Key (.key)",
                data=st.session_state.encryption_key,
                file_name="secret.key",
                mime="application/octet-stream",
                use_container_width=True,
            )

        with col_transfer:
            if st.button(
                "➡️ Transfer to Decrypt Tab",
                use_container_width=True,
                help="Copies this ciphertext and key to the Decrypt Message tab for quick demonstration.",
            ):
                st.session_state.decrypt_ciphertext_input = (
                    st.session_state.encrypted_ciphertext
                )
                st.session_state.decrypt_key_input = (
                    st.session_state.encryption_key
                )
                st.info(
                    "Ciphertext and key transferred! Navigate to the '🔓 Decrypt Message' tab to verify."
                )


# -----------------------------------------------------------------------------
# SECTION C: DECRYPT MESSAGE
# -----------------------------------------------------------------------------
elif nav_selection == "🔓 Decrypt Message":
    st.title("🔓 Decrypt Ciphertext")
    st.markdown(
        "Provide the encrypted ciphertext and the corresponding secret key to restore the original plaintext."
    )

    st.markdown(
        """
        <div class='cyber-card-highlight'>
            ℹ️ <b>Rule of Decryption:</b> In symmetric encryption, decryption is only possible with the 
            <b>exact secret key</b> that was used during encryption. Fernet also verifies the HMAC authentication 
            signature to ensure the ciphertext has not been altered.
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Ciphertext Input
    ciphertext_to_decrypt = st.text_area(
        "Encrypted Ciphertext Token:",
        value=st.session_state.decrypt_ciphertext_input,
        height=130,
        placeholder="Paste your encrypted ciphertext token here (starts with 'gAAAAAB...').",
    )

    st.markdown("#### 🔑 Provide Secret Key")
    key_method = st.radio(
        "Key input method:",
        ["Type or Paste Key", "Upload Key File (.key / .txt)"],
        horizontal=True,
    )

    final_key = ""

    if key_method == "Type or Paste Key":
        final_key = st.text_input(
            "Secret Key:",
            value=st.session_state.decrypt_key_input,
            placeholder="Paste the 44-character Fernet key (ends with '=')",
            type="password",
            help="The secret key that was used to encrypt this specific message.",
        )
    else:
        uploaded_file = st.file_uploader(
            "Upload Secret Key File:", type=["key", "txt"]
        )
        if uploaded_file is not None:
            try:
                final_key = uploaded_file.read().decode("utf-8").strip()
                st.success("✅ Secret key loaded successfully from file.")
            except Exception as exc:
                st.error(f"❌ Failed to read key file: {str(exc)}")

    decrypt_clicked = st.button("🔓 Decrypt Message")

    if decrypt_clicked:
        if not ciphertext_to_decrypt.strip():
            st.error("❌ Please provide ciphertext to decrypt.")
        elif not final_key.strip():
            st.error(
                "❌ Please provide the secret key. Note: A replacement key is NEVER automatically generated during decryption."
            )
        else:
            try:
                decrypted_plaintext = decrypt_message(
                    ciphertext_to_decrypt, final_key
                )
                st.markdown(
                    """
                    <div class='cyber-success'>
                        <b>✅ Decryption Successful!</b> Authenticated HMAC signature verified.
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                st.markdown("### 📄 Original Plaintext Message:")
                st.text_area(
                    "Decrypted Message:",
                    value=decrypted_plaintext,
                    height=140,
                    disabled=True,
                )
            except ValueError as val_err:
                st.error(f"❌ {str(val_err)}")
                st.markdown(
                    """
                    <div class='cyber-warning'>
                        <b>💡 Why did this happen?</b><br>
                        Fernet includes an HMAC-SHA256 signature. If the key is wrong by even one bit, or if the ciphertext was tampered with in transit,
                        the signature verification fails and decryption is rejected to prevent silent data corruption.
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            except Exception as exc:
                st.error(f"❌ Unexpected error during decryption: {str(exc)}")


# -----------------------------------------------------------------------------
# SECTION D: HOW IT WORKS
# -----------------------------------------------------------------------------
elif nav_selection == "⚙️ How It Works":
    st.title("⚙️ How It Works: Cryptographic Architecture")
    st.markdown(
        "A step-by-step breakdown of authenticated symmetric encryption with Fernet."
    )

    st.markdown(
        """
        <div class='cyber-card'>
            <h4>📐 System Architecture Flow</h4>
            <pre style='color: #48cae4; font-size: 1.05rem;'>
+------------------+         +--------------------+         +------------------------+
|   User Input     |  --->   |    Streamlit UI    |  --->   |   crypto_utils.py      |
|  (Plaintext/Key) |         |  (Web Application) |         |  (Validation Layer)    |
+------------------+         +--------------------+         +------------------------+
                                                                         |
                                                                         v
+------------------+         +--------------------+         +------------------------+
|      Result      |  <---   |    Decoded Token   |  <---   |   Fernet Engine        |
| (Plaintext/Token)|         |   (Base64 String)  |         | (AES-128-CBC + HMAC)   |
+------------------+         +--------------------+         +------------------------+
            </pre>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("### 🔄 The 6-Step Cryptographic Workflow")

    steps = [
        (
            "1. Enter Plaintext",
            "The sender inputs the confidential message (e.g., 'Hello Akash, this is my private message.'). This message is encoded from human-readable characters into raw bytes using UTF-8.",
        ),
        (
            "2. Generate or Provide Secret Key",
            "A 32-byte cryptographic key is generated using Fernet.generate_key(). Under the hood, this key consists of two parts: a 128-bit AES encryption key and a 128-bit HMAC signing key.",
        ),
        (
            "3. Encryption (AES-128-CBC + PKCS7)",
            "The message bytes are padded using PKCS7 and encrypted using AES in Cipher Block Chaining (CBC) mode with a freshly generated 16-byte random Initialization Vector (IV).",
        ),
        (
            "4. Authentication Tag (HMAC-SHA256)",
            "Fernet computes an HMAC-SHA256 signature across the IV, timestamp, and ciphertext. This signature is appended to the packet, ensuring nobody can tamper with the data without detection.",
        ),
        (
            "5. Secure Key Exchange",
            "The sender sends the ciphertext publicly, but must transmit the secret key to the recipient over a separate, secure channel (out-of-band communication).",
        ),
        (
            "6. Decryption and Authenticity Check",
            "The recipient enters the ciphertext and key. Fernet first recomputes and verifies the HMAC signature. If and only if the signature matches, AES decrypts the bytes back into the original plaintext.",
        ),
    ]

    for title, desc in steps:
        st.markdown(
            f"""
            <div class='cyber-card-highlight'>
                <b>{title}</b><br>
                <span>{desc}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("### 🧩 Anatomy of a Fernet Ciphertext Token")
    st.markdown(
        """
        A Fernet token looks like a random string, but it is a structured, URL-safe Base64-encoded packet containing:
        - **Version byte (0x80):** Indicates the Fernet format version.
        - **Timestamp (8 bytes):** Big-endian integer recording when the message was encrypted.
        - **Initialization Vector (16 bytes):** Random IV used for AES-CBC mode.
        - **Ciphertext (Variable length):** AES-128-CBC encrypted payload with PKCS7 padding.
        - **HMAC Tag (32 bytes):** SHA-256 signature over all previous fields.
        """
    )


# -----------------------------------------------------------------------------
# SECTION E: VIVA PREPARATION
# -----------------------------------------------------------------------------
elif nav_selection == "🎓 Viva Preparation":
    st.title("🎓 Viva Preparation & Technical Interview Guide")
    st.markdown(
        "Clear, beginner-friendly answers to the 15 most common viva questions on this project."
    )

    viva_qa = [
        (
            "1. What is cryptography?",
            "Cryptography is the science of protecting information by transforming it into an unreadable format (scrambling it) so that only authorized persons with the secret key can read it.",
            "Example: Transforming 'Meet at 5 PM' into 'gAAAAABl...' so an eavesdropper cannot understand the message.",
        ),
        (
            "2. What is plaintext?",
            "Plaintext is the original, unencrypted, human-readable data before any cryptographic transformation.",
            "Example: 'Hello Akash, this is my private message.'",
        ),
        (
            "3. What is ciphertext?",
            "Ciphertext is the scrambled, unreadable output produced by an encryption algorithm using a secret key.",
            "Example: 'gAAAAABl-V9xWk6...' which appears like random gibberish to anyone without the key.",
        ),
        (
            "4. What is encryption?",
            "Encryption is the mathematical process that takes plaintext and a secret key as inputs, and converts them into ciphertext.",
            "Formula: Ciphertext = Encrypt(Plaintext, Key)",
        ),
        (
            "5. What is decryption?",
            "Decryption is the reverse mathematical process that takes ciphertext and the secret key, and restores the original plaintext.",
            "Formula: Plaintext = Decrypt(Ciphertext, Key)",
        ),
        (
            "6. What is a cryptographic key?",
            "A cryptographic key is a string of random bits or characters used by a cipher algorithm to encrypt and decrypt data. Just like a physical padlock key, without the exact key, you cannot unlock the secret.",
            "Example: In Fernet, the key is 32 URL-safe base64-encoded bytes (44 characters ending with '=').",
        ),
        (
            "7. What is symmetric encryption?",
            "Symmetric encryption is a type of encryption where the same identical secret key is used for both encrypting and decrypting the message. Both sender and receiver must share and protect this key.",
            "Example: AES (Advanced Encryption Standard), DES, and Fernet.",
        ),
        (
            "8. What is Fernet?",
            "Fernet is a symmetric authenticated cryptography specification from the Python 'cryptography' library. It guarantees that a message cannot be manipulated or read without the key by combining AES-128-CBC encryption with HMAC-SHA256 authentication.",
            "Key takeaway: Fernet provides confidentiality + integrity + authenticity in a single recipe.",
        ),
        (
            "9. What is the difference between encoding and encryption?",
            "Encoding transforms data into another format for easy storage or transmission (e.g., Base64 or ASCII). It has NO secret key and anyone can reverse it. Encryption scrambles data to ensure confidentiality and requires a secret key to reverse.",
            "Example: Base64 is encoding (no security); AES-128 is encryption (strong security).",
        ),
        (
            "10. What is the difference between hashing and encryption?",
            "Hashing is a one-way mathematical function that turns input into a fixed-length digest and cannot be reversed. Encryption is a two-way function designed specifically so it can be reversed using the secret key.",
            "Example: SHA-256 for password verification is hashing; Fernet/AES for message secrecy is encryption.",
        ),
        (
            "11. Why can the wrong key not decrypt the message successfully?",
            "Because Fernet includes an HMAC-SHA256 integrity tag computed using the key. When decryption is attempted with a wrong key, the HMAC calculation produces a different signature, so Fernet rejects the token and raises an InvalidToken error instead of giving garbled text.",
            "Example: Trying to unlock a lock with the wrong physical key—the pins do not align.",
        ),
        (
            "12. What is authentication in encryption?",
            "Authentication ensures that the ciphertext was created by someone who holds the authentic secret key, and that the message has not been tampered with or modified by an attacker in transit.",
            "Mechanism: Fernet uses HMAC (Hash-based Message Authentication Code) with SHA-256.",
        ),
        (
            "13. What are the limitations of this project?",
            "1. Key distribution: Both sender and receiver must securely exchange the secret key out-of-band.\n2. Endpoint security: If the user's computer is compromised with malware/keylogger, the key could be stolen.\n3. In-memory storage: Keys and messages reside in RAM while the browser tab is open.",
            "Important: Symmetric encryption always has the challenge of secure key distribution.",
        ),
        (
            "14. What improvements could be added in the future?",
            "1. Asymmetric cryptography (RSA or ECC) so users can exchange keys without a pre-shared secret.\n2. Password-based key derivation (PBKDF2/Argon2) allowing human passwords to generate Fernet keys.\n3. File attachment encryption (PDF, images, audio).\n4. Expiration timestamps on encrypted tokens.",
            "Future scope demonstrates your forward thinking to the examiner.",
        ),
        (
            "15. What are the real-world applications of this project?",
            "1. Secure instant messaging (WhatsApp, Signal use symmetric ciphers for payloads).\n2. Cloud storage encryption (encrypting confidential files before uploading to Google Drive/Dropbox).\n3. Database column encryption (protecting credit cards or Aadhaar/SSN numbers in databases).\n4. Password managers (storing encrypted vaults).",
            "Real-world connection shows practical relevance of your project.",
        ),
    ]

    for question, answer, example in viva_qa:
        with st.expander(f"📌 {question}"):
            st.markdown(f"**Answer:** {answer}")
            st.markdown(
                f"<div class='cyber-card-highlight'>💡 <i>{example}</i></div>",
                unsafe_allow_html=True,
            )

    st.markdown("---")
    st.markdown("### 🏆 5 Key Concepts to Memorize for Top Viva Marks")
    st.markdown(
        """
        1. **Symmetric Encryption:** Same key for encryption and decryption.
        2. **Fernet Specification:** Uses AES-128 in CBC mode for secrecy + HMAC-SHA256 for tampering detection.
        3. **Confidentiality vs. Integrity:** Confidentiality hides the text; Integrity proves it was not altered.
        4. **UTF-8 Byte Conversion:** Encryption algorithms work on binary bytes, not Python strings.
        5. **Key Security:** If the key is lost, the message cannot be decrypted; if the key is leaked, security is broken.
        """
    )
