s = "1231234"

current_substring = ""
number_substrings = []

for char in s:
    if char.isdigit():
        current_substring += char
    elif current_substring:
        number_substrings.append(current_substring)
        current_substring = ""

if current_substring:
    number_substrings.append(current_substring)

for substring in number_substrings:
    print(substring)
