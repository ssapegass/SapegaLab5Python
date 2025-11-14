import locale
import sys

def get_sort_key(word):
    """
    Генерує ключ для дворівневого сортування:
    1. Група (0 - Українська, 1 - Латинська)
    2. Сортування за алфавітом у межах групи (locale.strxfrm)
    """
    is_ukrainian = any('\u0400' <= char <= '\u04FF' for char in word)
    
    group_priority = 0 if is_ukrainian else 1
    
    locale_key = locale.strxfrm(word)
    
    return (group_priority, locale_key)


def custom_sort_guaranteed(input_list):
    """
    Сортує список, гарантуючи: Кирилиця перед Латиницею.
    """
    locale_codes = ['uk_UA.UTF-8', 'ukr', 'Ukrainian', 'uk_UA']
    locale_set = False

    for code in locale_codes:
        try:
            locale.setlocale(locale.LC_COLLATE, code)
            locale_set = True
            break
        except locale.Error:
            continue

    if not locale_set:
        print("--- Увага! Не вдалося встановити українську локаль. Сортування буде менш точним. ---", file=sys.stderr)
        return sorted(input_list, key=lambda w: (0 if any('\u0400' <= char <= '\u04FF' for char in w) else 1, w.lower()))


    sorted_list = sorted(input_list, key=get_sort_key)
    return sorted_list


initial_list = [
    'English', 'інформація', 'android', 'Windows', 'Добрий день', 'Матриця', 
    'актова зала', 'біоресурси', 'єдиний', 'Кава', 'Історія', 'їжа', 
    'яблуко', 'комп\'ютер'
]

print("--- Програма 1: Правильне Сортування (Кирилиця/Латиниця) ---")

print("\nЗаданий список:")
for item in initial_list:
    print(f"- {item}")

sorted_list = custom_sort_guaranteed(initial_list)

print("\nВідсортований список:")
for item in sorted_list:
    print(f"- {item}")

print("\n--- Перевірка на прикладі із завдання ---")
example_list = ['English', 'інформація', 'android', 'Windows', 'Добрий день', 'Матриця', 'актова зала', 'біоресурси', 'єдиний', 'Кава']
sorted_example = custom_sort_guaranteed(example_list)
print(f"Відсортований (приклад): {sorted_example}")