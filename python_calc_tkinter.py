import tkinter as tk

a=0
b=0
operation = ''
is_entry_empty = True

root = tk.Tk()
root.title("Calculator")
root.geometry("400x400")

#-----------------------------------------команда для -  --------------------------------------------------------
def button_minus_click():
    global a,operation
    try:
        a=(int(entry.get()))
        operation = '-'

        label_1.place_forget()
        label_result.place_forget()
        label_error.place_forget()
        label_2.place_forget()
        label_zapret.place_forget()


        label_2.place(relx=0.35, rely=0.35)
        entry.delete(0, tk.END)
    except ValueError:
        label_1.place_forget()
        label_error.place(relx=0.35, rely=0.35)

#-----------------------команда для кнопки +  -------------------------
def button_plus_click():
    global a,operation
    try:
        a=(int(entry.get()))
        operation = '+'

        label_1.place_forget()
        label_result.place_forget()
        label_error.place_forget()
        label_2.place_forget()
        label_zapret.place_forget()


        label_2.place(relx=0.35, rely=0.35)
        entry.delete(0, tk.END)
    except ValueError:
        label_1.place_forget()
        label_error.place(relx=0.35, rely=0.35)


#команда для кнопки умножения
def button_umnozhenie_click():
    global a,operation
    try:
        a=(int(entry.get()))
        operation = '*'

        label_1.place_forget()
        label_result.place_forget()
        label_error.place_forget()
        label_2.place_forget()
        label_zapret.place_forget()


        label_2.place(relx=0.35, rely=0.35)
        entry.delete(0, tk.END)
    except ValueError:
        label_1.place_forget()
        label_error.place(relx=0.35, rely=0.35)


#команда для кнопки деление
def button_delenie_click():
    global a,operation
    try:
        a=(int(entry.get()))
        operation = '/'

        label_1.place_forget()
        label_result.place_forget()
        label_error.place_forget()
        label_2.place_forget()
        label_zapret.place_forget()


        label_2.place(relx=0.35, rely=0.35)
        entry.delete(0, tk.END)
    except ValueError:
        label_1.place_forget()
        label_error.place(relx=0.35, rely=0.35)

def button_C_click():
    global a,operation,b
    label_1.place_forget()
    label_result.place_forget()
    label_error.place_forget()
    label_2.place_forget()
    label_zapret.place_forget()

    label_1.place(relx=0.35, rely=0.35)

    a = 0
    b=0
    operation = ''


#№----------------команда для кнопки =  -------------------------------------
def button_ravno_click():
    global b,operation
    try:
        b=(int(entry.get()))
        entry.delete(0, tk.END)


        label_1.place_forget()
        label_result.place_forget()
        label_error.place_forget()
        label_2.place_forget()
        label_zapret.place_forget()

        if(operation=='+'):
            label_result.config(text=f"результат: {a+b}")
            label_result.place(relx=0.4, rely=0.8)
        elif (operation == '-'):
            label_result.config(text=f"результат: {a-b}")
            label_result.place(relx=0.4, rely=0.8)
        elif (operation == '*'):
            label_result.config(text=f"результат: {a * b}")
            label_result.place(relx=0.4, rely=0.8)
        elif (operation == '/'):

            try:
                c = a/b
                label_result.config(text=f"результат: {c}")
                label_result.place(relx=0.4, rely=0.8)
            except ZeroDivisionError:
                label_zapret.place(relx=0.35, rely=0.35)

        label_1.place(relx=0.35, rely=0.35)

    except ValueError:
        label_1.place_forget()
        label_result.place_forget()
        label_error.place_forget()
        label_2.place_forget()
        label_zapret.place_forget()


        label_error.place(relx=0.35, rely=0.35)




#--------------------строка с просьбой ввести первое число-----------------------------------------
label_1 = tk.Label(root, text="Введите первое число: ")
label_1.place(relx=0.35, rely=0.35)
#--------------------строка с просьбой ввести второе число-----------------------------------------
label_2 = tk.Label(root, text='Введите второе число:')
#строка с выводом на нол делить нельзя
label_zapret = tk.Label(root, text="На ноль делить нельзя!!!")
#--------------------строка ввода-------------------------
entry = tk.Entry(root, width=40, bg="white", fg="black")
entry.place(relx = 0.5, rely = 0.5, anchor = "center")
#строка с ошибкой
label_error = tk.Label(root, text="Введите число!!! ")
#кнопка плюс
button_plus = tk.Button(root, text="+", bg="white", fg="black", command=button_plus_click)
button_plus.place(relx = 0.3, rely = 0.6, anchor ="center")
#кнопка минус
button_minus = tk.Button(root, text="-", bg="white", fg="black", command= button_minus_click)
button_minus.place(relx = 0.4, rely = 0.6, anchor ="center")
#кнопка равно
button_ravno = tk.Button(root, text="=", bg="white", fg="black", command=button_ravno_click)
button_ravno.place(relx = 0.7, rely = 0.6, anchor ="center")
#кнопка умножение
button_umnozhenie = tk.Button(root, text='*', bg="white", fg="black", command=button_umnozhenie_click)
button_umnozhenie.place(relx = 0.5, rely = 0.6, anchor ="center")
#кнопка деление
button_delenie = tk.Button(root, text='/', bg="white", fg="black", command=button_delenie_click)
button_delenie.place(relx = 0.6, rely = 0.6, anchor ="center")
#кнопка С
button_C = tk.Button(root, text="C",  bg="white", fg="black", command=button_C_click)
button_C.place(relx = 0.5, rely = 0.7, anchor ="center")
#строка с результатом
label_result = tk.Label(root)

root.mainloop()