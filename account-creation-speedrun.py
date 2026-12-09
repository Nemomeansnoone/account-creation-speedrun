import tkinter as tk
from tkinter import ttk
from PIL import Image
from PIL import ImageTk
import os
import time
import pygame

running = False
starttime = 0.0
elapsedtime = 0.0
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

THEME_FG = "#1a1a1a"
THEME_BG = "#ffffff"
THEME_FONT = ("Helvetica", 10)
THEME_FIELD_BG = "#f0f0f0"
THEME_ACCENT = "#8888cc"
THEME_ACCENT_FG = "#ffffff"

username = ""
password = ""

def account2():
    global accountframe
    accountframe.wrongtext.destroy()
    accountframe.wrongtext = tk.Label(accountframe, text="Passwords do not match!", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
    accountframe.wrongtext.place(x=220, y=261, width=91, height=16)

def account1():
    global accountframe
    accountframe.wrongtext.destroy()
    accountframe.wrongtext = tk.Label(accountframe, text="Please fill in all required fields!", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
    accountframe.wrongtext.place(x=220, y=261, width=150, height=16)

def checkpasswordstrength(password):
    global accountframe
    if len(password) < 8 or not any(char.isdigit() for char in password) or not any(char.isalpha() for char in password) or not any(char.isupper() for char in password) or not any(char.islower() for char in password) or not any(char in "!@#$%^&*()-_=+[{]}\|;:'\",<.>/?`~" for char in password):
        accountframe.wrongtext.destroy()
        accountframe.wrongtext = tk.Label(accountframe, text="Password needs to include the following:\n- At least 8 characters\n- At least 1 number\n- At least 1 uppercase letter\n- At least 1 lowercase letter\n- At least 1 special character", font=("Helvetica", 6, "italic"), fg="#bb3e3e", justify="left")
        accountframe.wrongtext.place(x=220, y=261, width=140, height=55)
    else:
        print(password)

def checkpassword():
    global accountframe
    global username
    global password
    username = accountframe.usernameentry.get()
    password = accountframe.passwordentry.get()
    cfmpassword = accountframe.cfmpasswordentry.get()
    if username == "" or password == "" or cfmpassword == "":
        account1()
    elif password != cfmpassword:
        account2()
    else:
        checkpasswordstrength(password)

def loadeverything():
    global tabswitcherac
    global tabswitcherem
    global tabswitcherau
    global accountframe
    global emailframe
    global authenticatorframe
    for widget in main_frame.winfo_children():
        widget.destroy()
    bgmpath = os.path.join(BASE_DIR, "assets", "sounds", "music.mp3")
    pygame.mixer.music.load(bgmpath)
    pygame.mixer.music.play(loops=-1)
    accountframe = tk.Frame(main_frame)
    accountframe.place(x=0, y=30, width=600, height=370)
    thlogopath = os.path.join(BASE_DIR, "assets", "images", "tankhublogo.png")
    accountframe.thlogo_img = ImageTk.PhotoImage(Image.open(thlogopath).resize((160, 60)))
    thlogo = tk.Label(accountframe, image=accountframe.thlogo_img)
    thlogo.place(x=220, y=30, width=160, height=60)
    sometext = tk.Label(accountframe, text="Create an account", font=("Helvetica", 14, "bold"))
    sometext.place(x=210, y=90, width=180, height=30)
    usernamelabel = tk.Label(accountframe, text="Username*", font=("Helvetica", 6))
    usernamelabel.place(x=220, y=124, width=45, height=16)
    passwordlabel = tk.Label(accountframe, text="Password*", font=("Helvetica", 6))
    passwordlabel.place(x=220, y=170, width=43, height=16)
    cfmpasswordlabel = tk.Label(accountframe, text="Confirm Password*", font=("Helvetica", 6))
    cfmpasswordlabel.place(x=220, y=216, width=70, height=16)
    accountframe.usernameentry = tk.Entry(accountframe)
    accountframe.usernameentry.place(x=220, y=140, width=160, height=30)
    accountframe.passwordentry = tk.Entry(accountframe, show="*")
    accountframe.passwordentry.place(x=220, y=186, width=160, height=30)
    accountframe.cfmpasswordentry = tk.Entry(accountframe, show="*")
    accountframe.cfmpasswordentry.place(x=220, y=232, width=160, height=30)
    accountframe.nextbtn = tk.Button(accountframe, text="Next", fg=THEME_FG, bg=THEME_ACCENT, command=checkpassword)
    accountframe.nextbtn.place(x=255, y=330, width=90, height=30)
    accountframe.wrongtext = tk.Label(accountframe)
    emailframe = tk.Frame(main_frame)
    emailframe.place(x=0, y=30, width=600, height=370)
    authenticatorframe = tk.Frame(main_frame)
    authenticatorframe.place(x=0, y=30, width=600, height=370)
    tabswitcherac = tk.Frame(main_frame, bg="#838383")
    tabswitcherac.place(x=0, y=0, width=600, height=30)
    acac = tk.Label(tabswitcherac, text="Account", fg=THEME_FG, bg=THEME_BG)
    acac.place(x=0, y=0, width=90, height=30)
    acem = tk.Button(tabswitcherac, text="Email", fg=THEME_FG, bg="#d9d9d9", command=lambda: [tabswitcherem.tkraise(), emailframe.tkraise()])
    acem.place(x=90, y=0, width=90, height=30)
    acau = tk.Button(tabswitcherac, text="Authenticator", fg=THEME_FG, bg="#d9d9d9", command=lambda: [tabswitcherau.tkraise(), authenticatorframe.tkraise()]) 
    acau.place(x=180, y=0, width=90, height=30)
    tabswitcherem = tk.Frame(main_frame, bg="#838383")
    tabswitcherem.place(x=0, y=0, width=600, height=30)
    emac = tk.Button(tabswitcherem, text="Account", fg=THEME_FG, bg="#d9d9d9", command=lambda: [tabswitcherac.tkraise(), accountframe.tkraise()])
    emac.place(x=0, y=0, width=90, height=30)
    emem = tk.Label(tabswitcherem, text="Email", fg=THEME_FG, bg=THEME_BG)
    emem.place(x=90, y=0, width=90, height=30)
    emau = tk.Button(tabswitcherem, text="Authenticator", fg=THEME_FG, bg="#d9d9d9", command=lambda: [tabswitcherau.tkraise(), authenticatorframe.tkraise()])
    emau.place(x=180, y=0, width=90, height=30)
    tabswitcherau = tk.Frame(main_frame, bg="#838383")
    tabswitcherau.place(x=0, y=0, width=600, height=30)
    auac = tk.Button(tabswitcherau, text="Account", fg=THEME_FG, bg="#d9d9d9", command=lambda: [tabswitcherac.tkraise(), accountframe.tkraise()])
    auac.place(x=0, y=0, width=90, height=30)
    auem = tk.Button(tabswitcherau, text="Email", fg=THEME_FG, bg="#d9d9d9", command=lambda: [tabswitcherem.tkraise(), emailframe.tkraise()])
    auem.place(x=90, y=0, width=90, height=30)
    auau = tk.Label(tabswitcherau, text="Authenticator", fg=THEME_FG, bg=THEME_BG)
    auau.place(x=180, y=0, width=90, height=30)
    accountframe.tkraise()
    tabswitcherac.tkraise()

def startspeedrun():
    global starttime
    global running
    starttime = time.perf_counter()
    running = True
    updatetimer()
    root.update()

def introscreen():
    for widget in main_frame.winfo_children():
        widget.destroy()
    introscr = tk.Frame(main_frame)
    introscr.place(x=0, y=0, width=600, height=400)
    acs = tk.Label(introscr, text="Account Creation Speedrun", font=("Helvetica", 20, "bold"), fg=THEME_FG, bg=THEME_BG)
    acs.pack(pady=20)
    startbtn = tk.Button(introscr, text="Start", font=THEME_FONT, fg=THEME_FG, bg=THEME_ACCENT, command=lambda: [startspeedrun(), loadeverything()])
    startbtn.pack(pady=10)
    root.update()


def updatetimer():
    if running:
        currentelapsed = elapsedtime + (time.perf_counter() - starttime)
        hours = int(currentelapsed // 3600)
        minutes = int((currentelapsed % 3600) // 60)
        seconds = int(currentelapsed % 60)
        milliseconds = int((currentelapsed - int(currentelapsed)) * 1000)
        speedruntimer.config(text=f"{hours:02d}:{minutes:02d}:{seconds:02d}.{milliseconds:03d}")
        root.after(10, updatetimer)

root = tk.Tk()
root.geometry("600x400")
root.title("Account Creation Speedrun")
root.configure(bg=THEME_BG)
root.option_add("*background", THEME_BG)
root.option_add("*foreground", THEME_FG)
root.option_add("*font", THEME_FONT)
root.option_add("*Entry.background", THEME_FIELD_BG)
root.option_add("*Text.background", THEME_FIELD_BG)
root.option_add("*Listbox.background", THEME_FIELD_BG)
root.option_add("*Button.background", THEME_ACCENT)
root.option_add("*Button.foreground", THEME_ACCENT_FG)
main_frame = tk.Frame(root)
main_frame.place(x=0, y=0, width=600, height=400)
speedruntimerframe = tk.Frame(root, bg="#1a1a1a")
speedruntimerframe.place(x=470, y=0, width=130, height=30)
speedruntimer = tk.Label(speedruntimerframe, text="00:00:00.000", font=("Courier", 13, "bold"), fg=THEME_ACCENT, bg=THEME_FG)
speedruntimer.place(x=0, y=0, width=130, height=30)
pygame.mixer.init()
introscreen()
root.mainloop()