import string
import secrets

def code():
    characters = string.ascii_lowercase + string.digits
    code = ''.join(secrets.choice(characters) for _ in range(6))
    return(code)

def phonenumber():
    characters = string.digits
    number = ''.join(secrets.choice(characters) for _ in range(10))
    return(number)