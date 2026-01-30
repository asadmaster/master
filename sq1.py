import sqlite3 as sq
conn=sq.connect("asad.db")
cursor=conn.cursor()

cursor.execute("select * from stud where name like'%a%'")
ro=cursor.fetchall()
print(ro)
conn.commit()
conn.close()