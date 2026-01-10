import tkinter as tk

f_num=0
math_type=""

root=tk.Tk()
root.configure(bg="#121212")
root.geometry("380x520")

display = tk.Entry(root, width=18, borderwidth=0, justify="right", bg="#121212", fg="white", insertbackground="white", font=("Segoe UI",24))
display.grid(row=0,column=0,columnspan=4,padx=16,pady=(16,8),ipady=12,sticky="nsew")

def button_add():
    content = display.get()
    if content == "": return  
    global f_num
    global math_type
    f_num=float(display.get())
    math_type="addition"
    display.delete(0, tk.END)

def button_sub():
    content = display.get()
    if content == "": return  
    global f_num
    global math_type
    f_num=float(display.get())
    math_type="subtraction"
    display.delete(0,tk.END)

def button_multiply():
    content = display.get()
    if content == "": return  
    global f_num
    global math_type
    f_num=float(display.get())
    math_type="multiply"
    display.delete(0,tk.END)

def button_divide():
    content = display.get()
    if content == "": return  
    global f_num
    global math_type
    f_num=float(display.get())
    math_type="divide"
    display.delete(0,tk.END)

def button_equal():
    s_num=float(display.get())
    display.delete(0, tk.END)

    if math_type == "addition":
        display.insert(0,f_num+s_num)
    if math_type == "subtraction":
        display.insert(0,f_num-s_num)
    if math_type == "multiply":
        display.insert(0,f_num*s_num)
    if math_type == "divide":
        display.insert(0,f_num/s_num)

def button_click (number):
    current= display.get()
    display.delete(0,tk.END)
    display.insert(0, str(current)+str(number))

def button_clear():
    display.delete(0,tk.END)



number_bg = "#2d2d2d"
op_bg = "#ff9500"
equal_bg = "#34c759"
clear_bg = "#ff3b30"

def create_button(text, row, column, command, bg, fg="white", columnspan=1):
    button = tk.Button(
        root,
        text=text,
        bg=bg,
        fg=fg,
        activebackground="#555555",
        activeforeground=fg,
        font=("Segoe UI",16),
        bd=0,
        relief="flat",
        highlightthickness=0,
        command=command,
    )
    button.grid(row=row, column=column, columnspan=columnspan, sticky="nsew", padx=4, pady=4)
    return button

button_7 = create_button("7", 1, 0, lambda: button_click(7), number_bg)
button_8 = create_button("8", 1, 1, lambda: button_click(8), number_bg)
button_9 = create_button("9", 1, 2, lambda: button_click(9), number_bg)
btn_divide = create_button("/", 1, 3, lambda: button_divide(), op_bg)
button_4 = create_button("4", 2, 0, lambda: button_click(4), number_bg)
button_5 = create_button("5", 2, 1, lambda: button_click(5), number_bg)
button_6 = create_button("6", 2, 2, lambda: button_click(6), number_bg)
btn_multiply = create_button("x", 2, 3, lambda: button_multiply(), op_bg)
button_1 = create_button("1", 3, 0, lambda: button_click(1), number_bg)
button_2 = create_button("2", 3, 1, lambda: button_click(2), number_bg)
button_3 = create_button("3", 3, 2, lambda: button_click(3), number_bg)
btn_minus = create_button("-", 3, 3, lambda: button_sub(), op_bg)
button_clr = create_button("C", 4, 0, lambda: button_clear(), clear_bg)
button_0 = create_button("0", 4, 1, lambda: button_click(0), number_bg)
btn_equal = create_button("=", 4, 2, lambda: button_equal(), equal_bg)
btn_add = create_button("+", 4, 3, lambda: button_add(), op_bg)


root.title("Simple Calculator")

# Configure all 4 columns to expand equally
for i in range(4):
    root.grid_columnconfigure(i, weight=1)

# Configure all 4 button rows to expand equally 
for i in range(5):
    root.grid_rowconfigure(i, weight=1)

root.mainloop()