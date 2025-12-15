from tkinter import *
import math

cpu_spd = 3600000000

ui = Tk()
password_input = StringVar(master=ui)
strength_txt = StringVar()
entropy_txt = StringVar()
quality_txt = StringVar()
time_txt = StringVar()


def key_press(event):
    password = password_input.get()
    password_strength = 95**len(password)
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
    time_txt.set(f"Time taken to crack password: {years} Years, {days} Days, {hours} Hours, {minutes} Minutes, {seconds} Seconds")
    
    entropy_txt.set(f"Maximum entropy for this random password is: {password_entropy:.0f}")
    if password_entropy < 64:
        quality_txt.set(f"Password quality: Very weak")
    elif password_entropy < 80:
        quality_txt.set(f"Password quality: Weak")
    elif password_entropy < 112:
        quality_txt.set(f"Password quality: Moderate")
    elif password_entropy < 128:
        quality_txt.set(f"Password quality: Strong")
    elif password_entropy >= 128:
        quality_txt.set(f"Password quality: Very strong") 
    
ui.title("PasswordChecker")
Label(ui, text="Password:").grid(row=0)
e = Entry(ui, textvariable=password_input)
e.grid(row=0, column=1)
strength = Label(ui, textvariable=strength_txt).grid(row=1)
time = Label(ui, textvariable=time_txt).grid(row=2)
entropy = Label(ui, textvariable=entropy_txt).grid(row=3)
quality = Label(ui, textvariable=quality_txt).grid(row=4)


ui.bind("<KeyPress>", key_press)

mainloop()