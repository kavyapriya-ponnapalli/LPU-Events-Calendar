import psycopg2

connection = psycopg2.connect(
    host="localhost",
    database="student",
    user="postgres",
    password="Kavya@2",
    port="5432"
)

cursor = connection.cursor()
cursor.execute("SELECT * FROM eventss")

rows = cursor.fetchall()

for row in rows:
    print(row)

cursor.close()
connection.close()