print("welcome to my second simple calc")
print("if your tired press quit")
count=0
while True:
    num1=float(input("enter first number: "))
    num2=float(input("enter second number: "))
    operation=input("choose operation(+,-,*,/): " \
    "or type 'quit' to exit: ")
    if operation=="+":
        print(num1+num2)
        count+=1
    elif operation=="-":
        print(num1-num2)   
        count+=1
    elif operation=="*":
        print(num1*num2)
        count+=1
    elif operation=="/":
     
        print(num1/num2)
        count+=1
    elif operation.lower() == "quit":
        print("Goodbye!")
        print(f"You performed {count} operations.")
        break
    else:
        print("Invalid operation. Please try again.")

       