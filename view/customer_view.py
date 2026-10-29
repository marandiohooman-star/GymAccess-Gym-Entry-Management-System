from tkinter import *
from tkinter import messagebox
from tkinter import ttk
from view import *

from controller.customer_controller import CustomerController


class CustomerView:
    def save(self):
        success, message  = self.controller.save(self.name.get(), self.family.get(), self.birth_date.get(), self.status.get())

        if success:
            messagebox.showinfo("Customer saved", message)
            self.reset_form()
        else:
            messagebox.showerror("Customer save Error", message)

    def update(self):
        success, message = self.controller.update(self.id.get(), self.name.get(), self.family.get(), self.birth_date.get(),
                                                self.status.get())

        if success:
            messagebox.showinfo("Customer Edited", message)
            self.reset_form()
        else:
            messagebox.showerror("Customer edit Error", message)

    def delete(self):
        success, message = self.controller.delete_by_id(self.id.get())

        if success:
            messagebox.showinfo("Customer removed", message)
            self.reset_form()
        else:
            messagebox.showerror("Customer remove Error", message)

    def find_by_name_and_family(self):
        pass

    def select_row(self, selected_row):
        self.id.set(selected_row[0])
        self.name.set(selected_row[1])
        self.family.set(selected_row[2])
        self.birth_date.set(selected_row[3])
        self.status.set(selected_row[4])

    def reset_form(self):
        self.id.set(0)
        self.name.set("")
        self.family.set("")
        self.birth_date.set("")
        self.status.set("DISABLED")

        success, customer_list = self.controller.find_all()
        if success:
            self.table.refresh_table(customer_list)

    def __init__(self):
        self.controller = CustomerController()

        self.win = Tk()
        self.win.title("Customers")
        self.win.geometry("650x270")

        self.id = TextWithLabel(self.win, "Id", 20, 20,65, data_type=IntVar)
        self.name = TextWithLabel(self.win, "Name", 20, 60,65,)
        self.family = TextWithLabel(self.win, "Family", 20, 100,65,)
        self.birth_date = TextWithLabel(self.win, "BirthDate", 20, 140,65,)

        Label(self.win, text="Status").place(x=20, y=180)
        self.status = StringVar(value="DISABLED")
        ttk.Combobox(self.win, textvariable=self.status, values=("DISABLED", "ENABLED", "LOCKED"),
                     state="readonly").place(x=85, y=180)

        self.table = Table(
            self.win,
            ["Id", "Name", "Family", "BirthDate", "Status"],
            [60, 80, 80, 80, 80],
            250, 20,
            self.select_row
        )

        self.reset_form()

        Button(self.win, text="Save",width=7, command=self.save).place(x=20, y=220)
        Button(self.win, text="Edit",width=7, command=self.update).place(x=95, y=220)
        Button(self.win, text="Remove",width=7, command=self.delete).place(x=170, y=220)

        self.win.mainloop()

