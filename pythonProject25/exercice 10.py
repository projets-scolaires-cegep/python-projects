import sqlite3

fi="exercice10.sq3"
co=sqlite3.connect(fi)
cur=co.cursor()

table="create table if not exists Client (No_client int, nom varchar(50), ville varchar(50), NAS varchar(9))"
cur.execute(table)

l=["No_client?","nom?","ville?","NAS?"]
for i in range(5):
 w=input(l[0])
 x=input(l[1])
 y=input(l[2])
 z=input(l[3])
 l2=[(w,x,y,z)]
 for j in l2:
  co.execute("insert into Client values (?,?,?,?)",j)

co.commit()
cur.close()
co.close()




