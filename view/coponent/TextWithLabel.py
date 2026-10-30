from tkinter import StringVar , Label , Entry

class TextWithLabel():
    def __init__(self , master , text , x , y , distance = 60 , disabled = False , data_type = StringVar ):
        self.master = master
        self.text = text
        self.x = x
        self.y = y
        self.distance = distance
        self.__variable = data_type()

        Label(self.master , text =self.text).place(x=x , y=y)

        if disabled:
            self.text_box = Entry(master , textvariable=self.__variable , state= "readonly")
            self.text_box.place(x=x + distance , y=y)
        else:
            self.text_box = Entry(master , textvariable= self.__variable)
            self.text_box.place(x=x + distance , y=y)

        def get(self):
            return self.__variable.get()

        def set(self , value):
            self.__variable.set(value)





