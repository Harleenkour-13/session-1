# Remove Duplicates Program

text = input("Enter a string: ")
result = ""

for char in text:
    found = False

    for r in result:
        if char == r:
            found = True
            break

    if found == False:
        result = result + char

print("String after removing duplicates:", result)