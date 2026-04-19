import tkinter as tk

a =0
b =0

root = tk.Tk()
root.title("Calculator")
root.geometry("400x400")


def try_get_value():

    try:
        entry_text = entry.get()
        a = int(entry_text)
    except ValueError:
        label_1.config(text="")
        label_error = tk.Label(root, text="Введите число!!!")
        label_error.place(relx=0.35, rely=0.35)


def button_1_click():
    label_1.config(text="")
    label_2 = tk.Label(root, text="Введите второе число: ").place(relx=0.35, rely=0.35)
    label_2.place(relx=0.35, rely=0.35)

def button_1():
    try_get_value()
    button_1_click()



label_1 = tk.Label(root, text="Введите первое число: ")
label_1.place(relx=0.35, rely=0.35)



entry = tk.Entry(root, width=40, bg="white", fg="black")
entry.place(relx = 0.5, rely = 0.5, anchor = "center")



button_1 = tk.Button(root, text="+", bg="white", fg="black", command = button_1)
button_1.place(relx = 0.3, rely = 0.6, anchor = "center")


root.mainloop()