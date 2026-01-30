n=int(input("enter the number:"))

for i in range(1,n+1):
    for j in range(1,n+1):
        if i==n or i==1 or j==1 or j==n or i==j or j+i==n-1 or i==n-1 or j==n-1 :
                print('*',end=' ')     
        else:
            print(end='  ')
        
    print()