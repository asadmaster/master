l=[1,[2,[3,4],5],6]
l1=[]
for i in range(len(l)):
    if isinstance(l[i], list):
        for j in range(len(l[i])):
            if isinstance(l[i][j], list):
                for k in range(len(l[i][j])):
                    if isinstance(l[i][j][k], list):
                        break
                    else:
                        l1.append(l[i][j][k])
            else:
                l1.append(l[i][j])
    else:
        l1.append(l[i])
print(l1)