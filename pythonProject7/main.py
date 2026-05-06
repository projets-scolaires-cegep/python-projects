Fibonacci=(0,1)
fin=int(input("Nombre de nombres?"))
for i in range(0,fin-2):
    Fibonacci+=(Fibonacci[-1]+Fibonacci[-2],)
print("Fibonacci correspondant",Fibonacci)
