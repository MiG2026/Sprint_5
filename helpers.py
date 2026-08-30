import random
import string

# Генерация email с четырьмя рандомными буквами и рандомным числом от 100 до 999 для регистрации
def create_random_email():
    random_letters = ''.join((random.choice(string.ascii_letters) for x in range(4)))
    random_email = f'Aleksey_Pudov_53_{random_letters}_{random.randint(100, 999)}@yandex.ru'
    return random_email

# Генерация пароля с двумя рандомными буквами и рандомным числом от 10 до 99 для регистрации
def create_random_password():
    random_letters = ''.join((random.choice(string.ascii_letters) for x in range(2)))
    random_password = f'YtRe_{random_letters}_{random.randint(10, 99)}'
    return random_password