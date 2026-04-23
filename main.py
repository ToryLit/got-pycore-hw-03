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