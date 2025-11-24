from security import encrypt_password, decrypt_password

# --- Passwort speichern ---
def save_password(title: str, password: str, key: bytes) -> str:
    """
    Verschlüsselt das Passwort und gibt es als Base64-String zurück.
    """
    token = encrypt_password(key, password)   # bytes
    return token.decode()                     # String (Base64)

# --- Passwort laden (ganze Datenstruktur entschlüsseln) ---
def load_passwords(data: dict, key: bytes) -> dict:
    """
    Entschlüsselt alle Passwörter in einem Dictionary (data).
    data = {title: {"Name": name, "Passwort": verschlüsselt_str, "Notizen": notes}}
    Liefert: {title: {"Name": name, "Passwort": plain_pwd, "Notizen": notes}}
    """
    decrypted = {}
    for title, info in data.items():
        try:
            pwd = decrypt_password(key, info["Passwort"].encode())
        except Exception:
            pwd = "Fehler"
        decrypted[title] = {
            "Name": info.get("Name", ""),
            "Passwort": pwd,
            "Notizen": info.get("Notizen", "")
        }
    return decrypted
