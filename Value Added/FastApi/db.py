import mysql.connector 
connection = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "India12345",
    database = "vac_db"
)
print("Database connected successfully")



cursor = connection.cursor()

query = ''' insert into students (name, email, course) values (%s, %s, %s) '''



values = ("Rahul","rahul@gmail.com","MCA")

cursor.execute(query, values)

connection.commit()

print("Student inserted successfully")

