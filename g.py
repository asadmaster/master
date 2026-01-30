import sqlite3 as sq
conn=sq.connect("asad.db")
cursor = conn.cursor()
cursor.execute('''CREATE TABLE Stud (
 roll_no INTEGER PRIMARY KEY,
 name TEXT(20),
 city TEXT(20),
 age INTEGER
 )''')
cursor.execute("INSERT INTO Stud VALUES (1, 'RAM', 'VALSAD', 23);")
cursor.execute("INSERT INTO Stud VALUES (2, 'MIRA', 'VALSAD', 20);")
cursor.execute("INSERT INTO Stud VALUES (3, 'ANJALI', 'VAPI', 22);")
cursor.execute("INSERT INTO Stud VALUES (4, 'MANOJ', 'VAPI', 24);")
cursor.execute("INSERT INTO Stud VALUES (5, 'ROHIT', 'SURAT', 22);")
cursor.execute("INSERT INTO Stud VALUES (6, 'ALOK', 'SURAT', 23);")
cursor.execute("INSERT INTO Stud VALUES (7, 'SNEHA', 'VAPI', 23);")
cursor.execute("INSERT INTO Stud VALUES (8, 'RIDHDHI', 'VALSAD', 23);")
cursor.execute("INSERT INTO Stud VALUES (9, 'MILAN', 'VALSAD', 20);")
cursor.execute("INSERT INTO Stud VALUES (10, 'RAMILA', 'SURAT', 21);")
cursor.execute('SELECT * FROM Stud')
records = cursor.fetchall()
print(records)
conn.commit()
conn.close()