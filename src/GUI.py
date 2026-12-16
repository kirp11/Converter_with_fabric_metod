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

        btn_tojpg = Button(text="Конвертация в JPG \n (принимаемые форматы png, heic, webp, pdf)", width = 50, height=5, command=self.create_window_tojpg)
        btn_tojpg.place(x=180, y=80)
        btn_topdf = Button(text="Конвертация в PDF \n (принимаемые форматы png, heic, webp, jpg)", width = 50, height=5, command=self.create_window_topdf)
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

        label = tk.Label(self.root, text="Перетащите файлы в окно:")
        label.pack(pady=5)

        # 1. Сначала закрепляем нижнюю панель, чтобы canvas не залез на неё
        bottom_frame = tk.Frame(self.root, height=100)
        bottom_frame.pack(side="bottom", fill="x", padx=20, pady=15)

        checkbox = ttk.Checkbutton(bottom_frame, text="Объединить в один файл в формате PDF")
        checkbox.pack(side="left", padx=40)

        btn_topdf = tk.Button(bottom_frame, text="Перевести в PDF", width=30, height=3)
        btn_topdf.pack(side="right", padx=40)

        # 2. Средняя область для холста и скроллбара
        main_area = tk.Frame(self.root)
        main_area.pack(side="top", fill="both", expand=True, padx=10)

        canvas = tk.Canvas(main_area, bg="#f4f5f7", highlightthickness=0)
        # Скроллбар привязываем к main_area, а не к canvas!
        scrollbar = tk.Scrollbar(main_area, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        # 3. Контейнер внутри canvas (БЕЗ вызова container.pack()!)
        container = tk.Frame(canvas, bg="#f4f5f7")
        canvas.create_window((0, 0), window=container, anchor="nw")

        loaded_images = []
        cards_list = []
        COLUMNS = 9  # Подобрано под ширину 1100px с учётом отступов

        def update_scroll_region(event=None):
            canvas.configure(scrollregion=canvas.bbox("all"))

        container.bind("<Configure>", update_scroll_region)

        def on_mousewheel(event):
            if container.winfo_height() > canvas.winfo_height():
                canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

        canvas.bind_all("<MouseWheel>", on_mousewheel)

        def on_drop(event):
            for path in self.root.tk.splitlist(event.data):
                # 4. ВАЖНО: родителем карточки указываем container, а не canvas!
                card = tk.Frame(container, bd=2, relief="ridge", padx=5, pady=5, bg="white")
                index = len(cards_list)
                row = index // COLUMNS
                col = index % COLUMNS
                card.grid(row=row, column=col, padx=5, pady=5, sticky="nw")
                cards_list.append(card)

                try:
                    img = Image.open(path)
                    img.thumbnail((80, 80))
                    photo = ImageTk.PhotoImage(img, master=self.root)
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

        canvas.drop_target_register(DND_FILES)
        canvas.dnd_bind('<<Drop>>', on_drop)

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