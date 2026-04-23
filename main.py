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
