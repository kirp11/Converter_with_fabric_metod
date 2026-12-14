import os
import tkinter
from tkinter import *
from tkinterdnd2 import DND_FILES, TkinterDnD

class Window:

    def create_main_menu(self):
        self.root = Tk()
        self.root.title("Конвертер для работы")
        base_dir = os.path.dirname(os.path.abspath(__file__))
        icon_path = os.path.join(base_dir, "11.ico")

        self.root.iconbitmap(default=icon_path)
        self.root.geometry("700x600")
        self.root.resizable(False, False)

        label = Label(text="Выберите действие:")
        label.pack()

        btn_tojpg = Button(text="Конвертация в JPG", width = 50, height=5)
        btn_tojpg.place(x=180, y=80)
        btn_topdf = Button(text="Конвертация в PDF", width = 50, height=5, command=self.create_window_topdf)
        btn_topdf.place(x=180, y=200)
        btn_insert_page = Button(text="Вставить лист(ы) в PDF", width = 40, height=5)
        btn_insert_page.place(x=20, y=450)
        btn_delete_page = Button(text="Удалить лист(ы) из PDF", width = 40, height=5)
        btn_delete_page.place(x=400, y=450)

        self.root.mainloop()

    def create_window_topdf(self):
        self.root = TkinterDnD.Tk()
        self.root.title("Конвертация в ПДФ")
        self.root.geometry("1000x800")
        self.root.resizable(False, False)

        label = Label(self.root, text="Перетащите файлы в окно:")
        label.pack()
        lb = tkinter.Listbox(self.root, height=40, borderwidth=5, width=150)
        lb.insert(1, " перетащите файлы сюда ")

        def on_drop(event):
            for path in self.root.tk.splitlist(event.data):
                lb.insert(tkinter.END, path)

        lb.drop_target_register(DND_FILES)
        lb.dnd_bind('<<Drop>>', on_drop)

        lb.pack()


        btn_topdf = Button(self.root, text="Перевести в PDF", width=50, height=5)
        btn_topdf.place(x=600, y=700)

        self.root.mainloop()
