from tkinter import *
from tkinter import ttk, messagebox
import os


def function():
    name_client_t1 = name_client.get()
    phone_client_t1 = phone_client.get()
    cargo_t1 = cargo.get()
    destination_t1 = destination.get()
    weight_t1 = weight.get()
    status_t1 = status.get()

    if not all([name_client_t1, phone_client_t1, cargo_t1, destination_t1, weight_t1, status_t1]):
        messagebox.showerror("ошибка", f'заполните поля')
        return

    try:
        with open("bd.txt", "w", encoding="utf-8") as text_file:
            text_file.write(f"Клиент: {name_client_t1}\n")
            text_file.write(f"Телефон клиента: {phone_client_t1}\n")
            text_file.write(f"Груз: {cargo_t1}\n")
            text_file.write(f"Направление груза: {destination_t1}\n")
            text_file.write(f"Вес груза: {weight_t1}\n")
            text_file.write(f"Статус: {status_t1}\n")
        messagebox.showinfo("данные", f'данные созданы')
    except Exception as e:
        messagebox.showerror("Ошибка", f"ошибка создания файла {e}")

root = Tk()
root.title("Тестовый вариант")
root.geometry("300x400")

name_client = StringVar()
phone_client = StringVar()
cargo = StringVar()
destination = StringVar()
weight = StringVar()
status = StringVar()

ttk.Label(root, text="Имя клиента:").pack(pady=2)
ttk.Entry(root, textvariable=name_client).pack(pady=2)

ttk.Label(root, text="Телефон клиента:").pack(pady=2)
ttk.Entry(root, textvariable=phone_client).pack(pady=2)

ttk.Label(root, text="Груз:").pack(pady=2)
ttk.Entry(root, textvariable=cargo).pack(pady=2)

ttk.Label(root, text="Направление груза:").pack(pady=2)
ttk.Entry(root, textvariable=destination).pack(pady=2)

ttk.Label(root, text="Вес груза:").pack(pady=2)
ttk.Entry(root, textvariable=weight).pack(pady=2)

ttk.Label(root, text="Статус:").pack(pady=2)
ttk.Entry(root, textvariable=status).pack(pady=2)

btn = ttk.Button(root, text="Создать", command=function)
btn.pack(pady=10)

root.mainloop()
