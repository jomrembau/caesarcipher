import string
import tkinter as tk
from tkinter import *

letters = list(string.ascii_lowercase)
shifts = 0
shifted_letters = []
user_input_list = []

def encode_letters():
    global shifted_letters
    shifted_letters.clear()
    for i in user_input_list:
        shifted_letters.append(letters[(letters.index(i) + shifts) % 26])
        x = "".join(shifted_letters)
        final_label.config(text=x)

def decode_letters():
    global shifted_letters
    shifted_letters.clear()
    for i in user_input_list:
        shifted_letters.append(letters[(letters.index(i) - shifts) % 26])
        x = "".join(shifted_letters)
        final_label.config(text=x)

def encode_clicked():
    global shifts, user_input_list
    user_input_list.clear()
    input_message = user_entry_space.get().lower()
    input_number = shift_entry_space.get()

    if not input_message.isalpha():
        warning_label1.config(text="Word cannot contain numbers or symbols.")
    else:
        warning_label1.config(text="")

    if not input_number.isnumeric():
        warning_label2.config(text="Please enter numbers in the shift field.")
    else:
        warning_label2.config(text="")
        shifts = int(input_number)

    for i in input_message:
        user_input_list.append(i)
    encode_letters()


def decode_clicked():
    global shifts, user_input_list
    user_input_list.clear()
    input_message = user_entry_space.get().lower()
    input_number = shift_entry_space.get()

    if not input_message.isalpha():
        warning_label1.config(text="Word cannot contain numbers or symbols.")
    else:
        warning_label1.config(text="")

    if not input_number.isnumeric():
        warning_label2.config(text="Please enter numbers in the shift field.")
    else:
        warning_label2.config(text="")
        shifts = int(input_number)

    for i in input_message:
        user_input_list.append(i)
    decode_letters()


win = tk.Tk()

win.title("Caesar Cipher")
win.geometry("1000x800")
win.config(bg="black")

win.grid_columnconfigure(0, weight=1)
win.grid_columnconfigure(1, weight=1)

main_text = Label(text="Input a word:", font=("Lucida Console", 24), fg="white", bg="black", pady=20)
main_text.grid(row=0, column=0, columnspan=2)

user_entry_space = Entry(justify="center", font=("Lucida Console", 24), fg="black", bg="silver")
user_entry_space.grid(row=1, column=0, columnspan=2, pady=(0, 20))

shift_text = Label(text="Choose the number of shifts:", font=("Lucida Console", 24), fg="white", bg="black", pady=20)
shift_text.grid(row=2, column=0, columnspan=2)

shift_entry_space = Entry(justify="center", font=("Lucida Console", 24), fg="black", bg="silver")
shift_entry_space.grid(row=3, column=0, columnspan=2, pady=(20, 20))

encode_button = Button(text= "Encode", font=("Lucida Console", 24), fg="black", bg="silver", command=encode_clicked)
encode_button.grid(row=4, column=0, pady=20)

decode_button = Button(text= "Decode", font=("Lucida Console", 24), fg="black", bg="silver", command=decode_clicked)
decode_button.grid(row=4, column=1, pady=20)

warning_label1 = Label(font=("Lucida Console", 18), fg="white", bg="black", pady=20)
warning_label1.grid(row=5, column=0, columnspan=2, pady=(15,0))

warning_label2 = Label(font=("Lucida Console", 18), fg="white", bg="black", pady=20)
warning_label2.grid(row=6, column=0, columnspan=2, pady=(15,0))

final_label = Label(font=("Lucida Console", 24), fg="white", bg="black", pady=20)
final_label.grid(row=7, column=0, columnspan=2, pady=(15,0))

win.mainloop()