import json
import os

FILENAME = "medications.json"

def load_data():
    if not os.path.exists(FILENAME):
        return []
    try:
        with open(FILENAME, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def save_data(data):
    with open(FILENAME, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def check_warnings(data):
    print("\n=== ПОПЕРЕДЖЕННЯ ПРО ЗАКІНЧЕННЯ ЛІКІВ ===")
    has_warnings = False
    for med in data:
        # Якщо залишилося менше 3 таблеток — виводимо попередження
        if med["balance"] <= 3:
            print(f"⚠️ Увага! Препарат '{med['name']}' закінчується. Залишок: {med['balance']} шт.")
            has_warnings = True
    if not has_warnings:
        print("Усіх ліків достатньо.")
    print("=========================================\n")

def add_medication(data):
    print("\n--- Додавання нового медикаменту ---")
    name = input("Введіть назву ліків: ").strip()
    dosage = input("Введіть дозу (наприклад, 1 таблетка): ").strip()
    frequency = input("Введіть частоту (наприклад, 3 рази на день): ").strip()
    
    while True:
        try:
            balance = int(input("Введіть поточний залишок таблеток: "))
            if balance < 0:
                print("Залишок не може бути від'ємним!")
                continue
            break
        except ValueError:
            print("Будь ласка, введіть ціле число.")
            
    new_med = {
        "name": name,
        "dosage": dosage,
        "frequency": frequency,
        "balance": balance
    }
    data.append(new_med)
    save_data(data)
    print(f"✅ Препарат '{name}' успішно додано!")

def view_medications(data):
    print("\n--- Список ліків в аптечці ---")
    if not data:
        print("Аптечка порожня.")
        return
    
    for idx, med in enumerate(data, 1):
        print(f"{idx}. {med['name']} | Доза: {med['dosage']} | Частота: {med['frequency']} | Залишок: {med['balance']} шт.")

def take_medication(data):
    print("\n--- Фіксація прийому ліків ---")
    if not data:
        print("Аптечка порожня. Немає чого приймати.")
        return
        
    view_medications(data)
    while True:
        try:
            choice = int(input("\nОберіть номер препарату, який ви прийняли: "))
            if 1 <= choice <= len(data):
                idx = choice - 1
                break
            print("Невірний номер. Спробуйте ще раз.")
        except ValueError:
            print("Будь ласка, введіть число.")
            
    med = data[idx]
    if med["balance"] <= 0:
        print(f"❌ Помилка! Препарат '{med['name']}' вже закінчився, ви не можете його прийняти.")
        return
        
    # Зменшуємо залишок на 1 прийом (1 таблетку)
    med["balance"] -= 1
    save_data(data)
    print(f"💊 Ви прийняли '{med['name']}'. Залишок зменшено. Поточний баланс: {med['balance']} шт.")

def main():
    data = load_data()
    
    # При запуску програми відразу показуємо попередження
    check_warnings(data)
    
    while True:
        print("\n=== ГОЛОВНЕ МЕНЮ ===")
        print("1. Додати новий медикамент")
        print("2. Переглянути список ліків")
        print("3. Зафіксувати прийом ліків")
        print("4. Переглянути попередження")
        print("5. Вихід")
        
        choice = input("Оберіть дію (1-5): ").strip()
        
        if choice == "1":
            add_medication(data)
        elif choice == "2":
            view_medications(data)
        elif choice == "3":
            take_medication(data)
            check_warnings(data) # Одразу перевіряємо після прийому
        elif choice == "4":
            check_warnings(data)
        elif choice == "5":
            print("Програма завершена. Будьте здорові!")
            break
        else:
            print("Невірний вибір! Введіть цифру від 1 до 5.")

if __name__ == "__main__":
    main()