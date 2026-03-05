roman = input("Enter a Roman numeral only: ").upper()
values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "M": 1000}
valid = True
for char in roman:
    if char not in values:
        valid = False
        break
if not roman or not valid:
    print("Incorrect output, please check your input.")
else:
    total = 0
    for i in range(len(roman)):
        current = values[roman[i]]
        if i + 1 < len(roman):
            next_value = values[roman[i + 1]]
            if current < next_value:
                total = total - current
            else:
                total = total + current
        else:
            total = total + current
    print("Your Roman-Arabic numeros translation is: ", total)

