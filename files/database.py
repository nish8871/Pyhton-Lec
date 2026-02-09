import mysql.connector


db=mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    port=3306

)

cur=db.cursor()
cur.execute("use python")
cur.execute("select * from syllabus")
# rows = cur.fetchall()

for row in cur:
    print(row)