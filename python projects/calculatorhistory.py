
def save(a):
    
    file = open("output.txt", "a")
    file.write(f"{a}\n")
    print("\n")
    file.close()
    
def clear():
    with open("output.txt", "w") as file:
        pass
    print("history cleared")
def display():
    with open("output.txt", "r") as file:
       content = file.readlines()
       if len(content)==0 :
           print("no history found")
       else:
           for line in reversed(content):
               print(line.strip())
      
while True:
    print("Enter \n1. for calculation \n 2.History \n 3.clear \n 4.exit \n")
    n=int(input("enter your choice : "))
    if n==1:
        x=float(input("enter the first part : "))
        y=input("enter the operator: ").strip()
        z=float(input("enter the second part: "))
        match y:
          case '+':
              a=x+z
              print(f"the addition is {a}")
              u=(f"{x} {y} {z} = {a}")
              save(u)
          case '-':
              b=x-z
              print(f"the substraction is {b}")
              u=(f"{x} {y} {z} = {b}")
              
              save(u)
          case '*':
              c=x*z
              print(f"the product is {c}")
              u=(f"{x} {y} {z} = {c}")
              save(u)
          case '/':
              d=x/z
              print(f"the division is {d}")
              u=(f"{x} {y} {z} = {d}")
              save(u)
          case _:
              print("invalid ") 
              print("enter correct operator.")
        
    elif n==2:
        print("Your previous operations are: \n")
        display()
    elif n==3:
        print(" clearing the previous saved history \n")
        clear()
        
    else:
        print("exiting ....")
        exit()
print("thanks for using the calculator .Have a nice day")

