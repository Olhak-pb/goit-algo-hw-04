"""First task, topic working with files"""
def total_salary(path):
    """This function calculates the total_salary and average salary from a file"""
    try:
        total_salary_sum = 0
        count = 0
        with open(path) as file:
            for line in file:
                _, salary = line.split(",")
                total_salary_sum += int(salary)
                count += 1

        if count == 0:
            return 0, 0
        average_salary = total_salary_sum // count
        return total_salary_sum, average_salary
    except FileNotFoundError:
        print("File not found")
        return 0, 0
    except ValueError:
        print("Invalid salary value")
        return 0, 0


total, average = total_salary(r"C:\Users\kamin\PycharmProjects\PythonProject\salary_file.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
