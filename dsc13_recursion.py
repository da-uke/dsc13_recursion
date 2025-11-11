def numbers(num,max):
    print(num+1)
    if max>num+1:
        numbers(num+1,max)
a=int(input("Enter number"))
numbers(0,a)
def factorial(num,extra):
    extra=num*extra

    if num<=1:
        print(extra)
        return
    factorial(num-1,extra)
a=int(input("Enter number"))
factorial(a,1)
def fact(n):
    if n==1 or n==0:
        return 1
    return n*fact(n-1)
print(fact(a))