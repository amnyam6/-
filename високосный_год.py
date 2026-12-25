year_str = input("Enter year: ").strip()

if not year_str.isdigit():
    print("Error: year must contain only digits.")
elif len(year_str) != 4:
    print("Error: year must be 4 digits (1000-9999).")
else:
    year = int(year_str)
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        print(year, "is a leap year.")
    else:
        print(year, "is not a leap year.")