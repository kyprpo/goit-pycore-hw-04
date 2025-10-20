def total_salary(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            total = 0
            count = 0
            for line in file:
                name, salary = line.strip().split(",")
                total += int(salary)
                count += 1
            average = total / count if count > 0 else 0
            return total, average
    except FileNotFoundError:
        print("Файл не знайдено.")
        return 0, 0
    except ValueError:
        print("Помилка у форматі даних у файлі.")
        return 0, 0


if __name__ == "__main__":
    total, average = total_salary("salary.txt")
    print(f"Загальна сума: {total}, Середня зарплата: {average}")
