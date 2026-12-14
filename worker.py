from datetime import datetime


class WORKER:
    """Класс, описывающий сотрудника АНО ВО «Московский университет «Синергия»."""

    def __init__(
        self,
        full_name: str = "Не указано",
        position: str = "Сотрудник АНО ВО «Синергия»",
        salary: float = 0.0,
        hire_year: int = None,
    ):
        """Конструктор по умолчанию и с полным набором параметров."""
        self.__full_name = full_name
        self.__position = position
        self.__salary = salary if salary >= 0 else 0.0
        self.__hire_year = hire_year if hire_year is not None else datetime.now().year

    @classmethod
    def create_default(cls) -> "WORKER":
        """Альтернативный конструктор без параметров (по умолчанию)."""
        return cls()

    @classmethod
    def create_staff_member(cls, full_name: str, position: str) -> "WORKER":
        """Конструктор с частичными параметрами (ФИО и должность)."""
        return cls(full_name=full_name, position=position, salary=50000.0)

    def __del__(self):
        """Деструктор класса."""
        pass

    # Методы изменения полей (сеттеры)
    def set_full_name(self, full_name: str) -> None:
        self.__full_name = full_name

    def set_position(self, position: str) -> None:
        self.__position = position

    def set_salary(self, salary: float) -> None:
        self.__salary = salary if salary >= 0 else 0.0

    def set_hire_year(self, hire_year: int) -> None:
        self.__hire_year = hire_year

    # Методы получения полей (геттеры)
    def get_full_name(self) -> str:
        return self.__full_name

    def get_position(self) -> str:
        return self.__position

    def get_salary(self) -> float:
        return self.__salary

    def get_hire_year(self) -> int:
        return self.__hire_year

    # Метод отображения информации о работнике
    def display(self) -> None:
        print(
            f"Сотрудник: {self.__full_name} | "
            f"Должность: {self.__position} | "
            f"Оклад: {self.__salary:.2f} руб. | "
            f"Год приема: {self.__hire_year}"
        )

    # Метод вычисления стажа работы
    def get_experience(self, current_year: int = None) -> int:
        year = current_year if current_year is not None else datetime.now().year
        return max(0, year - self.__hire_year)

    # Метод ввода данных с клавиатуры
    def input_from_keyboard(self) -> None:
        self.__full_name = input("Введите фамилию и инициалы: ").strip()
        self.__position = input("Введите должность в Университете «Синергия»: ").strip()
        
        while True:
            try:
                salary = float(input("Введите заработную плату (руб.): "))
                if salary < 0:
                    print("Зарплата не может быть отрицательной. Повторите ввод.")
                    continue
                self.__salary = salary
                break
            except ValueError:
                print("Ошибка: введите числовое значение для зарплаты.")

        current_year = datetime.now().year
        while True:
            try:
                hire_year = int(input("Введите год поступления на работу: "))
                if hire_year < 1995 or hire_year > current_year:
                    print(f"Ошибка: укажите год в диапазоне от 1995 до {current_year}.")
                    continue
                self.__hire_year = hire_year
                break
            except ValueError:
                print("Ошибка: введите целое число для года.")
