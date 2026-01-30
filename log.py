n=int(input("ente the number:"))
k=0
e=0
o=0
while n>0:
    r=int(n%10)
    if(r>0):
        if(r%2==0):
            e=e+1
        else:
            o=o+1
        k=k+1
    n=n/10
print('total digits:',k)
print('even digits:',e)
print('odd digits:',o)