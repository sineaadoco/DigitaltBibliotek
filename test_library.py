from datetime import datetime
import random

def calculate_age(birth_date_str):
    # Format: ÅÅÅÅMMDD
    birth_date = datetime.strptime(birth_date_str, "%Y%m%d")
    today = datetime.today()
    age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
    return age

def generate_pnum(birth_date_str):
    # Genererar sista 4 siffrorna slumpmässigt för enkelhetens skull
    random_digits = "".join([str(random.randint(0, 9)) for _ in range(4)])
    return f"{birth_date_str}-{random_digits}"

def register_user(first_name, last_name, birth_date):
    age = calculate_age(birth_date)
    p_num = generate_pnum(birth_date)
    return {
        "first_name": first_name,
        "last_name": last_name,
        "p_num": p_num,
        "age": age
    }
