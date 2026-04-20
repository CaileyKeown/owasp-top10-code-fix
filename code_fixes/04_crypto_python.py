import os
import base64
import hashlib

def hash_password(password):
    salt = os.urandom(16)
    key = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100000)
    return base64.b64encode(salt).decode() + ":" + base64.b64encode(key).decode()

# Example usage
if __name__ == "__main__":
    password = "MySecurePassword123"
    print("Stored password hash:", hash_password(password))