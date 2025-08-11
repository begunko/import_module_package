# Бухгалтерия/dirty_main.py
from application.salary import *
from application.db.people import *

import datetime

def main():
    current_date = datetime.datetime.now()
    print(f"Текущая дата: {current_date.strftime('%d.%m.%Y %H:%M:%S')}")
    employees = get_employees()
    calculate_salary(employees)

if __name__ == "__main__":
    main()
