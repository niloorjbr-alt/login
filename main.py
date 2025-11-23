from customtkinter import *



class Main(CTk):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.geometry("500x400")
        self.title('welcome page')
        self.label =CTkLabel(self , text="Login operation was successful. \nThis is the home page after login." , font=CTkFont(size=30))
        self.label.pack(pady =15 )



window =Main()
window.mainloop()

