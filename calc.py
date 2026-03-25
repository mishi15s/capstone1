print("Welcome to Calculator🧮")
num1=int(input("Enter the first number:"))
num2=int(input("Enter the second number:"))
op=input("Enter the operation(+,-,*,/):")
if op=="+":
    r1=num1+num2
    print(f"Result:{r1}")
elif op=="-":
    r1=num1-num2
    print(f"Result:{r1}")
elif op=="*":
    r1=num1*num2
    print(f"Result:{r1}")
elif op=="/":
    r1=num1/num2
    print(f"Result:{r1}")
    
