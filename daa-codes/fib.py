import sys
def fib_recursive(n):
    if n<0 :
        print("enter correct number")
    if n == 0:
        return 0
    if n == 1:
        return 1
    else :
        return fib_recursive(n-1) + fib_recursive(n-2)

def recursive_series(n):
    series=[]
    for i in range(n+1):
        series.append(fib_recursive(i))
    print("recursive number series till nth number : ")
    print(series)


def fib_non(n):
    series =[]
    if n<0:
        raise ValueError("enter positive number")
    
    if n==0:
        return 0
    
    if n==1 : 
        return 1
    
    a=0
    b=1
    
    for i in range(2,n+1):
        c=a+b
        a=b
        b=c

    return b

def non_rec_series(n):
    series=[]   
    for i in range(n+1):
        series.append(fib_non(i))
    print("fib non recursive series: ")
    print(series)

def menu():
    while True:
        print("1. recursive")
        print("\n2. non recursive")
        print("\n3.exit")

        choice=int(input("enter your choice: "))

        if choice==1:
            n=int(input("enter the number: "))
            recursive_series(n)
        
        elif choice==2:
            n=int(input("enter the number: "))
            non_rec_series(n)

        elif choice == 3: 
            print("exiting the program")
            sys.exit()
        
        else: 
            print("enter valid number")

menu()
