# Python Login/Register System with CustomTkinter & SQLite3

## 📌 Project Overview
This project is a **Login & Register System** built using:

- **Python**
- **CustomTkinter** (modern UI)
- **SQLite3** Database
- **dotenv** for loading environment variables

The project contains:
- **login.py** → Login window  
- **register.py** → Register window  
- **main.py** → Main window after successful login  
- **database.py** → Creates tables (SQLite3)  
- **mydata.py** → All database functions 
- **.env** → Contains database name (`Database_name=database.db`)  

---

## 📁 Project Structure
```

│-- login.py
│-- register.py
│-- main.py
│-- database.py
│-- mydata.py
│-- .env
│-- requirements.txt
│-- README.md
```

---

## 🔧 Requirements
Install all dependencies using:

```
pip install -r requirements.txt
```

### `requirements.txt` includes:
```
customtkinter
python-dotenv
```

> ⚠️ **Note:**  
`tkinter` and `sqlite3` do NOT need to be added because they come pre-installed with Python.

---

## 🗄️ Database
```
- Create a .env file and add your database name as follows :
	Database_name = your_database_name
-For example:
Database_name=users.db
```
---

## 🔐 Login System Workflow

### **login.py**
- User enters **username** and **password**
- The program checks:
  - Empty fields  
  - User existence in DB  
- On success → Opens **main.py**

### **register.py**
- User can create a new account  
- After saving user data to DB → Shows success message  

### **main.py**
- This window opens **after login**
- Shows a welcome message or main application features

---

## ▶️ Run the Project

Simply run:

```
python login.py
```

The login window will open:
- If user does not have an account → Click **Signup**
- After login → Automatically opens the **main window**

---

## 📜 About the Project
This project is ideal for:
- Beginners learning **CustomTkinter**
- Understanding **login/register logic**
- Using **SQLite3** in real applications
- Organizing multi-file Python projects

---


