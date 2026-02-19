inch_to_cm = 2.54
while True:
    inches = float(input("Enter length in inches: "))
    if inches < 0:
        print("program ended")
        break
    cm = inch_to_cm * inches
    print(f"{inches} inches is {cm:.2f} cm")