number = int(input("Enter a day's number: "))
days = {1: "Monday",
        2: "Tuesday",
        3: "Wednesday",
        4: "Thursday",
        5: "Friday",
        6: "Saturday",
        7: "Sunday",
}
if number in days:
    day_name = days[number]
    print(number, "-", day_name)
else:
    print(f"Sorry, there is no day on the count {number}.")
