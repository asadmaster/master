n=int(input("how main do you whe:"))
l=[]
for i in range(n):
    l.append(int(input("enter the number:")))
for i in range(n):
    f=0
    for j in range(i):
        if l[i]==l[j]:
            f=1
            break
    if(f==0):
        print(l[i],end=" ")