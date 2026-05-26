# Longest Substring Program

string = input("Enter a string: ")

longest = ""
current = ""

for char in string:
    if char in current:
        index = current.index(char)
        current = current[index + 1:]

    current += char

    if len(current) > len(longest):
        longest = current

print("Longest substring:", longest)
print("Length:", len(longest))