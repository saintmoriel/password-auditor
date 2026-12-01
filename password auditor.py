import math
import string
import getpass

def get_password() -> str:
    return getpass.getpass("Please enter your password:", echo_char="*")

def check_pool_size(password: str) -> int:
    pool_size = 0
    if any(c in string.ascii_lowercase for c in password):
        pool_size +=26
    if any(c in string.ascii_uppercase for c in password):
        pool_size +=26
    if any(c in string.digits for c in password):
        pool_size +=10
    if any(c in string.punctuation for c in password):
        pool_size +=32
    return pool_size


def check_password_length(password: str, min_length: int= 16) -> str:
    if len(password) < min_length:
        return "Password is too short."
    else:
        return "Password length is long enough."

def calculate_entropy(password: str, pool_size: int) -> float:
    if pool_size <= 0 or len(password) == 0:
        return 0.0
    return len(password) * math.log2(pool_size)

def evaluate_password(password: str, pool_size: int, entropy: float, min_length: int = 16) -> str:
    if entropy < 60 or len(password) < min_length or pool_size < 26:
        return "Weak Password"
    else:
        return "You have a strong password!"

def main() -> None:
    password_attempts = 0
    max_attempts = 3
    while password_attempts < max_attempts:
        pwd = get_password()
        pool_size = check_pool_size(pwd)
        entropy = calculate_entropy(pwd, pool_size)
        
        password_result = evaluate_password(pwd, pool_size, entropy)
        print(password_result)
        password_attempts += 1
        if password_result == "You have a strong password!":
            break
        else:
            print("Please try a better password.", f"attempts left: {max_attempts - password_attempts}")
        if password_attempts == max_attempts:
            print("You have exceeded your attempts.")


if __name__ == "__main__":
    main()

