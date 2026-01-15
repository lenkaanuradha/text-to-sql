import sqlite3

#set up connection'
connection = sqlite3.connect('students.db')

#creating cursor object to insert , create and retrieve data
cursor = connection.cursor()

table_info ="""CREATE TABLE  STUDENT(
      NAME VARCHAR(100),
      CLASS varchar(10),
      SECTION VARCHAR(10),
      MARKS INTEGER
    );"""

cursor.execute(table_info)

#insert data into table
cursor.execute('''INSERT INTO STUDENT VALUES ('Anuradha', 'datascience', 'A', 85)''')
cursor.execute('''INSERT INTO STUDENT VALUES ('Rohit', 'datascience', 'B', 50)''')
cursor.execute('''INSERT INTO STUDENT VALUES ('Sneha', 'python', 'C', 65)''')
cursor.execute('''INSERT INTO STUDENT VALUES ('Amit', 'devops', 'A', 40)''')
cursor.execute('''INSERT INTO STUDENT VALUES ('tarun', 'devops', 'A', 100)''')

#retrieve data from table
data = cursor.execute('''SELECT * FROM STUDENT''')
for i,row in data:
    print("row",{i},row)

#commit and close connection
connection.commit()
connection.close()