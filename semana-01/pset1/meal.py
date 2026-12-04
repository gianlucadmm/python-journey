def main():
    time = input("What time is it? ")
    time_converted = convert(time)
    if 7 <= time_converted <= 8:
        print("breakfast time")
    elif 12 <= time_converted <= 13:
        print("lunch time")
    elif 18 <= time_converted <= 19:
        print("dinner time")


def convert(time):
    hour, min = time.split(":")
    hour = float(hour)

    if min.endswith("a.m.") or min.endswith("p.m."):
        min, meridian = min.split()
        if meridian == "p.m.":
            hour += 12

    min = float(min) / 60
    
    return hour + min


if __name__ == "__main__":
    main()