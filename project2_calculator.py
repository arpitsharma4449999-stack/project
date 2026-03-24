def apply_operation(func, x, y):
    return func(x,y)
def add(a,b):
    return a+b
def sub(a,b):
    return a-b 
def mul(a,b):
    return a*b
def divide(a,b):
    if b!=0:
        return a/b
    else:
        return 'error'
def sqrtroot(a):
    return a**2

def power(a,b):
    return a**b

def moduls(a,b):
    return(a%b)

def convertor(a):
    print("\ncurrency convertor")
    print("1. Rupee to doollar")
    print("2.Rupee to euro")
    print("2.Rupee to pound")

    choice=int(input("enter a choice"))

    if choice == 1:
        return a*87.5
    elif choice == 2:
        return a*102.36
    elif choice == 3:
        return a*101.81
    else:
        return "Invalid choice"
    
    
while True:
    print("====== simple calculator ========")
    print("1.addition")
    print("2.subtraction")
    print("3.multiply")
    print("4.division")
    print("5.square root")
    print("6.moduls")
    print("7.convertor of currency ruppe")

    choice = int(input("enter a choice1-8="))

    if choice == 8:
        print("exiciting calculator bye......")
        break
    if choice in [1, 2, 3, 4, 5, 6]:
         x= float(input("enter a number: "))
         y= float(input("enter a number: "))

         if choice == 1:
             result = apply_operation(add,x,y)
             print("the result addition is:", result)

         elif choice == 2:
               result = apply_operation(sub,x,y)
               print("the result subtraction is:", result)

         elif choice == 3:
                result = apply_operation(mul,x,y)
                print("the result multiplication is:", result)

         elif choice == 4:
                 result = apply_operation(divide,x,y)
                 print("the result division is:", result)

         elif choice == 5:
                 result = apply_operation(sqrtroot,x)
                 print("the result square root is:", result)

         elif choice == 6:
                 result = apply_operation(moduls,x,y)
                 print("the result moduls is:", result)

    elif choice == 7:
        amount=float(input("enter amount"))
        result = convertor(amount)
        print("the value of rupee in is:", result)

    else:
        print("invalid choice")


