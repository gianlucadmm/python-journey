tweet = input("Input: ")
print("Output: ", end="")
for letter in tweet:
    if letter not in "aeiouAEIOU":
        print(letter, end="")