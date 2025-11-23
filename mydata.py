import sqlite3
from database import my_db

def add_username(name , username , password):
    connection = sqlite3.connect(my_db)
    cursor = connection.cursor()
    cursor.execute("INSERT INTO users(name , username , password ) VALUES(? , ? , ? )", (name , username , password ))

    connection.commit()
    connection.close()


def get_user(username):
    connection = sqlite3.connect(my_db)
    cursor = connection.cursor()
    cursor.execute("SELECT username FROM users WHERE username =?", (username ,))
    value = cursor.fetchone()
    connection.close()
    return value   


 

def get_current_login(username , password):
    connection = sqlite3.connect(my_db)
    cursor = connection.cursor()
    cursor.execute("SELECT username , password FROM users WHERE username =?  AND password=?", (username , password))
    results = cursor.fetchone()
    connection.close()
    return results     