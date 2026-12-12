import string
import secrets

def generate():
    characters = string.ascii_lowercase + string.digits
    code = ''.join(secrets.choice(characters) for _ in range(6))
    return(code)