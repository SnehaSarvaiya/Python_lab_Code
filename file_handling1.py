old_word = "Computers"      # word to be replaced
new_word = "AI"      # word to replace with

# Step 1: Read the original file
with open("input.txt", "r") as f:
    content = f.read()

# Step 2: Replace all occurrences of the word
modified_content = content.replace(old_word, new_word)  # replaces all matches [web:70][web:74]

# Step 3: Save the modified content into a new file
with open("output1.txt", "w") as f_out:
    f_out.write(modified_content)  # write updated text to another file [web:71][web:79]





