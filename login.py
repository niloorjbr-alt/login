from customtkinter import *
from register import Register
from tkinter.messagebox import showwarning , showinfo
import mydata
import main


class Login(CTk):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.geometry("350x300")
        self.title('Login')
        self.columnconfigure((0,2) , weight=0)
        self.columnconfigure(1 , weight=2)
        self.rowconfigure((0,1,2,3,4) , weight=0)

        self.label = CTkLabel(self , 
                              text="Login Form" , 
                              font=CTkFont(size=25 , weight="bold"))
        self.label.grid(column =1 , row =0 , pady =20)

        self.username_input1 =CTkEntry(self, 
                                       placeholder_text="Enter your name or username..." ,
                                         width=280 , 
                                         corner_radius=10)
        self.username_input1.grid(column =1 , row =1 ,pady =15 )

        self.password_input2 =CTkEntry(self, 
                                       placeholder_text="Enter your password..." , 
                                       width=280 , 
                                       corner_radius=10, 
                                       show ='*')
        self.password_input2.grid(column =1 , row =2 )

        self.login_btn =CTkButton(self , 
                                  text="login" , 
                                  fg_color="#4A027D" , 
                                  hover_color="#6602AD",
                                  corner_radius=10, 
                                  width=280,
                                  command=self.login_user
                                  )
        self.login_btn.grid(column =1 , row =3 , pady =20 )

        self.text1 = CTkButton(self , 
                               text="Not a member? signup" , 
                               fg_color="transparent",
                               hover=None,
                               text_color="#4A027D",
                               command= self.register_window
                               )
        self.text1.grid(column =1 , row =4 )


        self.open_window =None
    def register_window(self):
        if self.open_window is None or not self.open_window.winfo_exists():
            self.open_window=Register(self)
        else:
            self.open_window.focus()

    def login_user(self ):
        username =self.username_input1.get()
        password = self.password_input2.get()
        user_pass_db = mydata.get_current_login(username , password)  
        if not username:
            showwarning("Warning" , "Username is empty.")    
            self.input1.focus()
        elif not password:
            showwarning("Warning" , "The password is empty")    
            self.password_input2.focus()
        elif not user_pass_db :
            showwarning("Warning" , "Username and password do not exist. Register.")
        else:
            self.destroy()
            self.show_main_page = main.Main()
            self.show_main_page.mainloop()
            
               

window =Login()
window.mainloop()
