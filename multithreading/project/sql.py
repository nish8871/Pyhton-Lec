import mysql.connector

conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="root"
)

cur=conn.cursor()

cur.execute("show databases")
data=cur.fetchall()

for i in data:
    print(i)

cur.execute("use python")
print("success")

cur.execute("show tables")
data=cur.fetchall()
for i in data:
    print(i)

cur.execute("select * from syllabus")
data=cur.fetchall()
print("slno","name","hour")
for i in data:
    slno=i[0]
    name=i[1]
    hour=i[2]
    
    print(slno,name,hour)