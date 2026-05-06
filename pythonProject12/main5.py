def liste(a, b):
    l3=[]
    i=0
    while i < (len(a)):
        if a[i] in b:
            l3.append(a[i])
        i=i+1
    return l3



l1,l2=[2,3,4],[3,4,5]
print(liste(l1, l2))
