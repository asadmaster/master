
n1=int(input("enter the numder:"))
n2=int(input("enter the numder:"))
o=str(input("enter the operation:"))
def siw():
    if o=='+':
        a=n1+n2
        return a
    elif o=='-':
        a=n1-n2
        return a
    elif o=='*':
        a=n1*n2
        return a
    elif o=='/':
        a=n1/n2
        return a
    else:
        print("erro")
a=siw()
print(a)
