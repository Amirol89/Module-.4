smallest = None
largest = None
while True:
    user_input = input("Enter a number(empty to quit): ")
    if user_input == "":
        break

    number = float(user_input)
    if smallest is None or number < smallest:
        smallest = number

    if largest is None or number > largest:
        largest = number

if smallest is not None:
    print("smallest number: ", smallest)
    print("largest number: ", largest)
else:
    print("no number were entered")