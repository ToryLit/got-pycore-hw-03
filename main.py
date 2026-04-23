from datetime import datetime, timedelta
import random
import re

# Task1

input = "2027-02-01"
# in_date= datetime.strptime(input,"%Y-%m-%d")
# print(in_date)
# today = datetime.today()
# print(today)

# diff=today-in_date
# print(diff.days)


def get_days_from_today(date:str)-> int:
    try:
        input_date = datetime.strptime(date,"%Y-%m-%d").date()
        today = datetime.today().date()

        diff=today-input_date
        return abs(diff.days)
    except ValueError:
        return "Wrong format? use YYYY-MM-DD format"


print(get_days_from_today(input))


# Task2
# min=1
# max=1000
# quantity=6

# if min<1 or max>1000 or min>=max or quantity<=0 or quantity>max-min+1:
#     lottery_list=[]
# else:
#     lottery_list = random.sample(range(min, max + 1), quantity)
# print(sorted(lottery_list))


def get_numbers_ticket(min, max, quantity):
    if min<1 or max>1000 or min>=max or quantity<=0 or quantity>max-min+1:
        return []
    else:
        lottery_list = random.sample(range(min, max + 1), quantity)
        return lottery_list.sort()

print(get_numbers_ticket(34,56,4))

# Task3

def normalize_phone(phone:str)-> str:
    clean_number = re.sub(r"\D", "", phone)
    if clean_number.startswith("380") and len(clean_number) == 12:
        clean_number="+"+clean_number
    elif clean_number.startswith("0") and len(clean_number) == 10:
        clean_number="+38"+clean_number
    else:
        return None
    return clean_number


raw_numbers = [
    "067\\t123 4567",
    "(095) 234-5678\\n",
    "+380 44 123 4567",
    "380501234567",
    "    +38(050)123-32-34",
    "     0503451234",
    "(050)8889900",
    "38050-111-22-22",
    "38050 111 22 11   ","45rt67894"
]

sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
print("Нормалізовані номери телефонів для SMS-розсилки:", sanitized_numbers)

# Task4
def get_upcoming_birthdays(users:list)-> list:
    today = datetime.today().date()
    upcoming_birthdays = []
    for user in users:
        birthday = datetime.strptime(user['birthday'], "%Y.%m.%d").date()
        birthday_this_year = birthday.replace(year=today.year)
        if birthday_this_year < today:
            birthday_this_year = birthday_this_year.replace(year=today.year + 1)
        days_until_birthday = (birthday_this_year - today).days
        
        if 0 <= days_until_birthday <= 7:
            congratulation_date=birthday_this_year
            day_of_week=congratulation_date.weekday()
            if day_of_week == 5:  
                congratulation_date += timedelta(days=2)
            elif day_of_week == 6:
                congratulation_date += timedelta(days=1)
            upcoming_birthdays.append({
                "name": user['name'],
                "birthday": user['birthday'],
                "congratulation_date": congratulation_date.strftime("%Y-%m-%d")
            })
    return upcoming_birthdays

users = [
    {"name": "John Doe", "birthday": "1985.04.23"},
    {"name": "Jane Smith", "birthday": "1990.04.26"}
]
upcoming_birthdays = get_upcoming_birthdays(users)
print("Список привітань на цьому тижні:", upcoming_birthdays)