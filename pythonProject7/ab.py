A=[[1,2,3],[4,5,6],[7,8,9]]
B=[[1,0,0],[0,1,0],[0,0,1]]

C=[[0 for i in range(3)]for j in range(3)]

for c in C:
    print(c)
print("----------")

for i in range(len(C)):
    for j in range(len(C[0])):
        C[i][j]= A[i][j]+B[i][j]

for c in C:
    print(c)
print("----------")    
