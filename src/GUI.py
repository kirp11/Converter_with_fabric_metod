import os
from tkinter import *

root = Tk()
root.title("Конвертер для работы")
base_dir = os.path.dirname(os.path.abspath(__file__))
icon_path = os.path.join(base_dir, "11.ico")

root.iconbitmap(default=icon_path)
root.geometry("700x600")
root.resizable(False, False)

label = Label(text="Выберите действие:")
label.pack()

btn_tojpg = Button(text="Конвертация в JPG", width = 50, height=5)
btn_tojpg.place(x=180, y=80)
btn_topdf = Button(text="Конвертация в PDF", width = 50, height=5)
btn_topdf.place(x=180, y=200)
btn_insert_page = Button(text="Вставить лист(ы) в PDF", width = 40, height=5)
btn_insert_page.place(x=20, y=450)
btn_delete_page = Button(text="Удалить лист(ы) из PDF", width = 40, height=5)
btn_delete_page.place(x=400, y=450)


root.mainloop()
