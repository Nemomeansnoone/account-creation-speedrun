import tkinter as tk
from tkinter import ttk
from PIL import Image
from PIL import ImageTk
from tkcalendar import DateEntry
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
firstname = ""
lastname = ""
middlename = ""
fullname = ""
dob = ""

def checkpersonalinfo():
    global accountframe
    global firstname
    global lastname
    global middlename
    global fullname
    global dob
    firstname = accountframe.firstnameentry.get()
    lastname = accountframe.lastnameentry.get()
    middlename = accountframe.middlenameentry.get()
    dob = accountframe.dobentry.get()
    accountframe.wrongtext.destroy()
    if firstname == "" or lastname == "" or dob == "":
        accountframe.wrongtext = tk.Label(accountframe, text="Please fill in all required fields!", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.wrongtext.place(x=220, y=309, width=150, height=16)
    elif middlename == "":
        fullname = firstname + " " + lastname
    else:
        fullname = firstname + " " + middlename + " " + lastname

def account1():
    global accountframe
    for widget in accountframe.winfo_children():
        widget.destroy()
    thlogopath = os.path.join(BASE_DIR, "assets", "images", "tankhublogo.png")
    accountframe.thlogo_img = ImageTk.PhotoImage(Image.open(thlogopath).resize((160, 60)))
    thlogo = tk.Label(accountframe, image=accountframe.thlogo_img)
    thlogo.place(x=220, y=30, width=160, height=60)
    sometext = tk.Label(accountframe, text="Enter your details")
    sometext.place(x=220, y=90, width=160, height=30)
    firstnamelabel = tk.Label(accountframe, text="First Name*", font=("Helvetica", 6))
    firstnamelabel.place(x=220, y=124, width=45, height=16)
    lastnamelabel = tk.Label(accountframe, text="Last Name*", font=("Helvetica", 6))
    lastnamelabel.place(x=220, y=170, width=45, height=16)
    middlenamelabel = tk.Label(accountframe, text="Middle Name", font=("Helvetica", 6))
    middlenamelabel.place(x=220, y=216, width=70, height=16)
    doblabel = tk.Label(accountframe, text="Date of Birth*", font=("Helvetica", 6))
    doblabel.place(x=220, y=262, width=70, height=16)
    accountframe.firstnameentry = tk.Entry(accountframe)
    accountframe.firstnameentry.place(x=220, y=140, width=160, height=30)
    accountframe.lastnameentry = tk.Entry(accountframe)
    accountframe.lastnameentry.place(x=220, y=186, width=160, height=30)
    accountframe.middlenameentry = tk.Entry(accountframe)
    accountframe.middlenameentry.place(x=220, y=232, width=160, height=30)
    accountframe.dobentry = DateEntry(accountframe, date_pattern="dd-mm-yyyy")
    accountframe.dobentry.place(x=220, y=278, width=160, height=30)
    accountframe.nextbtn = tk.Button(accountframe, text="Next", fg=THEME_FG, bg=THEME_ACCENT, command=checkpersonalinfo)
    accountframe.nextbtn.place(x=255, y=330, width=90, height=30)
    accountframe.wrongtext = tk.Label(accountframe)

def checkpasswordstrength(password):
    global accountframe
    if len(password) < 8 or not any(char.isdigit() for char in password) or not any(char.isalpha() for char in password) or not any(char.isupper() for char in password) or not any(char.islower() for char in password) or not any(char in "!@#$%^&*()-_=+[{]}\|;:'\",<.>/?`~" for char in password):
        accountframe.wrongtext.destroy()
        accountframe.wrongtext = tk.Label(accountframe, text="Password needs to include the following:\n- At least 8 characters\n- At least 1 number\n- At least 1 uppercase letter\n- At least 1 lowercase letter\n- At least 1 special character", font=("Helvetica", 6, "italic"), fg="#bb3e3e", justify="left")
        accountframe.wrongtext.place(x=220, y=261, width=140, height=55)
    else:
        account1()

def checkpassword():
    global accountframe
    global username
    global password
    username = accountframe.usernameentry.get()
    password = accountframe.passwordentry.get()
    cfmpassword = accountframe.cfmpasswordentry.get()
    accountframe.wrongtext.destroy()
    if username == "" or password == "" or cfmpassword == "":
        accountframe.wrongtext = tk.Label(accountframe, text="Please fill in all required fields!", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.wrongtext.place(x=220, y=261, width=150, height=16)
    elif password != cfmpassword:
        accountframe.wrongtext = tk.Label(accountframe, text="Passwords do not match!", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.wrongtext.place(x=220, y=261, width=91, height=16)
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
    profilebtnpath = os.path.join(BASE_DIR, "assets", "images", "profilebtn.png")
    emailframe.profilebtn_img = ImageTk.PhotoImage(Image.open(profilebtnpath).resize((30,30)))
    emailframe.profilebutton = tk.Button(emailframe, image=emailframe.profilebtn_img)
    emailframe.profilebutton.place(x=560, y=10, width=30, height=30)
    kgoomailpath = os.path.join(BASE_DIR, "assets", "images", "kgoomail.png")
    emailframe.kgoomaillogo_img = ImageTk.PhotoImage(Image.open(kgoomailpath).resize((100, 30)))
    emailframe.kgoomaillogo = tk.Label(emailframe, image=emailframe.kgoomaillogo_img)
    emailframe.kgoomaillogo.place(x=20, y=10, width=100, height=30)
    emailframe.inboxbtn = tk.Button(emailframe, text="Inbox", fg=THEME_FG, bg="#d9d9d9", command=lambda: emailframe.emailinboxframe.tkraise())
    emailframe.inboxbtn.place(x=20, y=60, width=100, height=30)
    emailframe.spambtn = tk.Button(emailframe, text="Spam", fg=THEME_FG, bg="#d9d9d9", command=lambda: emailframe.emailspamframe.tkraise())
    emailframe.spambtn.place(x=20, y=110, width=100, height=30)
    emailframe.trashbtn = tk.Button(emailframe, text="Trash", fg=THEME_FG, bg="#d9d9d9", command=lambda: emailframe.emailtrashframe.tkraise())
    emailframe.trashbtn.place(x=20, y=160, width=100, height=30)
    emailframe.emailinboxframe = tk.Frame(emailframe, bg="#929292")
    emailframe.emailinboxframe.place(x=140, y=50, width=460, height=320)
    emailframe.emailinboxframe.inboxtext = tk.Label(emailframe.emailinboxframe, text="Inbox", fg=THEME_FG, bg="#929292")
    emailframe.emailinboxframe.inboxtext.place(x=0, y=0, width=40, height=30)
    emailframe.emailinboxframe.email1btn = tk.Button(emailframe.emailinboxframe, text=" Nagareboshi Express [Parcel #860462748710]Out for delivery - Dear cu", fg=THEME_FG, bg="#bebebe")
    emailframe.emailinboxframe.email1btn.place(x=0, y=30, width=460, height=40)
    emailframe.emailinboxframe.email2btn = tk.Button(emailframe.emailinboxframe, text=" OnlyTanks   [Order #539201539]Order succeeded - Dear customer, Your", fg=THEME_FG, bg="#bebebe")
    emailframe.emailinboxframe.email2btn.place(x=0, y=70, width=460, height=40)
    emailframe.emailinboxframe.email3btn = tk.Button(emailframe.emailinboxframe, text=" Bank of Azusawa    Unpaid loans - Dear customer, You have not paid you", fg=THEME_FG, bg="#bebebe")
    emailframe.emailinboxframe.email3btn.place(x=0, y=110, width=460, height=40)
    emailframe.emailinboxframe.email4btn = tk.Button(emailframe.emailinboxframe, text=" IRS     [IRS]Unpaid Taxes - Dear Sir/Madam, Your taxes have not been ", fg=THEME_FG, bg="#bebebe")
    emailframe.emailinboxframe.email4btn.place(x=0, y=150, width=460, height=40)
    emailframe.emailinboxframe.email5btn = tk.Button(emailframe.emailinboxframe, text=" Ah Beng    WOI - WHERE IS MY MONEY?!?!?! I WILL SEND SOMEONE", fg=THEME_FG, bg="#bebebe")
    emailframe.emailinboxframe.email5btn.place(x=0, y=190, width=460, height=40)
    emailframe.emailinboxframe.email6btn = tk.Button(emailframe.emailinboxframe, text=" Someone    Something happened - Open to find out more - What the dog", fg=THEME_FG, bg="#bebebe")
    emailframe.emailinboxframe.email6btn.place(x=0, y=230, width=460, height=40)
    emailframe.emailspamframe = tk.Frame(emailframe, bg="#929292")
    emailframe.emailspamframe.place(x=140, y=50, width=460, height=320)
    emailframe.emailspamframe.spamtext = tk.Label(emailframe.emailspamframe, text="Spam", fg=THEME_FG, bg="#929292")
    emailframe.emailspamframe.spamtext.place(x=0, y=0, width=40, height=30)
    emailframe.emailspamframe.email7btn = tk.Button(emailframe.emailspamframe, text=" Ah Seng    Some stuff - Eyyy sup bro, I heard Ah Beng was causing som", fg=THEME_FG, bg="#bebebe")
    emailframe.emailspamframe.email7btn.place(x=0, y=30, width=460, height=40)
    emailframe.emailspamframe.email8btn = tk.Button(emailframe.emailspamframe, text=" Sidewinder    HOT SINGLE AIM-9'S Looking for heat signatures In your a", fg=THEME_FG, bg="#bebebe")
    emailframe.emailspamframe.email8btn.place(x=0, y=70, width=460, height=40)
    emailframe.emailspamframe.email9btn = tk.Button(emailframe.emailspamframe, text=" Waredot    Urgent security alert - Ello your computer has vairus plz ca", fg=THEME_FG, bg="#bebebe")
    emailframe.emailspamframe.email9btn.place(x=0, y=110, width=460, height=40)
    emailframe.emailtrashframe = tk.Frame(emailframe, bg="#929292")
    emailframe.emailtrashframe.place(x=140, y=50, width=460, height=320)
    emailframe.emailtrashframe.trashtext = tk.Label(emailframe.emailtrashframe, text="Trash", fg=THEME_FG, bg="#929292")
    emailframe.emailtrashframe.trashtext.place(x=0, y=0, width=40, height=30)
    emailframe.emailtrashframe.email10btn = tk.Button(emailframe.emailtrashframe, text=" Joshy    blergh - Ey bruv do you fancy a cup of teaghfotuuyrnlvbizchg;oigk", fg=THEME_FG, bg="#bebebe")
    emailframe.emailtrashframe.email10btn.place(x=0, y=30, width=460, height=40)
    emailframe.emailinboxframe.tkraise()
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
