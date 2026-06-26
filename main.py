data = [
    "Ноутбук Lenovo IdeaPad 3", "Ноутбук HP Pavilion 15", "Ноутбук Asus Vivobook 16",
    "Монітор Samsung Odyssey G5", "Монітор LG UltraGear 27GN800", "Монітор Dell UltraSharp U2723QE",
    "Клавіатура Logitech G213 Prodigy", "Клавіатура Razer Huntsman Mini", "Клавіатура Keychron K2 Wireless",
    "Миша SteelSeries Rival 3", "Миша Logitech G502 Hero", "Миша Apple Magic Mouse 3"
]

while True:
    print("\n--- СУБД: Облік техніки (Варіант 14) ---")
    print("1. Вивести всю техніку")
    print("2. Додати нову техніку")
    print("3. Пошук техніки за назвою/номером")
    print("4. Видалити запис")
    print("5. Вихід")
    
    choice = input("Виберіть опцію: ")
    
    if choice == '1':
        for i, item in enumerate(data):
            print(f"{i+1}. {item}")
    
    elif choice == '2':
        item = input("Введіть повну назву техніки: ")
        data.append(item)
        print("Додано.")
        
    elif choice == '3':
        query = input("Пошук: ")
        results = [item for item in data if query.lower() in item.lower()]
        print(results if results else "Не знайдено.")
        
    elif choice == '4':
        idx = int(input("Номер запису для видалення: ")) - 1
        if 0 <= idx < len(data):
            data.pop(idx)
            print("Видалено.")
        else:
            print("Невірний номер.")
            
    elif choice == '5':
        break