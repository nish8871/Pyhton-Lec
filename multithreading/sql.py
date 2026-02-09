import mysql.connector

db=mysql.connector.connect(
    host='localhost',
    user='root',
    password='root',
    port=3306
)

cur=db.cursor()

cur.execute("show databases")

for i in cur:
    print(i)