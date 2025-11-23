from customtkinter import *
import mydata
from tkinter.messagebox import showwarning , showinfo

class Register(CTkToplevel):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.geometry("350x300")
        self.title('Signup')
        self.columnconfigure((0,2) , weight=0)
        self.columnconfigure(1 , weight=2)
        self.rowconfigure((0,1,2,3 ,4 ,5 ,6) , weight=0)
      

        self.label = CTkLabel(self , 
                              text="Signup Form" , 
                              font=CTkFont(size=25 , weight="bold"))
        self.label.grid(column =1 , row =0 , pady =20)
        

        self.name_input1 =CTkEntry(self, 
                                   placeholder_text="Enter first name and last name..." , 
                                   width=280 , 
                                   corner_radius=10)
        self.name_input1.grid(column =1 , row =2 )
        
        self.username_input2 =CTkEntry(self, 
                                       placeholder_text="Enter Username ..." , 
                                       width=280 , 
                                       corner_radius=10)
        self.username_input2.grid(column =1 , row =3 ,pady =15)
        self.username_input2.bind("<FocusOut>" , self.username_func)

        self.password_input3 =CTkEntry(self, 
                                       placeholder_text="Enter Password..." , 
                                       width=280 , 
                                       corner_radius=10, 
                                       show ='*' )
        self.password_input3.grid(column =1 , row =4  )
        self.password_input3.bind("<FocusOut>" , self.pass_func)


        self.pass_again_input4 =CTkEntry(self, 
                                         placeholder_text="Enter Password again ..." , 
                                         width=280 , 
                                         corner_radius=10 , 
                                         show ='*')
        self.pass_again_input4.grid(column =1 , row =5 ,pady =15)

        self.register_btn = CTkButton(self , 
                                    text="Signup" ,
                                    fg_color="#4A027D" , 
                                    hover_color="#6602AD",
                                    corner_radius=10, 
                                    width=280, 
                                    command=self.user_register)
        self.register_btn.grid(column =1 , row =6 , pady =(10 ,0))


    def user_register(self):
        name = self.name_input1.get()
        username =self.username_input2.get()
        password =self.password_input3.get()
        password_again =self.pass_again_input4.get()

        if password == password_again:
            mydata.add_username(name , username , password)
            showinfo("ok" , " Information saved")
            self.destroy()
        else:
            showwarning("Warning" , "The passwords are not equal. ")
            self.password_input3.focus()


    def username_func(self , event):
        username = self.username_input2.get()  
        username_db =mydata.get_user(username)

        if not username:
           showwarning("Warning" , "Username is empty.")    
           self.username_input2.focus()  
        elif len(username)<8:
            showwarning("Warning" , "Username must be more than 8 characters.")    
            self.username_input2.focus()  
        elif username.isalnum():
            showwarning("Warning" , "Use the following characters.\n @#$_^&* ")
            self.username_input2.focus()
        elif username_db and username_db[0]== username:
            showwarning("Warning" , "The username is duplicate. Choose another one. ")
            self.username_input2.focus()     

    def pass_func(self , e):
        password = self.password_input3.get()

        if not password:    
            showwarning("Warning" , "The password is empty")    
            self.password_input3.focus()    
        elif len(password) <8 :
            showwarning("Warning" , "Password must be more than 8 characters.")    
            self.password_input3.focus()  
        elif password.isnumeric():
            showwarning("Warning" , "The password is only numbers, please add a word.")    
            self.password_input3.focus()  
        elif password.isalpha():
            showwarning("Warning" , "The password is only letters, please add numbers.")    
            self.password_input3.focus()  

                

