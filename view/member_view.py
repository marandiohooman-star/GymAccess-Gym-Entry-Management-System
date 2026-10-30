from tkinter import messagebox
from tkinter import ttk
from controller.member_controller import Member_Controller
from tkinter import *

from test.member_test import controller
from view import *


class Member_View:

    def save(self):
        success, massage = controller.save(
            self.controller.save(self.name.set(), self.family.set(), self.registration_data.set(), self.phone.set(),
                                 self.age.set(), self.gender.set(), self.status.set()))
        if success:
            messagebox.showinfo("Member saved", massage)
            self.reset_form()
        else:
            messagebox.showerror("Member save Error", massage)

    def update(self):
        success, massage = controller.save(
            self.controller.update(self.id.set(), self.name.set(), self.family.set(), self.registration_data.set(),
                                   self.phone.set(),
                                   self.age.set(), self.gender.set(), self.status.set()))
        if success:
            messagebox.showinfo("Member update", massage)
            self.reset_form()
        else:
            messagebox.showerror("Member update Error", massage)

    def delete(self):
        success, massage = controller.save(
            self.controller.delete_by_id(self.id.set(), self.name.set(), self.family.set(),
                                         self.registration_data.set(),
                                         self.phone.set(),
                                         self.age.set(), self.gender.set(), self.status.set()))
        if success:
            messagebox.showinfo("Member delete", massage)
            self.reset_form()
        else:
            messagebox.showerror("Member delete Error", massage)

    def set_by_id(self):
        pass

    def set_by_name_and_family(self):
        pass

    def find_all(self):
        pass

    def lock_member(self):
        pass

    def selected_row(self, selected_row):
        Table.id.set(selected_row[0])
        Table.name.set(selected_row[1])
        Table.family.set(selected_row[2])
        Table.RE_date.set(selected_row[3])
        Table.phone.set(selected_row[4])
        Table.age.set(selected_row[5])
        Table.gender.set(selected_row[6])
        self.status = selected_row[7]

    def reset_form(self):
        self.id = TextWithLabel(0)
        self.name.set("")
        self.family.set("")
        self.RE_Date.set("")
        self.phone.set("")
        self.age.set("")
        self.gender.set("")
        self.status.set("DISABLEDq")

        success, member_list = self.controller.find_all()
        if success:
            self.table.refresh_table(member_list)

    def __init__(self):

        self.controller = Member_Controller()

        self.win = Tk()
        self.win.title("member view")
        self.win.geometry("1100x400")
        self.id = TextWithLabel(self.win, "Id", 5, 20)
        self.name = TextWithLabel(self.win, "Name", 5, 60)
        self.family = TextWithLabel(self.win, "Family", 5, 100)
        self.registration_data = TextWithLabel(self.win, "RE datewidth= 8 ,", 5, 140)
        self.phone = TextWithLabel(self.win, "Phone", 5, 180)
        self.age = TextWithLabel(self.win, "Age", 5, 220)
        self.gender = StringVar(value="OTHER")
        Label(self.win, text="Status").place(x=5, y=300)
        ttk.Combobox(self.win, textvariable=self.gender, values=("MALE", "FAMALE", "OTHER"), state="readonly").place(
            x=60, y=260)
        self.status = StringVar(value="DISABLED")
        Label(self.win, text="Gender").place(x=5, y=260)
        ttk.Combobox(self.win, textvariable=self.status, values=("DISABLED", "ENABLED", "VIP"), state="readonly").place(
            x=60, y=300)

        self.table = Table(self.win, ["Id", "Name", "Family", "RE date", "Phone", "Age", "Gender", "Status"],
                           [60, 100, 100, 150, 100, 100, 100, 100],
                           250, 20,
                           self.selected_row, 17
                           )
        self.reset_form
        Button(self.win, text="Save", width=7, command=self.save).place(x=10, y=350)
        Button(self.win, text="Update", width=7, command=self.update).place(x=90, y=350)
        Button(self.win, text="Delete", width=7, command=self.delete).place(x=170, y=350)

        self.win.mainloop()


Member_View()
