
def total_selaty(path):
    total = 0
    count = 0 

    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue 

                parts = line.split(',')
                if len(parts) != 2:
                    continue 

                name, salary_str = parts 
                salary_str = salary_str.strip()

                try:
                    salary = int(salary_str)
                    total += salary
                    count += 1 
                except ValueError:
                    continue 

        average = total / count if count > 0 else 0   
        return total, average

    except FileExistsError:
        print(f'file {path} not found!')
        return 0, 0


if __name__ == '__main__':
    file_path = 'salary_file.txt'
    total, avg = total_selaty('salary_file.txt')
    print(f'Общая сумма зарплати: {total}')
    print(f'Средняя зарплата: {avg}')