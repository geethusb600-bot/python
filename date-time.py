import datetime

# Current date and time
now = datetime.datetime.now()
print("Current date and time:", now)

# Only current date
today = datetime.date.today()
print("Today's date:", today)

# Creating a specific date
my_birthday = datetime.date(2007, 9, 12)
print("My birthday:", my_birthday)

# Accessing parts of the date
print("Year:", today.year)
print("Month:", today.month)
print("Day:", today.day)