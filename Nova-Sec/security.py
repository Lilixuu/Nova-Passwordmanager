from cryptography.fernet import Fernet
import base64
import hashlib

# --- Master-Key zu Fernet-Key generieren ---
def generate_key_from_master(master_key: str) -> bytes:
    """
    Aus dem Master-Key wird ein Fernet-Key generiert (SHA256 -> base64).
    """
    hash = hashlib.sha256(master_key.encode()).digest()
    fernet_key = base64.urlsafe_b64encode(hash)
    return fernet_key

# --- Passwort verschlüsseln ---
def encrypt_password(key: bytes, password: str) -> bytes:
    f = Fernet(key)
    token = f.encrypt(password.encode())
    return token

# --- Passwort entschlüsseln ---
def decrypt_password(key: bytes, token: bytes) -> str:
    f = Fernet(key)
    pwd = f.decrypt(token)
    return pwd.decode()
