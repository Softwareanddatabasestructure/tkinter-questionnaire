import tkinter as tk
from tkinter import ttk, messagebox

class QuestionnaireApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Анкета - Tkinter")
        self.root.geometry("400x500")
        
        # Создаем и размещаем элементы
        self.create_widgets()
    
    def create_widgets(self):
        # 1. Заголовок
        title_label = ttk.Label(self.root, text="Заполните анкету", font=("Arial", 16, "bold"))
        title_label.pack(pady=10)
        
        # 2. Изображение (замените на свой путь к изображению)
        try:
            self.photo = tk.PhotoImage(file="python_logo.png")
            image_label = ttk.Label(self.root, image=self.photo)
            image_label.pack(pady=5)
        except:
            image_label = ttk.Label(self.root, text="[Здесь будет изображение]")
            image_label.pack(pady=5)
        
        # 3. Поле для имени
        name_frame = ttk.Frame(self.root)
        name_frame.pack(pady=10, fill="x", padx=20)
        
        ttk.Label(name_frame, text="Имя:").pack(side="left")
        self.name_entry = ttk.Entry(name_frame)
        self.name_entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        
        # 4. Переключатель пола
        gender_frame = ttk.LabelFrame(self.root, text="Пол")
        gender_frame.pack(pady=10, fill="x", padx=20)
        
        self.gender_var = tk.StringVar(value="Мужской")
        ttk.Radiobutton(gender_frame, text="Мужской", variable=self.gender_var, value="Мужской").pack(anchor="w")
        ttk.Radiobutton(gender_frame, text="Женский", variable=self.gender_var, value="Женский").pack(anchor="w")
        
        # 5. Выпадающий список возраста
        age_frame = ttk.Frame(self.root)
        age_frame.pack(pady=10, fill="x", padx=20)
        
        ttk.Label(age_frame, text="Возраст:").pack(side="left")
        self.age_combo = ttk.Combobox(age_frame, values=[str(i) for i in range(18, 101)])
        self.age_combo.pack(side="right", padx=(10, 0))
        self.age_combo.set("18")
        
        # 6. Чекбокс согласия
        self.agree_var = tk.BooleanVar()
        agree_check = ttk.Checkbutton(self.root, text="Согласен с условиями обработки данных", 
                                    variable=self.agree_var)
        agree_check.pack(pady=10)
        
        # 7. Кнопка отправки
        submit_btn = ttk.Button(self.root, text="Отправить", command=self.submit_form)
        submit_btn.pack(pady=10)
        
        # 8. Поле для вывода результата
        self.result_label = ttk.Label(self.root, text="", font=("Arial", 10), foreground="blue")
        self.result_label.pack(pady=10)
    
    def submit_form(self):
        # Проверяем заполнение полей
        name = self.name_entry.get().strip()
        age = self.age_combo.get()
        
        if not name:
            messagebox.showerror("Ошибка", "Пожалуйста, введите ваше имя")
            return
        
        if not self.agree_var.get():
            messagebox.showerror("Ошибка", "Необходимо согласие с условиями")
            return
        
        # Формируем результат
        result_text = f"Анкета заполнена!\nИмя: {name}\nПол: {self.gender_var.get()}\nВозраст: {age}"
        self.result_label.config(text=result_text)

if __name__ == "__main__":
    root = tk.Tk()
    app = QuestionnaireApp(root)
    root.mainloop()