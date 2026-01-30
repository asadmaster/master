n=int(input("ente the numner:"))
def faet(x):
    if x==1:
        return 1
    else:
        return x*faet(x-1)
s=0
while n>0:
    r=n%10
    s=s+faet(r)
    n//=10
print(s)
