import sqlite3
conn = sqlite3.connect('database.sqlite')
print("Opened database successfully")
conn.execute(
    '''CREATE TABLE IF NOT EXISTS CLASS_9
    (SNO INT PRIMARY KEY NOT NULL,
    Roll_no INT NOT NULL,
    Name TEXT NOT NULL,
    AGE INT DEFAULT (15),
    Gender TEXT NOT NULL,
    Email_id TEXT NOT NULL,
    Contact_number INT NOT NULL);'''
)
print("Table created successfully")

query = '''INSERT INTO CLASS_9(SNO, Roll_no, Name, AGE, Gender, Email_id, Contact_number)
VALUES (?,?,?,?,?,?,?)'''

data = [(1,1, 'Daud', 15, 'Male', 'daud@gmail.com', 382782634),
        (2,2, 'Ali', 13, 'Male', 'ali@gmail.com', 427654426),
        (3,3, 'Abdul', 16, 'Male', 'ABD@gmail.com', 572548255)]

conn.executemany(query, data)
conn.commit()
print("Records Created Successfully")

import pandas as pd
tables = pd.read_sql('''SELECT * FROM sqlite_master WHERE type = 'table';''', conn)
print(tables)
CLASS_9d = pd.read_sql('''SELECT * FROM CLASS_9;''', conn)
print(CLASS_9d)