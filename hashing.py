import hashlib

def hash_password(password: str) -> str:
    md5_hash = hashlib.md5()
    md5_hash.update(password.encode())
    return md5_hash.hexdigest()

def verify_password(password: str, hash_value: str) -> bool:
    return hash_password(password) == hash_value
