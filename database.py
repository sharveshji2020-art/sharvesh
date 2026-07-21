#vs code connect to Mysql database
import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="sha2007sadie03siku8374",
    database="it"
)
print("Connected to the database successfully!")
query = "SELECT * FROM it"
df = pd.read_sql(query, conn)
print(df)
plt.figure(figsize=(14,10))
plt.subplot(2,2,1)
plt.plot(df["age"], df["department"],color='blue')
plt.xlabel("Age")
plt.ylabel("Department")
plt.title("Age vs Department-Line Chart")
plt.show()
#bar chart
plt.subplot(2,2,2)
plt.bar(df["age"], df["department"],color='green')
plt.xlabel("Age")
plt.ylabel("Department")
plt.title("Age vs Department-Bar Chart")
plt.show()
