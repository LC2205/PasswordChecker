from tkinter import *
import math
import random

cpu_spd = 3.6e9 * 4

ui = Tk()
password_input = StringVar(master=ui)
strength_txt = StringVar()
entropy_txt = StringVar()
quality_txt = StringVar()
time_txt = StringVar()
gen_pass_txt = StringVar()

def calculate_password(inp):
    password_strength = 95**len(inp)
    password_entropy = math.log2(password_strength)
    if password_strength > 100000:
        strength_txt.set(f"Iterations required to guarantee breach: {password_strength:.2e}")
    else:
        strength_txt.set(f"Iterations required to guarantee breach: {password_strength}")
    time_taken = password_strength / cpu_spd
    years = time_taken // (60 * 60 * 24 * 365)
    days = time_taken % (60 * 60 * 24 * 365) // ( 60 * 60 * 24) % 365
    hours = time_taken % (60 * 60 * 24 * 365) // ( 60 * 60) %  24 
    minutes = time_taken % (60 * 60 * 24 * 365) // 60 % 60
    seconds = time_taken % (60 * 60 * 24 * 365) % 60
    time_txt.set(f"Time taken to crack password: {int(years)} Years, {int(days)} Days, {int(hours)} Hours, {int(minutes)} Minutes, {int(seconds)} Seconds")
    
    entropy_txt.set(f"Maximum entropy for this random password is: {password_entropy:.0f}")
    if password_entropy < 60:
        quality_txt.set(f"Password quality: Very weak")
    elif password_entropy < 70:
        quality_txt.set(f"Password quality: Weak")
    elif password_entropy < 95:
        quality_txt.set(f"Password quality: Moderate")
    elif password_entropy < 120:
        quality_txt.set(f"Password quality: Strong")
    elif password_entropy >= 120:
        quality_txt.set(f"Password quality: Very strong") 
        

def key_press(event):
    calculate_password(password_input.get())


def gen_pass():
    pass_len = random.randint(10, 20)
    pswd = ""
    for i in range(pass_len):
        pswd += chr(random.randint(32, 126))
    gen_pass_txt.set(f"Generated password: {pswd}")
    calculate_password(pswd)
    
ui.title("PasswordChecker")
Label(ui, text="Password:").grid(row=0)
e = Entry(ui, textvariable=password_input)
e.grid(row=0, column=1)
strength = Label(ui, textvariable=strength_txt).grid(row=1)
time = Label(ui, textvariable=time_txt).grid(row=2)
entropy = Label(ui, textvariable=entropy_txt).grid(row=3)
quality = Label(ui, textvariable=quality_txt).grid(row=4)
generate_password = Button(ui, text="Generate password", command=gen_pass).grid(row=5)
genned_password = Label(ui, textvariable=gen_pass_txt).grid(row=5, column=1)

ui.bind("<KeyPress>", key_press)

mainloop()