def number(num):
    if num <= 1:
        print("prime : no")
        return
    for i in range(2, num):
        if num % i == 0:
            print("prime : no")
            return
    else:
        print("prime : yes")


def even_odd(num):
    if num % 2 == 0:
        print("Type : even")
    else:
        print("Type : odd")


def squar_number(num):
    result = num * num
    print("Square : ", result)


while True:
    print("Enter Number for Start or enter 'stop' to exit")
    num = input("Enter your number : ")

    if num == 'stop':
        print("Good bye")
        break
    else:
     try:
        num =int (num)
        number(num)
        even_odd(num)
        squar_number(num)
     except ValueError :
        print("Error : Wrong value please try Agian 🔄️")