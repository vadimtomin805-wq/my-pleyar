import tkinter as tk
from tkinter import ttk
root=tk.Tk()
root.title("MP3 Player")
root.geometry("650x400")
root.configure(bg="#161821")
tk.Label(root,text="MP3 Player",font=("Segoe UI",30,"bold"),fg="white",bg="#161821").pack(pady=55)
tk.Label(root,text="Всё хорошо работает!",font=("Segoe UI",18),fg="#72e3a5",bg="#161821").pack()
tk.Label(root,text="Установка завершена. Плеер появится в следующей версии.",fg="#b8bdcc",bg="#161821",font=("Segoe UI",11)).pack(pady=25)
root.mainloop()
