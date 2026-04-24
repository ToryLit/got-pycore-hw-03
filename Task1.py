from datetime import datetime, timedelta

# Task1


def get_days_from_today(date: str) -> int:
    try:
        input_date = datetime.strptime(date, "%Y-%m-%d").date()
        today = datetime.today().date()

        diff = today-input_date
        return diff.days
    except ValueError:
        return "Wrong format? use YYYY-MM-DD format"


input = "2027-02-01"
print(get_days_from_today(input))
