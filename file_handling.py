f = open("demo.txt", "r")
print(f.read())
f.close()
# read from input file
with open("demo.txt", "r") as f:
    text = f.read()

# remove simple punctuation (optional)
for ch in ",.!?;:":
    text = text.replace(ch, " ")

# split into words
words = text.split()

# count frequency using a dictionary
freq = {}
for w in words:
    w = w.lower()          # make case-insensitive
    if w in freq:
        freq[w] += 1
    else:
        freq[w] = 1

# write result to output file
with open("output.txt", "w") as out:
    for word, count in freq.items():
        out.write(f"{word} : {count}\n")

