import hashlib as hl
import re


def loginPage():
    running_form = True
    password = ''
    secret_key = ''

    while running_form:
        password = input("Please enter your password: ")
        secret_key = input("Please enter your secret key: ")
        if not check_the_validation(password) or not check_the_validation(password) or not check_length(password):
            print("""Password is invalid.
            the password must contain:
            1- at least 16 characters
            2- at least one number.
            3- at least one special character.
            4- at least one lowercase letter.
            5- at least one uppercase letter.
            
            """)
            continue
        if not check_the_validation(secret_key) and not check_the_validation(secret_key) or not check_length(secret_key):
            print("""Secret Key is invalid.
            the password must contain:
            1- at least one uppercase letter.
            2- at least one number.
            3- at least one special character.
            4- at least one lowercase letter.
            """)
            continue


        the_encrypted_message = encrypt(password)
        print(f"The password is {password}")
        print("The password is strong!.")
        print(f"The encrypted message is {the_encrypted_message}")
        print("---")
        print(f"the secret key is {secret_key}")
        print("The secret key is strong!.")

        running_form = False


def check_length(msg):
    if len(msg) < 16:
        return False
    return True

def check_the_validation(password):
    if not re.search(r'[!@#$%^&*(),.?\":{}|<>|]',password):
        return False
    elif not re.search(r'[A-Z]',password):
        return False
    elif not re.search(r'[0-9]',password):
        return False
    elif not re.search(r'[a-z]',password):
        return False
    else:
        return True



def encrypt(password):
    hash_code = hl.sha256()
    hash_code.update(password.encode())
    the_encrypted_msg = hash_code.hexdigest()
    return the_encrypted_msg







    # hash_code.update(password.encode()) #by default utf-8 and thi will convert it as a byte


loginPage()

