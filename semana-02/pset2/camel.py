def main():
    variable_name = input("camelCase: ")
    snake_case(variable_name)


def snake_case(camelCase):
    print("snake_case: ", end="")
    for letter in camelCase:
        if letter.isupper():
            print("_", end="")
        print(letter.lower(), end="")


main()