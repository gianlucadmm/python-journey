def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if two_letters(s) and plate_len(s) and plate_numbers(s) and non_alphanumeric(s):
        return True
    else:
        return False

def two_letters(s):
    if s[:1].isalpha():
        return True
    else:
        return False

def plate_len(s):
    if 2 <= len(s) <= 6:
        return True
    else:
        return False

def plate_numbers(s):
        not_seen_number = True
        for c in s:
            if c.isdecimal() and not_seen_number:
                if c == "0":
                    return False
                else:
                    not_seen_number = False
            if c.isalpha() and not not_seen_number:
                return False

        return True


def non_alphanumeric(s):
    if s.isalnum():
        return True
    else:
        return False

main()