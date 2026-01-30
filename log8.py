n=int(input("emter the number:"))
list=[]
for i in range(n):
    list.append(input("enter the elemat:"))
list1=list.copy()
list.reverse()
if list==list1:
    print("pailedrom")
else:
    print("not pailedrom")