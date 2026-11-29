import mysql.connector
from dotenv import load_dotenv
import os
load_dotenv()
def create_connection():
    connection=mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD'),
        database=os.getenv('DB_NAME')
    )
    return connection
if __name__=="__main__":
    try:
        connection=create_connection()
        print('Connected to DataShield Database successfully!!')
        connection.close()
    except mysql.connector.Error as error:
        print('MySQL connection failed:',error)