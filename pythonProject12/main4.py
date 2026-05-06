l1,l2=[2,3,4],[3,4,5]
a=len(l1)
b=len(l2)
if a != b:
    print("Non")
else:
    l3=[]

    i=0
    while i < (a):
        l3.append(l1[i] * l2[i])
        i=i+1

    print(l3)
