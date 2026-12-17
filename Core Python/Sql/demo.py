# import mysql.connector as c 
# con = c.connect(host="localhost", user="root", password="Prince@08", database="demo")


# # if con.is_connected():
# #     print("Connection Successful")
# # else:
# #     print("Connection Failed")
    
# cur = con.cursor()
# # cur.execute("create database if not exists demo")
# cur.execute("show tables")
# for i in cur:
#     print(i)

import mysql.connector as c

con = c.connect(host="localhost", user="root", password="Prince@08", database="demo")
cur = con.cursor()

# Make sure the table exists first
# cur.execute("create table if not exists emp(eid int, name varchar(20))")

qur = "insert into emp values(%s, %s)"
val2 = [(18, "virat"), (45, "Rohit"), (17, "ABD")]

# cur.executemany(qur, val2)
# con.commit()

# print(cur.rowcount, "rows affected")

cur.execute("select * from emp")
d=cur.fetchall()
for i in d:
    print(i)




cur.close()
con.close()