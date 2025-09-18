
def maximun_of_three(first, second, third):
    if first >= second and first >= third:
        return first
    elif second >= first and second >= third:
        return second
    else:
        return third

if __name__ == "__main__":
    first_number = 0
    second_number = 0
    third_number = 0

    while True:
        try:
            str_first_number = input("Enter the first number: ")
            first_number = int(str_first_number)
            str_second_number = input("Enter the second number: ")
            second_number = int(str_second_number)
            str_third_number = input("Enter the gitthird number: ")
            third_number = int(str_third_number)
            break
        except ValueError:
            print("Invalid input. Please enter numeric values.")
            continue

    maximun_number = maximun_of_three(first_number, second_number, third_number)
    print("The maximun number is: " + str(maximun_number))