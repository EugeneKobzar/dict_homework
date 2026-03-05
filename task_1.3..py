text = input("Enter your text: ")
frequency_num = {}
original_case = {}
for char in text:
    if char.isalpha():
        lower_char = char.lower()
        if lower_char in frequency_num:
            frequency_num[lower_char] = frequency_num[lower_char] + 1
        else:
            frequency_num[lower_char] = 1
            original_case[lower_char] = char
result = []
for key, value in frequency_num.items():
    original = original_case[key]
    result.append(f'"{original}" - {value}')
print(", ".join(result))