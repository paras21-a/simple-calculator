try:
    a = int(input("enter the first number : "))
    b = int (input("enter the second number :  "))

    print("what operation you want to perform \n press + for addition\n press - for subtraction \n press * for multiplication\n press / for division")
    o = input("enter operation: ")
    match o:
        case "+":
             print(f"the result a+b = {a+b}")
    
        case "-":
            print(f"the result a-b = {a-b}")
        case "*":
            print(f"the result a*b = {a*b}")

        case "/":
            print(f"the result a/b = {a/b}")

        case default: 
             print("there was an error")

      
except Exception as e:

    print("enter valid values of a and b")



