import os
import tkinter as tk
from tkinter import *
from tkinter import ttk

from tkinterdnd2 import DND_FILES, TkinterDnD
from PIL import Image, ImageTk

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

        btn_tojpg = Button(text="Конвертация в JPG", width = 50, height=5, command=self.create_window_tojpg)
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
        self.root.geometry("1100x800")
        self.root.resizable(False, False)

        label = Label(self.root, text="Перетащите файлы в окно:")
        label.pack()
        container = tk.Frame(self.root, bd=1)
        container.pack(fill="both", expand=True)
        loaded_images = []
        cards_list = []
        COLUMNS = 10

        def on_drop(event):

            for path in self.root.tk.splitlist(event.data):
                card = tk.Frame(container, bd=2, relief="ridge", padx=5, pady=5, bg="white")
                index = len(cards_list)
                row = index // COLUMNS
                col = index % COLUMNS
                card.grid(row=row, column=col, padx=5, pady=5, sticky="nw")
                cards_list.append(card)

                try:
                    img = Image.open(path)
                    img.thumbnail((80, 80))
                    photo = ImageTk.PhotoImage(img)
                    loaded_images.append(photo)
                    img_label = tk.Label(card, image=photo, bg="white")
                    img_label.pack()

                except Exception:

                    ext = os.path.splitext(path)[1].upper()
                    text_label = tk.Label(card, text=ext, width=10, height=4, bg="#eeeeee")
                    text_label.pack()
                file_name = os.path.basename(path)
                name_label = tk.Label(card, text=file_name[:12], bg="white")
                name_label.pack()

        container.drop_target_register(DND_FILES)
        container.dnd_bind('<<Drop>>', on_drop)

        checkbox = ttk.Checkbutton(self.root, text="Объединить в один файл в формате PDF")
        checkbox.place(x=100, y=700)
        btn_topdf = Button(self.root, text="Перевести в PDF", width=50, height=5)
        btn_topdf.place(x=600, y=700)

        self.root.mainloop()


    def create_window_tojpg(self):
        self.root = TkinterDnD.Tk()
        self.root.title("Конвертация в JPG")
        self.root.geometry("1100x800")
        self.root.resizable(False, False)

        label = Label(self.root, text="Перетащите файлы в окно:")
        label.pack()
        container = tk.Frame(self.root, bd=1)
        container.pack(fill="both", expand=True)
        loaded_images = []
        cards_list = []
        COLUMNS = 10

        def on_drop(event):

            for path in self.root.tk.splitlist(event.data):
                card = tk.Frame(container, bd=2, relief="ridge", padx=5, pady=5, bg="white")
                index = len(cards_list)
                row = index // COLUMNS
                col = index % COLUMNS
                card.grid(row=row, column=col, padx=5, pady=5, sticky="nw")
                cards_list.append(card)

                try:
                    img = Image.open(path)
                    img.thumbnail((80, 80))
                    photo = ImageTk.PhotoImage(img)
                    loaded_images.append(photo)
                    img_label = tk.Label(card, image=photo, bg="white")
                    img_label.pack()

                except Exception:

                    ext = os.path.splitext(path)[1].upper()
                    text_label = tk.Label(card, text=ext, width=10, height=4, bg="#eeeeee")
                    text_label.pack()
                file_name = os.path.basename(path)
                name_label = tk.Label(card, text=file_name[:12], bg="white")
                name_label.pack()

        container.drop_target_register(DND_FILES)
        container.dnd_bind('<<Drop>>', on_drop)

        btn_topdf = Button(self.root, text="Перевести в JPG", width=50, height=5)
        btn_topdf.place(x=600, y=700)

        self.root.mainloop()