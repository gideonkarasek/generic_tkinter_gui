# ------------------------------------------
# TKInter GUI
# Author: Gideon Karasek
# Created: ‎Wednesday, ‎August ‎17, ‎2022, ‏‎4:06:54 PM
# Description: Creates a GUI using TKInter python library
# ------------------------------------------

import tkinter as tk
import time


def get_serial_input():
    serial_num = name_var.get()

    if serial_num.isdigit():
        lbl_status['text'] = f'''
            Serial Number: {serial_num} 
            Configuring... 
            To close this window, click done
            '''
        lbl_status.config(bg='green')
        window.update()

        time.sleep(5)  # config function called here with config.init(serial_num)

        lbl_status['text'] = 'Done'

    else:
        lbl_status['text'] = '''
            Invalid Serial Number 
            Enter a serial number, then click enter. 
            To close this window, click done
            '''
        lbl_status.config(bg='red')


def run_test():
    lbl_status['text'] = '''
    ************
    Running Test
    ************
    '''

    window.update()

    time.sleep(10)  # Test function from pkgs>test>exec.py copy/pasted here

    lbl_status['text'] = 'Test Finished'


def force_quit():
    window.destroy()


window = tk.Tk()

name_var = tk.StringVar()

window.columnconfigure(0, minsize=235, weight=1)
window.columnconfigure(1, minsize=50, weight=0)
window.rowconfigure(0, minsize=20, weight=0)
window.rowconfigure(1, minsize=60, weight=1)

frm_textbox = tk.Frame(master=window, width=75, borderwidth=5)
frm_textbox.grid(row=0, column=0, sticky='ew')

frm_enter_button = tk.Frame(master=window, relief=tk.RAISED)
frm_enter_button.grid(row=0, column=1)

frm_status_message = tk.Frame(master=window, height=7, borderwidth=5)
frm_status_message.grid(row=1, column=0, sticky='nsew')

frm_exit_button = tk.Frame(master=window, relief=tk.RAISED)
frm_exit_button.grid(row=1, column=1, sticky='se')

ent_textbox = tk.Entry(master=frm_textbox, textvariable=name_var)
ent_textbox.pack(fill=tk.X, pady=15)

btn_enter_button = tk.Button(master=frm_enter_button, text="Enter", command=get_serial_input)
btn_enter_button.pack(padx=5, pady=15)

lbl_status = tk.Label(
    text='''Status Message Here 
    Enter a serial number, then click enter. 
    To close this window, click done''',
    master=frm_status_message,
    justify='center')
lbl_status.pack(fill=tk.BOTH)

btn_start = tk.Button(master=frm_exit_button, text='Start', command=run_test)
btn_start.pack(padx=15, anchor='n')

btn_exit = tk.Button(master=frm_exit_button, text='Done', command=force_quit)
btn_exit.pack(padx=15, pady=5, anchor='s')

window.mainloop()

