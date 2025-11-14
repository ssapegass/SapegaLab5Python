import json

json_file_name = "ukrainian_data.json"

print("--- Програма 3: Читання із JSON (Кирилиця) ---")

try:
    with open(json_file_name, 'r', encoding='utf-8') as f:
        read_dict = json.load(f)

    print(f"✅ Успішно прочитано дані з файлу '{json_file_name}'.")

    print("\nПрочитані записи (ПІБ та рік народження):")
    
    for surname, details in read_dict.items():
        name, patronymic, year = details
        print(f"  {surname}: {name} {patronymic}, {year} р.н.")

except FileNotFoundError:
    print(f"❌ Помилка: Файл '{json_file_name}' не знайдено.")
    print("Переконайтеся, що ви спершу запустили 'program2_write_json.py'.")
except json.JSONDecodeError:
    print("❌ Помилка: Некоректний формат JSON у файлі.")
except Exception as e:
    print(f"❌ Сталася помилка під час читання файлу: {e}")