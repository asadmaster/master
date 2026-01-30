n=int(input("enter the number:"))
for i in range(n+1):
    l=i
    s=0
    while l>0:
        r=int(l%10)
        if r>0:
            s=s+(r*r*r)
        l=l/10
    if(s==i):
        print(s,end=' ')
