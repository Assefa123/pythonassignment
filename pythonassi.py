print("please enter the first number")
print("please enter the second number")
print("please enter the operation that you want")
n1 = int(input())
n2 = int(input()) 
op = input() 
if op == '+':
    result = n1 + n2
elif op == '-':   
    result = n1 - n2
elif op == '/':   
    result = n1 / n2
elif op == '*':   
    result = n1 * n2
print(f"result = {result}")