n=int(input("enter the number:"))
f=0
for i in range(2,n):
    if n%i==0:
        f=1
        break
n1=n
s=0
k=0
if(f==0):
    while n>0:
        r=int(n%10)
        if r>0:
            s=(s*10)+r
        n=n/10
    for i in range(2,s):
        if s%i==0:
            k=1
            break
    if k==0:
        print(n1,"-> reverse ",s,"-> Both prime -> twisted prine")
    else:
        print("Both is not prime")
else:
    print("not prime")