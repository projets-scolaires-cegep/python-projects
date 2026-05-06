from main import Point
import copy

a = Point(3, 5)

b = a

c = copy.deepcopy(a)

print("Avant modification :")
print("a :", end=" "); a.afficher()
print("b :", end=" "); b.afficher()
print("c :", end=" "); c.afficher()

a.x = 10
a.y = 20

print("\nAprès modification de a :")
print("a :", end=" "); a.afficher()
print("b :", end=" "); b.afficher()
print("c :", end=" "); c.afficher()