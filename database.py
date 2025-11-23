import sqlite3
from dotenv import load_dotenv
import os
load_dotenv()
base_dir = os.path.dirname(os.path.abspath(__file__))
my_db = os.path.join(base_dir ,os.getenv('Database_name') )


def create_tables():
    connection = sqlite3.connect(my_db)
    cursor = connection.cursor()
    # register tables
    cursor.execute(
    '''
    CREATE TABLE IF NOT EXISTS users  (
        name NVARCHAR(50) NOT NULL,
        username VARCHAR(20) NOT NULL UNIQUE PRIMARY KEY,
        password NVARCHAR(18) NOT NULL

    )

    '''
    )


    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_tables()
    print("Tables created successfully!")


