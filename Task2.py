import random


# Task2
def get_numbers_ticket(min, max, quantity):
    if min < 1 or max > 1000 or min >= max or quantity <= 0 or quantity > (max - min + 1):
        return []
    else:
        try:
            lottery_list = random.sample(range(min, max + 1), quantity)
            lottery_list.sort()
            return lottery_list
        except ValueError:
            return []


print("Your lottery numbers are:", get_numbers_ticket(34, 156, 4))
