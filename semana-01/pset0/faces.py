def main():
    text = input("Type: ")
    convert(text)

def convert(text):
    new_text = text.replace(":)", "🙂").replace(":(", "🙁")

    print(new_text)

main()