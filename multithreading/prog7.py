# pip uninstall mysql-connector mysql-connector-python
# pip install mysql-connector-python==8.0.33

import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    port=3306
)

mycur = mydb.cursor()

mycur.execute("USE online_market")

# 1️⃣ SHOW TABLES
mycur.execute("SHOW TABLES")
print("Tables:")
for t in mycur:
    print(t)

# 2️⃣ SELECT * FROM stu
mycur.execute("SELECT * FROM market")
print("\nRecords:")
for row in mycur:
    print(row)

# # 3 INSERT 
# mycur.execute("insert into market values (5,'943466123','All types of items are available in discounted price','babysoap')")
# mydb.commit()
# print(mycur)


#4 update
mycur.execute("update market set store_id='30' where store_name='myntra' " )
mydb.commit()

mycur.execute("SELECT * FROM market")
print("\nRecords:")
for row in mycur:
    print(row)

