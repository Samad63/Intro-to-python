text = "IIT Dharwad was founded in 2016"
vowels = consonants = digits = spaces = 0
for ch in text.lower():
    if ch in "aeiou":
        vowels += 1
    elif ch.isalpha():
        consonants += 1
    elif ch.isdigit():
        digits += 1
    else:
        spaces += 1
print(vowels, consonants, digits, spaces)


