import mysql.connector

db=mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    port=3306

)

cur1=db.cursor()

cur1.execute("create database if not exists python")
print("Database created..")
cur1.execute("use python")
print("Database changed to pyhton")
cur1.execute("""create table if not exists syllabus( 
                        SL_No int primary key,
                        Topic varchar(40),
                        Module int)""")   

cur1.execute("desc syllabus")

for i in cur1:
    print(i)

cur1.execute("insert into syllabus values(3,'List',4 )")
db.commit()
print("Inserted Successfully")

cur1.execute("select * from syllabus")

for i in cur1:
    print(i)

