from cryptography.fernet import Fernet

def get_fernet(key: str):
    return Fernet(key.encode())

def encrypt(data: str, key: str) -> str:
    f = get_fernet(key)
    return f.encrypt(data.encode()).decode()

def decrypt(token: str, key: str) -> str:
    f = get_fernet(key)
    return f.decrypt(token.encode()).decode()
