from utils import get_welcome_message, add_numbers

def main():
    user_name = "Рудольф"  # Ваше имя
    print(get_welcome_message(user_name))
    
    result = add_numbers(10, 15)
    print(f"Результат тестового сложения: {result}")

if __name__ == "__main__":
    main()