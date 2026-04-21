import tkinter as tk

a=0
b=0
operation = ''


root = tk.Tk()
root.title("Calculator")
root.geometry("400x400")

#-----------------------------------------команда для -  --------------------------------------------------------
def button_minus_click():
    global a,operation
    try:
        a=(int(entry.get()))
        operation = '-'
        label_1.config(text="")
        label_2.place(relx=0.35, rely=0.35)
        entry.delete(0, tk.END)
    except ValueError:
        label_1.config(text="")
        label_error = tk.Label(root, text="Введите число!!! ").place(relx=0.35, rely=0.35)
        label_error.place(relx=0.35, rely=0.35)

#-----------------------команда для кнопки +  -------------------------
def button_plus_click():
    global a,operation
    try:
        a=(int(entry.get()))
        operation = '+'
        label_1.config(text="")
        label_2.place(relx=0.35, rely=0.35)
        entry.delete(0, tk.END)
    except ValueError:
        label_1.config(text="")
        label_error = tk.Label(root, text="Введите число!!! ")
        label_error.place(relx=0.35, rely=0.35)


#№----------------команда для кнопки =  -------------------------------------
def button_ravno_click():
    global b,operation
    try:
        b=(int(entry.get()))
        entry.delete(0, tk.END)
        label_2.config(text="")

        if(operation=='+'):
            label_result = tk.Label(root, text=f"результат: {a+b}")
            label_result.place(relx=0.35, rely=0.35)
        elif (operation == '-'):
            label_result = tk.Label(root, text=f"результат: {a - b}")
            label_result.place(relx=0.35, rely=0.35)
    except ValueError:
        label_1.config(text="")
        label_error = tk.Label(root, text="Введите число!!! ").place(relx=0.35, rely=0.35)
        label_error.place(relx=0.35, rely=0.35)

#----

#--------------------строка с просьбой ввести первое число-----------------------------------------
label_1 = tk.Label(root, text="Введите первое число: ")
label_1.place(relx=0.35, rely=0.35)
#--------------------строка с просьбой ввести второе число-----------------------------------------
label_2 = tk.Label(root, text='Введите второе число:')

#--------------------строка ввода-------------------------
entry = tk.Entry(root, width=40, bg="white", fg="black")
entry.place(relx = 0.5, rely = 0.5, anchor = "center")



button_plus = tk.Button(root, text="+", bg="white", fg="black", command=button_plus_click)
button_plus.place(relx = 0.3, rely = 0.6, anchor ="center")

button_minus = tk.Button(root, text="-", bg="white", fg="black", command= button_minus_click)
button_minus.place(relx = 0.4, rely = 0.6, anchor ="center")

button_ravno = tk.Button(root, text="=", bg="white", fg="black", command=button_ravno_click)
button_ravno.place(relx = 0.7, rely = 0.6, anchor ="center")



root.mainloop()