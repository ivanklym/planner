import json

FILE_NAME = "events.json"

# Завантаження подій
try:
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        events = {int(k): v for k, v in json.load(f).items()}
    next_id = max(events.keys()) + 1 if events else 1
except FileNotFoundError:
    events = {}
    next_id = 1

while True:
    print("\n1. Додати подію")
    print("2. Показати всі події")
    print("3. Видалити подію")
    print("4. Вийти")
    choice = input("Ваш вибір: ")

    if choice == "1":
        title = input("Назва: ")
        date = input("Дата (YYYY-MM-DD): ")
        time_ = input("Час (HH:MM): ")
        desc = input("Опис: ")
        events[next_id] = {"title": title, "date": date, "time": time_, "description": desc}
        with open(FILE_NAME, "w", encoding="utf-8") as f:
            json.dump(events, f, ensure_ascii=False, indent=2)
        print(f"Подію додано з ID {next_id}")
        next_id += 1

    elif choice == "2":
        if not events:
            print("Подій немає")
        else:
            for id, e in events.items():
                print(f"ID:{id} | {e['date']} {e['time']} | {e['title']} | {e['description']}")

    elif choice == "3":
        id = input("ID події для видалення: ")
        if id.isdigit() and int(id) in events:
            del events[int(id)]
            with open(FILE_NAME, "w", encoding="utf-8") as f:
                json.dump(events, f, ensure_ascii=False, indent=2)
            print("Подію видалено")
        else:
            print("Подію не знайдено")

    elif choice == "4":
        print("До побачення!")
        break

    else:
        print("Невірний вибір")


