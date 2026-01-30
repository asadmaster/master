n=int(input("enter the number"))
k=1
for i in range(1,n+1):
    for j in range(i,1,-1):
        print(k,end=" ")
        k=k+1
    print()