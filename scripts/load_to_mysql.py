import mysql.connector
import csv

# Step 1: Connect to MySQL
connection = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Blue_1487031",
    database = "project17A"
)

cursor = connection.cursor()

# Step 2: Open parsed CSV
with open('../data/processed/cleaned_logs.csv','r') as file:
    csv_data = csv.reader(file)
    next(csv_data) #skip header row

    # Step 3: insert rows into table
    for row in csv_data:
        cursor.execute("""
            insert into log_data (timestamp, level, message)
            values (%s, %s, %s)
        """,row)
# Step 4: commit and close

connection.commit()
cursor.close()
connection.close()

print("Success! Data successfully loaded into MySQL!")
