from main import Employe

employe1 = Employe("Alice", "Durand", "F", 101)
employe2 = Employe("Bob", "Martin", "M", 102)
employe3 = Employe("Charlie", "Dupont", "M", 103)

employes = [employe1, employe2, employe3]

for emp in employes:
    print("---employe---")
    print(emp)
    print()