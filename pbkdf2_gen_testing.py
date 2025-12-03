import hashlib
import os
import binascii

def create_hash(password, iterations=600000):
    print("[+]Generating PBKDF2 Hash...")
    salt = os.urandom(16)
    hash_byte = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode('utf-8'),
        salt,
        iterations
    )
    base64_salt = binascii.b2a_base64(salt).decode('utf-8').strip()
    print(f"[+]Saalt has been encoded to base64...")
    hex_hash = binascii.hexlify(hash_byte).decode('utf-8').strip()
    print("[+]hash part has been converted to Hex...")

    format_hash = f"pbkdf2_sha256${iterations}${base64_salt}${hex_hash}"
    print("[+]finsh generating PBKDF2 Hash..")

    print(f"Generated Hash: {format_hash}")
    return format_hash








if __name__ == "__main__":
    password = input("enter password to be hashed: ")
    create_hash(password)