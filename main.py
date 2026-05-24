import sys

from rlist import RList


def build_sample():
    lst = RList(5)
    lst.add_tail(3)
    lst.add_tail(8)
    lst.add_tail(3)
    lst.add_tail(2)
    return lst


def demo():
    print("=== Конструктори (елементи 1, 2) ===")
    one = RList(42)
    print(f"RList(42)            -> {one}")
    two = RList(1, RList(2, RList(3)))
    print(f"RList(1, RList(...)) -> {two}")

    print("\n=== Додавання в початок (елемент 4) ===")
    lst = RList(10)
    lst.add_head(20)
    lst.add_head(30)
    print(f"after add_head 20,30 -> {lst}")

    print("\n=== Нерекурсивне додавання в кінець (елемент 5) ===")
    lst.add_tail(99)
    print(f"after add_tail 99    -> {lst}")

    print("\n=== Друк у прямому порядку в рядок (елемент 26) ===")
    sample = build_sample()
    print("Список 5,3,8,3,2:")
    sample.print_forward()

    print("\n=== Видалення всіх елементів зі значенням (елемент 19) ===")
    sample.remove_all(3)
    print("після remove_all(3): ", end="")
    sample.print_forward()

    print("\n=== Видалення всіх парних за значенням (елемент 24) ===")
    even_demo = RList(1)
    for v in (4, 7, 2, 9, 6, 5):
        even_demo.add_tail(v)
    print("до: ", end="")
    even_demo.print_forward()
    even_demo.remove_even_values()
    print("після remove_even_values: ", end="")
    even_demo.print_forward()

    print("\n=== Сортування за спаданням (елемент 38) ===")
    sort_demo = build_sample()
    sort_demo.sort_desc()
    print("після sort_desc: ", end="")
    sort_demo.print_forward()

    print("\n=== Властивість Length (елемент 48) ===")
    len_demo = build_sample()
    print(f"len_demo.Length = {len_demo.Length}")
    len_demo.Length = 8
    print("після Length = 8 (доповнення нулями): ", end="")
    len_demo.print_forward()
    len_demo.Length = 3
    print("після Length = 3 (відсікання): ", end="")
    len_demo.print_forward()


def read_number(prompt):
    raw = input(prompt).strip().replace(",", ".")
    try:
        if "." in raw:
            return float(raw)
        return int(raw)
    except ValueError:
        print("Помилка: потрібно ввести число.")
        return None


def menu():
    lst = build_sample()
    actions = {
        "1": "Показати список (друк у рядок)",
        "2": "Додати елемент у початок (add_head)",
        "3": "Додати елемент у кінець (add_tail)",
        "4": "Видалити всі елементи зі значенням (remove_all)",
        "5": "Видалити всі парні за значенням (remove_even_values)",
        "6": "Сортувати за спаданням (sort_desc)",
        "7": "Показати довжину (Length)",
        "8": "Встановити довжину (Length=)",
        "9": "Створити новий список з нуля",
        "0": "Вихід",
    }

    while True:
        print("\n" + "=" * 40)
        for key, text in actions.items():
            print(f"  {key}. {text}")
        choice = input("Виберіть пункт: ").strip()

        if choice == "0":
            print("До побачення!")
            break
        elif choice == "1":
            lst.print_forward()
        elif choice == "2":
            value = read_number("Значення для початку: ")
            if value is not None:
                lst.add_head(value)
                lst.print_forward()
        elif choice == "3":
            value = read_number("Значення для кінця: ")
            if value is not None:
                lst.add_tail(value)
                lst.print_forward()
        elif choice == "4":
            value = read_number("Яке значення видалити: ")
            if value is not None:
                try:
                    lst.remove_all(value)
                    lst.print_forward()
                except ValueError as e:
                    print(f"Помилка: {e}")
        elif choice == "5":
            try:
                lst.remove_even_values()
                lst.print_forward()
            except ValueError as e:
                print(f"Помилка: {e}")
        elif choice == "6":
            lst.sort_desc()
            lst.print_forward()
        elif choice == "7":
            print(f"Довжина списку: {lst.Length}")
        elif choice == "8":
            value = read_number("Нова довжина: ")
            if value is not None:
                try:
                    lst.Length = int(value)
                    lst.print_forward()
                except ValueError as e:
                    print(f"Помилка: {e}")
        elif choice == "9":
            value = read_number("Значення першого елемента: ")
            if value is not None:
                lst = RList(value)
                lst.print_forward()
        else:
            print("Невідомий пункт меню.")


if __name__ == "__main__":
    if "--demo" in sys.argv:
        demo()
    else:
        menu()
