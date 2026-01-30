n=int(input("enter the  number:"))
k=int(input("rotate:"))
def fun(n,k):
    n1=0
    i=0
    while i<k:
        r=n%10
        n1=(n1*10)+r
        n=n//10
        i=i+1
    n2=str(n)
    n3=str(n1)
    var=n3+n2
    return int(var)
var=fun(n,k)
print(var)
