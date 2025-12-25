import tkinter as tk

f_num=0
math_type=""

root=tk.Tk()
root.configure(bg="#1c1c1c")
root.geometry("400x500")

display = tk.Entry(root, width=35, borderwidth=0, justify="right", bg="#1c1c1c", fg="white", insertbackground="white", font=("Arial",24))
display.grid(row=0,column=0,columnspan=4,padx=10,pady=10)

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



button_7 = tk.Button(root, text="7",  bg="#333333", fg="white", activebackground="#444444", font=("Arial",14), command=lambda: button_click(7))
button_7.grid(row=1,column=0, sticky="nsew",padx=2, pady=2)
button_8 = tk.Button(root, text="8",  bg="#333333", fg="white", activebackground="#444444", font=("Arial",14), command=lambda: button_click(8))
button_8.grid(row=1,column=1, sticky="nsew",padx=2, pady=2)
button_9 = tk.Button(root, text="9",  bg="#333333", fg="white", activebackground="#444444", font=("Arial",14), command=lambda: button_click(9))
button_9.grid(row=1,column=2, sticky="nsew",padx=2, pady=2)
btn_divide = tk.Button(root, text="/", bg="#333333", fg="white", activebackground="#444444", font=("Arial",14), command=lambda: button_divide())
btn_divide.grid(row=1,column=3, sticky="nsew",padx=2, pady=2)
button_4 = tk.Button(root, text="4",  bg="#333333", fg="white", activebackground="#444444", font=("Arial",14), command=lambda: button_click(4))
button_4.grid(row=2,column=0, sticky="nsew",padx=2, pady=2)
button_5 = tk.Button(root, text="5",  bg="#333333", fg="white", activebackground="#444444", font=("Arial",14), command=lambda: button_click(5))
button_5.grid(row=2,column=1, sticky="nsew",padx=2, pady=2)
button_6 = tk.Button(root, text="6",  bg="#333333", fg="white", activebackground="#444444", font=("Arial",14), command=lambda: button_click(6))
button_6.grid(row=2,column=2, sticky="nsew",padx=2, pady=2)
btn_multiply = tk.Button(root, text="x", bg="#333333", fg="white", activebackground="#444444", font=("Arial",14), command=lambda: button_multiply())
btn_multiply.grid(row=2,column=3, sticky="nsew",padx=2, pady=2)
button_1 = tk.Button(root, text="1",  bg="#333333", fg="white", activebackground="#444444", font=("Arial",14), command=lambda: button_click(1))
button_1.grid(row=3,column=0, sticky="nsew",padx=2, pady=2)
button_2 = tk.Button(root, text="2",  bg="#333333", fg="white", activebackground="#444444", font=("Arial",14), command=lambda: button_click(2))
button_2.grid(row=3,column=1, sticky="nsew",padx=2, pady=2)
button_3 = tk.Button(root, text="3",  bg="#333333", fg="white", activebackground="#444444", font=("Arial",14), command=lambda: button_click(3))
button_3.grid(row=3,column=2, sticky="nsew",padx=2, pady=2)
btn_minus = tk.Button(root, text="-", bg="#333333", fg="white", activebackground="#444444", font=("Arial",14), command=lambda: button_sub())
btn_minus.grid(row=3,column=3, sticky="nsew",padx=2, pady=2)
button_clr = tk.Button(root, text="CLEAR",  bg="#333333", fg="white", activebackground="#444444", font=("Arial",14), command=lambda: button_clear())
button_clr.grid(row=4,column=0, sticky="nsew",padx=2, pady=2)
button_0 = tk.Button(root, text="0",  bg="#333333", fg="white", activebackground="#444444", font=("Arial",14), command=lambda: button_click(0))
button_0.grid(row=4,column=1, sticky="nsew",padx=2, pady=2)
btn_equal = tk.Button(root, text="=", bg="#333333", fg="white", activebackground="#444444", font=("Arial",14), command=lambda: button_equal())
btn_equal.grid(row=4,column=2, sticky="nsew",padx=2, pady=2)
btn_add = tk.Button(root, text="+",  bg="#333333", fg="white", activebackground="#444444", font=("Arial",14), command=lambda: button_add())
btn_add.grid(row=4,column=3, sticky="nsew",padx=2, pady=2)




root.title("Simple Calculator")

# Configure all 4 columns to expand equally
for i in range(4):
    root.grid_columnconfigure(i, weight=1)

# Configure all 4 button rows to expand equally 
for i in range(1, 5):
    root.grid_rowconfigure(i, weight=1)

root.mainloop()