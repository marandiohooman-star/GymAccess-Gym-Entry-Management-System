from tkinter import ttk , END

class Table:
    def __init__(self, master,headers , widths , x , y , selection_function , height):
        self.columns = list(range(len(headers)))
        self.master = master
        self.x = x
        self.y = y
        self.headers = headers
        self.widths = widths
        self.selection_function = selection_function
        self.height = height

        self.table = ttk.Treeview(self.master , columns=self.columns, show = "headings" , height= self.height)

        for col in self.columns:
            self.table.column(col, width=self.widths[col])
            self.table.heading(col, text=self.headers[col])

        self.table.bind("<<TreeviewSelect>>", self.select_table)
        self.table.place(x = self.x , y = self.y)

    def refresh_table(self , data_list):
        for item in self.table.get_children():
            self.table.delete(item)

        if data_list:
            for data in data_list:
                self.table.insert('' , END , values = tuple(data))

    def select_table(self,event):
        data = self.table.item(self.table.focus())['values']
        self.selection_function(data)

        