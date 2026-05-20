num1 = float(input("enter the first number"))
num2 = float(input("enter the first number"))
operation = input("choose the operation(+,-,*,/): ")

match operation:
    case'+':
        print(num1 + num2)

    case'-':
        print(num1 - num2)   

    case'*':
        print(num1 * num2) 

    case'/':
        print(num1 / num2) 
    case _:
         print("invalid operation.")
               

