word = input("Enter the word to search: ")

filename = "demo.txt"   # your text file name

line_numbers = []

with open(filename, "r") as f:
    for lineno, line in enumerate(f, start=1):   # lineno = 1,2,3,...
        words_in_line = line.split()
        if word in words_in_line:                # checks exact word match
            line_numbers.append(lineno)

if line_numbers:
    print(f"'{word}' occurs in lines:", line_numbers)
else:
    print(f"'{word}' does not occur in the file.")
