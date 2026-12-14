from worker import WORKER


def main():
    print("=== Система учета кадров АНО ВО «Московский университет «Синергия» ===")
    
    try:
        count = int(input("Введите количество сотрудников для добавления: "))
    except ValueError:
        print("Ошибка: необходимо ввести целое число.")
        return

    if count <= 0:
        print("Количество сотрудников должно быть больше нуля.")
        return

    # Использование стандартного списка list для хранения объектов класса WORKER
    staff: list[WORKER] = []

    for i in range(count):
        print(f"\n--- Сотрудник №{i + 1} ---")
        emp = WORKER.create_default()
        emp.input_from_keyboard()
        staff.append(emp)

    try:
        min_experience = int(input("\nВведите минимальный стаж работы (в годах) для поиска: "))
    except ValueError:
        print("Ошибка: стаж должен быть целым числом.")
        return

    print(f"\nСотрудники Университета «Синергия» со стажем более {min_experience} лет:")
    found = False

    for emp in staff:
        exp = emp.get_experience()
        if exp > min_experience:
            print(f"- {emp.get_full_name()} ({emp.get_position()}, стаж: {exp} лет)")
            found = True

    if not found:
        print(f"Сотрудников со стажем работы более {min_experience} лет не найдено.")


if __name__ == "__main__":
    main()
