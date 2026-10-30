from ctypes import c_byte
from tkinter import *
from tkinter import ttk

person_list = [("1","Hooman" , "Marandi") , ("2","Ali" , "Alipor") , ("3","Bardiya" , "Naderi")]

class PersonView:

    def select_row(self , event_info):
        selected_row = self.table.focus()
        person = self.table.item(selected_row)["values"]
        print(person)

    def show_data_on_table(self):
        for item in self.table.get_children():
            self.table.delete(item)

        if person_list:
            for person in person_list:
                self.table.insert("",'end' , values=person)


    def __init__(self):


        self.win = Tk()
        self.win.geometry("500x500")
        self.win.title("Person View")

        self.table = ttk.Treeview(
            self.win ,
            columns = [1,2,3],
            show = "headings"
        )

        self.table.column(1 , width = 25)
        self.table.column(2 , width = 100)
        self.table.column(3 , width = 100)

        self.table.heading(1 , text = "ID")
        self.table.heading(2 , text = "Name")
        self.table.heading(3 , text = "Family")

        self.table.bind("<<TreeviewSelect>>", self.select_row)

        self.table.place(x=20 , y=20)

        self.show_data_on_table()


        self.win.mainloop()

ui = PersonView()

