import tkinter as tk
from tkinter import ttk
from PIL import Image
from PIL import ImageTk
from tkcalendar import DateEntry
import os
import time
import pygame
import random
from scripts import generate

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

profileopen = False
profileopenmg = False

username = ""
passwordtroll = ""
passwordactual = ""
firstname = ""
lastname = ""
middlename = ""
fullname = ""
dob = ""
phonenumber = "1"
emcodetroll = "000000"
emcodeactual = "000000"
emcode2troll = "000000"
emcode2actual = "000000"
emcode3troll = "000000"
emcode3actual = "000000"
mgcodetroll = "000000"
mgcodeactual = "000000"
mgcode2troll = "000000"
mgcode2actual = "000000"
mgcode3troll = "000000"
mgcode3actual = "000000"
enterintoauth = "000000"
authcode = "000000"

ijustneedsomethingtobreaktheifs = ""

sq1 = ""
sa1 = ""
sq2 = ""
sa2 = ""
sq3 = ""
sa3 = ""


def win():
    main_frame.destroy()
    finaltime = speedruntimer.cget("text")
    victorysound = os.path.join(BASE_DIR, "assets", "sounds", "victory.mp3")
    pygame.mixer.music.load(victorysound)
    pygame.mixer.music.play(loops=-1)
    speedruntimerframe.destroy()
    wintext = tk.Label(root, text=f"Congrats, you won with a time of {finaltime}!", font=("Helvetica", 14, "bold")).pack(pady=50)

def stopspeedrun():
    global running
    running = False
    pygame.mixer.music.stop()
    root.after(3000, win)

def checkenterintoauthcode():
    global authenticatorframe
    global enterintoauth
    thing = authenticatorframe.entercodeframe.codeentry.get()
    authenticatorframe.entercodeframe.wrongtext.destroy()
    if thing == enterintoauth:
        account8()
        auth2()
    else:
        authenticatorframe.entercodeframe.wrongtext = tk.Label(authenticatorframe.entercodeframe, text="Invalid code!", font=("Helvetica", 6, "italic"), fg="#bb3e3e", bg=THEME_BG)
        authenticatorframe.entercodeframe.wrongtext.place(x=225, y=151, width=40, height=16)

def auth2andahalf(seconds=30):
    global authenticatorframe
    if seconds > 0:
        authenticatorframe.refreshtext.config(text=f"Refresh in: {seconds}")
        root.after(1000, auth2andahalf, seconds - 1)
    else:
        auth2()

def auth2():
    global authenticatorframe
    global authcode
    authcode = generate.code()
    for widget in authenticatorframe.winfo_children():
        widget.destroy()
    sometext = tk.Label(authenticatorframe, text="TankHub", font=("Helvetica", 8), fg=THEME_FG, bg=THEME_BG)
    sometext.place(x=188, y=30, width=45, height=16)
    addbtn = tk.Button(authenticatorframe, text="+", fg=THEME_FG, bg="#bebebe", command=auth1)
    addbtn.place(x=560, y=15, width=30, height=30)
    codethingy = tk.Label(authenticatorframe, text=f"{authcode}", fg=THEME_FG, bg=THEME_BG)
    codethingy.place(x=188, y=45, width=90, height=26)
    authenticatorframe.refreshtext = tk.Label(authenticatorframe, text="Refresh in: 30", fg=THEME_FG, bg=THEME_BG)
    authenticatorframe.refreshtext.place(x=300, y=46, width=90, height=26)
    auth2andahalf()

def auth1():
    global authenticatorframe
    authenticatorframe.entercodeframe = tk.Frame(authenticatorframe)
    authenticatorframe.entercodeframe.place(x=0, y=0, width=600, height=370)
    authenticatorframe.entercodeframe.sometext = tk.Label(authenticatorframe.entercodeframe, text="Enter the code from the application below.", fg=THEME_FG, bg=THEME_BG)
    authenticatorframe.entercodeframe.sometext.place(x=135, y=80, width=330, height=30)
    authenticatorframe.entercodeframe.codeentry = tk.Entry(authenticatorframe.entercodeframe)
    authenticatorframe.entercodeframe.codeentry.place(x=225, y=120, width=150, height=30)
    authenticatorframe.entercodeframe.nextbtn = tk.Button(authenticatorframe.entercodeframe, text="Next", fg=THEME_FG, bg="#bebebe", command=checkenterintoauthcode)
    authenticatorframe.entercodeframe.nextbtn.place(x=250, y=180, width=100, height=30)
    authenticatorframe.entercodeframe.closebtn = tk.Button(authenticatorframe.entercodeframe, text="X", fg=THEME_FG, bg=THEME_BG, command=authenticatorframe.entercodeframe.destroy)
    authenticatorframe.entercodeframe.closebtn.place(x=10, y=10, width=30, height=30)
    authenticatorframe.entercodeframe.wrongtext = tk.Label(authenticatorframe.entercodeframe)

def sendtext():
    global messageframe
    messageframe.messageframething.errortext = tk.Label (messageframe.messageframething, text="Unable to send message", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
    messageframe.messageframething.errortext.place(x=0, y=323, width=150, height=16)
    root.after(5000, messageframe.messageframething.errortext.destroy)

def messagecode6():
    global messageframe
    global mgcodetroll
    global mgcodeactual
    global mgcode2troll
    global mgcode2actual
    global mgcode3troll
    global mgcode3actual
    mgcode3actual = generate.code()
    for widget in messageframe.listframething.winfo_children():
        widget.destroy()
    for widget in messageframe.messageframething.winfo_children():
        widget.destroy()
    messageframe.listframething.whatsitcalled = tk.Frame(messageframe.listframething)
    messageframe.listframething.whatsitcalled.place(x=0, y=0, width=180, height=60)
    pfppath = os.path.join(BASE_DIR, "assets", "images", "stdpfp.png")
    messageframe.listframething.whatsitcalled.pfp_img = ImageTk.PhotoImage(Image.open(pfppath).resize((40, 40)))
    messageframe.listframething.whatsitcalled.pfp = tk.Label(messageframe.listframething.whatsitcalled, image=messageframe.listframething.whatsitcalled.pfp_img)
    messageframe.listframething.whatsitcalled.pfp.place(x=10, y=10, width=40, height=40)
    messageframe.listframething.whatsitcalled.sendername = tk.Label(messageframe.listframething.whatsitcalled, text="TankHub", font=("Helvetica", 8))
    messageframe.listframething.whatsitcalled.sendername.place(x=65, y=10, width=50, height=16)
    messageframe.listframething.whatsitcalled.preview = tk.Label(messageframe.listframething.whatsitcalled, text=f'Your code is {mgcode3actual}. Do not share it with anyone.', font=("Helvetica", 6), wraplength=90)
    messageframe.listframething.whatsitcalled.preview.place(x=65, y=26, width=90, height=20)
    messageframe.messageframething.textthing = tk.Entry(messageframe.messageframething)
    messageframe.messageframething.textthing.place(x=0, y=340, width=360, height=30)
    messageframe.messageframething.sendbutton = tk.Button(messageframe.messageframething, text="Send", fg=THEME_FG, command=sendtext)
    messageframe.messageframething.sendbutton.place(x=360, y=340, width=60, height=30)
    messageframe.messageframething.text1 = tk.Label(messageframe.messageframething, text=f'Your code is {mgcodetroll}. Do not share it with anyone.', font=("Helvetica", 8), bg="#ececec")
    messageframe.messageframething.text1.place(x=20, y=100, width=250, height=30)
    messageframe.messageframething.text2 = tk.Label(messageframe.messageframething, text=f'Your code is {mgcodeactual}. Do not share it with anyone.', font=("Helvetica", 8), bg="#ececec")
    messageframe.messageframething.text2.place(x=20, y=140, width=250, height=30)
    messageframe.messageframething.text3 = tk.Label(messageframe.messageframething, text=f'Your code is {mgcode2troll}. Do not share it with anyone.', font=("Helvetica", 8), bg="#ececec")
    messageframe.messageframething.text3.place(x=20, y=180, width=250, height=30)
    messageframe.messageframething.text4 = tk.Label(messageframe.messageframething, text=f'Your code is {mgcode2actual}. Do not share it with anyone.', font=("Helvetica", 8), bg="#ececec")
    messageframe.messageframething.text4.place(x=20, y=220, width=250, height=30)
    messageframe.messageframething.text5 = tk.Label(messageframe.messageframething, text=f'Your code is {mgcode3troll}. Do not share it with anyone.', font=("Helvetica", 8), bg="#ececec")
    messageframe.messageframething.text5.place(x=20, y=260, width=250, height=30)
    messageframe.messageframething.text6 = tk.Label(messageframe.messageframething, text=f'Your code is {mgcode3actual}. Do not share it with anyone.', font=("Helvetica", 8), bg="#ececec")
    messageframe.messageframething.text6.place(x=20, y=300, width=250, height=30)
    profilebtnpath = os.path.join(BASE_DIR, "assets", "images", "profile.png")
    messageframe.messageframething.profilebtn_img = ImageTk.PhotoImage(Image.open(profilebtnpath).resize((30,30)))
    messageframe.messageframething.profilebutton = tk.Button(messageframe.messageframething, image=messageframe.messageframething.profilebtn_img, command=profilebuttonmg)
    messageframe.messageframething.profilebutton.place(x=380, y=10, width=30, height=30)

def messagecode5():
    global messageframe
    global mgcodetroll
    global mgcodeactual
    global mgcode2troll
    global mgcode2actual
    global mgcode3troll
    mgcode3troll = generate.code()
    for widget in messageframe.listframething.winfo_children():
        widget.destroy()
    for widget in messageframe.messageframething.winfo_children():
        widget.destroy()
    messageframe.listframething.whatsitcalled = tk.Frame(messageframe.listframething)
    messageframe.listframething.whatsitcalled.place(x=0, y=0, width=180, height=60)
    pfppath = os.path.join(BASE_DIR, "assets", "images", "stdpfp.png")
    messageframe.listframething.whatsitcalled.pfp_img = ImageTk.PhotoImage(Image.open(pfppath).resize((40, 40)))
    messageframe.listframething.whatsitcalled.pfp = tk.Label(messageframe.listframething.whatsitcalled, image=messageframe.listframething.whatsitcalled.pfp_img)
    messageframe.listframething.whatsitcalled.pfp.place(x=10, y=10, width=40, height=40)
    messageframe.listframething.whatsitcalled.sendername = tk.Label(messageframe.listframething.whatsitcalled, text="TankHub", font=("Helvetica", 8))
    messageframe.listframething.whatsitcalled.sendername.place(x=65, y=10, width=50, height=16)
    messageframe.listframething.whatsitcalled.preview = tk.Label(messageframe.listframething.whatsitcalled, text=f'Your code is {mgcode3troll}. Do not share it with anyone.', font=("Helvetica", 6), wraplength=90)
    messageframe.listframething.whatsitcalled.preview.place(x=65, y=26, width=90, height=20)
    messageframe.messageframething.textthing = tk.Entry(messageframe.messageframething)
    messageframe.messageframething.textthing.place(x=0, y=340, width=360, height=30)
    messageframe.messageframething.sendbutton = tk.Button(messageframe.messageframething, text="Send", fg=THEME_FG, command=sendtext)
    messageframe.messageframething.sendbutton.place(x=360, y=340, width=60, height=30)
    messageframe.messageframething.text1 = tk.Label(messageframe.messageframething, text=f'Your code is {mgcodetroll}. Do not share it with anyone.', font=("Helvetica", 8), bg="#ececec")
    messageframe.messageframething.text1.place(x=20, y=140, width=250, height=30)
    messageframe.messageframething.text2 = tk.Label(messageframe.messageframething, text=f'Your code is {mgcodeactual}. Do not share it with anyone.', font=("Helvetica", 8), bg="#ececec")
    messageframe.messageframething.text2.place(x=20, y=180, width=250, height=30)
    messageframe.messageframething.text3 = tk.Label(messageframe.messageframething, text=f'Your code is {mgcode2troll}. Do not share it with anyone.', font=("Helvetica", 8), bg="#ececec")
    messageframe.messageframething.text3.place(x=20, y=220, width=250, height=30)
    messageframe.messageframething.text4 = tk.Label(messageframe.messageframething, text=f'Your code is {mgcode2actual}. Do not share it with anyone.', font=("Helvetica", 8), bg="#ececec")
    messageframe.messageframething.text4.place(x=20, y=260, width=250, height=30)
    messageframe.messageframething.text5 = tk.Label(messageframe.messageframething, text=f'Your code is {mgcode3troll}. Do not share it with anyone.', font=("Helvetica", 8), bg="#ececec")
    messageframe.messageframething.text5.place(x=20, y=300, width=250, height=30)
    profilebtnpath = os.path.join(BASE_DIR, "assets", "images", "profile.png")
    messageframe.messageframething.profilebtn_img = ImageTk.PhotoImage(Image.open(profilebtnpath).resize((30,30)))
    messageframe.messageframething.profilebutton = tk.Button(messageframe.messageframething, image=messageframe.messageframething.profilebtn_img, command=profilebuttonmg)
    messageframe.messageframething.profilebutton.place(x=380, y=10, width=30, height=30)
    root.after(10000, messagecode6)

def messagecode4():
    global messageframe
    global mgcodetroll
    global mgcodeactual
    global mgcode2troll
    global mgcode2actual
    mgcode2actual = generate.code()
    for widget in messageframe.listframething.winfo_children():
        widget.destroy()
    for widget in messageframe.messageframething.winfo_children():
        widget.destroy()
    messageframe.listframething.whatsitcalled = tk.Frame(messageframe.listframething)
    messageframe.listframething.whatsitcalled.place(x=0, y=0, width=180, height=60)
    pfppath = os.path.join(BASE_DIR, "assets", "images", "stdpfp.png")
    messageframe.listframething.whatsitcalled.pfp_img = ImageTk.PhotoImage(Image.open(pfppath).resize((40, 40)))
    messageframe.listframething.whatsitcalled.pfp = tk.Label(messageframe.listframething.whatsitcalled, image=messageframe.listframething.whatsitcalled.pfp_img)
    messageframe.listframething.whatsitcalled.pfp.place(x=10, y=10, width=40, height=40)
    messageframe.listframething.whatsitcalled.sendername = tk.Label(messageframe.listframething.whatsitcalled, text="TankHub", font=("Helvetica", 8))
    messageframe.listframething.whatsitcalled.sendername.place(x=65, y=10, width=50, height=16)
    messageframe.listframething.whatsitcalled.preview = tk.Label(messageframe.listframething.whatsitcalled, text=f'Your code is {mgcode2actual}. Do not share it with anyone.', font=("Helvetica", 6), wraplength=90)
    messageframe.listframething.whatsitcalled.preview.place(x=65, y=26, width=90, height=20)
    messageframe.messageframething.textthing = tk.Entry(messageframe.messageframething)
    messageframe.messageframething.textthing.place(x=0, y=340, width=360, height=30)
    messageframe.messageframething.sendbutton = tk.Button(messageframe.messageframething, text="Send", fg=THEME_FG, command=sendtext)
    messageframe.messageframething.sendbutton.place(x=360, y=340, width=60, height=30)
    messageframe.messageframething.text1 = tk.Label(messageframe.messageframething, text=f'Your code is {mgcodetroll}. Do not share it with anyone.', font=("Helvetica", 8), bg="#ececec")
    messageframe.messageframething.text1.place(x=20, y=180, width=250, height=30)
    messageframe.messageframething.text2 = tk.Label(messageframe.messageframething, text=f'Your code is {mgcodeactual}. Do not share it with anyone.', font=("Helvetica", 8), bg="#ececec")
    messageframe.messageframething.text2.place(x=20, y=220, width=250, height=30)
    messageframe.messageframething.text3 = tk.Label(messageframe.messageframething, text=f'Your code is {mgcode2troll}. Do not share it with anyone.', font=("Helvetica", 8), bg="#ececec")
    messageframe.messageframething.text3.place(x=20, y=260, width=250, height=30)
    messageframe.messageframething.text4 = tk.Label(messageframe.messageframething, text=f'Your code is {mgcode2actual}. Do not share it with anyone.', font=("Helvetica", 8), bg="#ececec")
    messageframe.messageframething.text4.place(x=20, y=300, width=250, height=30)
    profilebtnpath = os.path.join(BASE_DIR, "assets", "images", "profile.png")
    messageframe.messageframething.profilebtn_img = ImageTk.PhotoImage(Image.open(profilebtnpath).resize((30,30)))
    messageframe.messageframething.profilebutton = tk.Button(messageframe.messageframething, image=messageframe.messageframething.profilebtn_img, command=profilebuttonmg)
    messageframe.messageframething.profilebutton.place(x=380, y=10, width=30, height=30)

def messagecode3():
    global messageframe
    global mgcodetroll
    global mgcodeactual
    global mgcode2troll
    mgcode2troll = generate.code()
    for widget in messageframe.listframething.winfo_children():
        widget.destroy()
    for widget in messageframe.messageframething.winfo_children():
        widget.destroy()
    messageframe.listframething.whatsitcalled = tk.Frame(messageframe.listframething)
    messageframe.listframething.whatsitcalled.place(x=0, y=0, width=180, height=60)
    pfppath = os.path.join(BASE_DIR, "assets", "images", "stdpfp.png")
    messageframe.listframething.whatsitcalled.pfp_img = ImageTk.PhotoImage(Image.open(pfppath).resize((40, 40)))
    messageframe.listframething.whatsitcalled.pfp = tk.Label(messageframe.listframething.whatsitcalled, image=messageframe.listframething.whatsitcalled.pfp_img)
    messageframe.listframething.whatsitcalled.pfp.place(x=10, y=10, width=40, height=40)
    messageframe.listframething.whatsitcalled.sendername = tk.Label(messageframe.listframething.whatsitcalled, text="TankHub", font=("Helvetica", 8))
    messageframe.listframething.whatsitcalled.sendername.place(x=65, y=10, width=50, height=16)
    messageframe.listframething.whatsitcalled.preview = tk.Label(messageframe.listframething.whatsitcalled, text=f'Your code is {mgcode2troll}. Do not share it with anyone.', font=("Helvetica", 6), wraplength=90)
    messageframe.listframething.whatsitcalled.preview.place(x=65, y=26, width=90, height=20)
    messageframe.messageframething.textthing = tk.Entry(messageframe.messageframething)
    messageframe.messageframething.textthing.place(x=0, y=340, width=360, height=30)
    messageframe.messageframething.sendbutton = tk.Button(messageframe.messageframething, text="Send", fg=THEME_FG, command=sendtext)
    messageframe.messageframething.sendbutton.place(x=360, y=340, width=60, height=30)
    messageframe.messageframething.text1 = tk.Label(messageframe.messageframething, text=f'Your code is {mgcodetroll}. Do not share it with anyone.', font=("Helvetica", 8), bg="#ececec")
    messageframe.messageframething.text1.place(x=20, y=220, width=250, height=30)
    messageframe.messageframething.text2 = tk.Label(messageframe.messageframething, text=f'Your code is {mgcodeactual}. Do not share it with anyone.', font=("Helvetica", 8), bg="#ececec")
    messageframe.messageframething.text2.place(x=20, y=260, width=250, height=30)
    messageframe.messageframething.text3 = tk.Label(messageframe.messageframething, text=f'Your code is {mgcode2troll}. Do not share it with anyone.', font=("Helvetica", 8), bg="#ececec")
    messageframe.messageframething.text3.place(x=20, y=300, width=250, height=30)
    profilebtnpath = os.path.join(BASE_DIR, "assets", "images", "profile.png")
    messageframe.messageframething.profilebtn_img = ImageTk.PhotoImage(Image.open(profilebtnpath).resize((30,30)))
    messageframe.messageframething.profilebutton = tk.Button(messageframe.messageframething, image=messageframe.messageframething.profilebtn_img, command=profilebuttonmg)
    messageframe.messageframething.profilebutton.place(x=380, y=10, width=30, height=30)
    root.after(10000, messagecode4)

def messagecode2():
    global messageframe
    global mgcodetroll
    global mgcodeactual
    mgcodeactual = generate.code()
    for widget in messageframe.listframething.winfo_children():
        widget.destroy()
    for widget in messageframe.messageframething.winfo_children():
        widget.destroy()
    messageframe.listframething.whatsitcalled = tk.Frame(messageframe.listframething)
    messageframe.listframething.whatsitcalled.place(x=0, y=0, width=180, height=60)
    pfppath = os.path.join(BASE_DIR, "assets", "images", "stdpfp.png")
    messageframe.listframething.whatsitcalled.pfp_img = ImageTk.PhotoImage(Image.open(pfppath).resize((40, 40)))
    messageframe.listframething.whatsitcalled.pfp = tk.Label(messageframe.listframething.whatsitcalled, image=messageframe.listframething.whatsitcalled.pfp_img)
    messageframe.listframething.whatsitcalled.pfp.place(x=10, y=10, width=40, height=40)
    messageframe.listframething.whatsitcalled.sendername = tk.Label(messageframe.listframething.whatsitcalled, text="TankHub", font=("Helvetica", 8))
    messageframe.listframething.whatsitcalled.sendername.place(x=65, y=10, width=50, height=16)
    messageframe.listframething.whatsitcalled.preview = tk.Label(messageframe.listframething.whatsitcalled, text=f'Your code is {mgcodeactual}. Do not share it with anyone.', font=("Helvetica", 6), wraplength=90)
    messageframe.listframething.whatsitcalled.preview.place(x=65, y=26, width=90, height=20)
    messageframe.messageframething.textthing = tk.Entry(messageframe.messageframething)
    messageframe.messageframething.textthing.place(x=0, y=340, width=360, height=30)
    messageframe.messageframething.sendbutton = tk.Button(messageframe.messageframething, text="Send", fg=THEME_FG, command=sendtext)
    messageframe.messageframething.sendbutton.place(x=360, y=340, width=60, height=30)
    messageframe.messageframething.text1 = tk.Label(messageframe.messageframething, text=f'Your code is {mgcodetroll}. Do not share it with anyone.', font=("Helvetica", 8), bg="#ececec")
    messageframe.messageframething.text1.place(x=20, y=260, width=250, height=30)
    messageframe.messageframething.text2 = tk.Label(messageframe.messageframething, text=f'Your code is {mgcodeactual}. Do not share it with anyone.', font=("Helvetica", 8), bg="#ececec")
    messageframe.messageframething.text2.place(x=20, y=300, width=250, height=30)
    profilebtnpath = os.path.join(BASE_DIR, "assets", "images", "profile.png")
    messageframe.messageframething.profilebtn_img = ImageTk.PhotoImage(Image.open(profilebtnpath).resize((30,30)))
    messageframe.messageframething.profilebutton = tk.Button(messageframe.messageframething, image=messageframe.messageframething.profilebtn_img, command=profilebuttonmg)
    messageframe.messageframething.profilebutton.place(x=380, y=10, width=30, height=30)

def messagecode1():
    global messageframe
    global mgcodetroll
    mgcodetroll = generate.code()
    for widget in messageframe.listframething.winfo_children():
        widget.destroy()
    for widget in messageframe.messageframething.winfo_children():
        widget.destroy()
    messageframe.listframething.whatsitcalled = tk.Frame(messageframe.listframething)
    messageframe.listframething.whatsitcalled.place(x=0, y=0, width=180, height=60)
    pfppath = os.path.join(BASE_DIR, "assets", "images", "stdpfp.png")
    messageframe.listframething.whatsitcalled.pfp_img = ImageTk.PhotoImage(Image.open(pfppath).resize((40, 40)))
    messageframe.listframething.whatsitcalled.pfp = tk.Label(messageframe.listframething.whatsitcalled, image=messageframe.listframething.whatsitcalled.pfp_img)
    messageframe.listframething.whatsitcalled.pfp.place(x=10, y=10, width=40, height=40)
    messageframe.listframething.whatsitcalled.sendername = tk.Label(messageframe.listframething.whatsitcalled, text="TankHub", font=("Helvetica", 8))
    messageframe.listframething.whatsitcalled.sendername.place(x=65, y=10, width=50, height=16)
    messageframe.listframething.whatsitcalled.preview = tk.Label(messageframe.listframething.whatsitcalled, text=f'Your code is {mgcodetroll}. Do not share it with anyone.', font=("Helvetica", 6), wraplength=90)
    messageframe.listframething.whatsitcalled.preview.place(x=65, y=26, width=90, height=20)
    messageframe.messageframething.textthing = tk.Entry(messageframe.messageframething)
    messageframe.messageframething.textthing.place(x=0, y=340, width=360, height=30)
    messageframe.messageframething.sendbutton = tk.Button(messageframe.messageframething, text="Send", fg=THEME_FG, command=sendtext)
    messageframe.messageframething.sendbutton.place(x=360, y=340, width=60, height=30)
    messageframe.messageframething.text1 = tk.Label(messageframe.messageframething, text=f'Your code is {mgcodetroll}. Do not share it with anyone.', font=("Helvetica", 8), bg="#ececec")
    messageframe.messageframething.text1.place(x=20, y=300, width=250, height=30)
    profilebtnpath = os.path.join(BASE_DIR, "assets", "images", "profile.png")
    messageframe.messageframething.profilebtn_img = ImageTk.PhotoImage(Image.open(profilebtnpath).resize((30,30)))
    messageframe.messageframething.profilebutton = tk.Button(messageframe.messageframething, image=messageframe.messageframething.profilebtn_img, command=profilebuttonmg)
    messageframe.messageframething.profilebutton.place(x=380, y=10, width=30, height=30)
    root.after(10000, messagecode2)

def profilebuttonmg():
    global profileopenmg
    global messageframe
    if profileopenmg == False:
        profileopenmg = True
        messageframe.profileframe = tk.Frame(messageframe)
        messageframe.profileframe.place(x=420, y=50, width=180, height=170)
        profilepath = os.path.join(BASE_DIR, "assets", "images", "profile.png")
        messageframe.profileframe.profile_img = ImageTk.PhotoImage(Image.open(profilepath).resize((90, 90)))
        profile = tk.Label(messageframe.profileframe, image=messageframe.profileframe.profile_img)
        profile.place(x=45, y=10, width=90, height=90)
        nametext = tk.Label(messageframe.profileframe, text="Josh Haboosh")
        nametext.place(x=45, y=100, width=90, height=20)
        number = tk.Label(messageframe.profileframe, text=f'{phonenumber}', font=("Helvetica", 8))
        number.place(x=20, y=120, width=140, height=20)
    else:
        profileopenmg = False
        messageframe.profileframe.destroy()

def email10open():
    global emailframe
    emailframe.openemailframe = tk.Frame(emailframe)
    emailframe.openemailframe.place(x=0, y=0, width=600, height=370)
    backbtn = tk.Button(emailframe.openemailframe, text="X", fg=THEME_FG, bg="#bebebe", command=emailframe.openemailframe.destroy)
    backbtn.place(x=10, y=10, width=30, height=30)
    pfpimgpath = os.path.join(BASE_DIR, "assets", "images", "stdpfp.png")
    emailframe.pfpimage_img = ImageTk.PhotoImage(Image.open(pfpimgpath).resize((50, 50)))
    pfpimage1 = tk.Label(emailframe.openemailframe, image=emailframe.pfpimage_img)
    pfpimage1.place(x=60, y=20, width=50, height=50)
    nametext1 = tk.Label(emailframe.openemailframe, text="Joshy", fg=THEME_FG, bg=THEME_BG)
    nametext1.place(x=120, y=25, width=40, height=20)
    totext1 = tk.Label(emailframe.openemailframe, text="to me", fg=THEME_FG, bg=THEME_BG)
    totext1.place(x=120, y=50, width=40, height=20)
    emailcontent1 = tk.Label(emailframe.openemailframe, text="Ey bruv do you fancy a cup of teaghfotuuyrnlvbizchg;oigksduoighoawerisudghoruewa;pgjrvaeilzsb;njvrealoinjrzdflvgehsgrazhfij",wraplength=390, fg=THEME_FG, bg=THEME_BG, justify="left")
    emailcontent1.place(x=100, y=80, width=390, height=100)
    subjecttext1 = tk.Label(emailframe.openemailframe, text="Blergh", fg=THEME_FG, bg=THEME_BG)
    subjecttext1.place(x=260, y=35, width=200, height=20)

def email9open():
    global emailframe
    emailframe.openemailframe = tk.Frame(emailframe)
    emailframe.openemailframe.place(x=0, y=0, width=600, height=370)
    backbtn = tk.Button(emailframe.openemailframe, text="X", fg=THEME_FG, bg="#bebebe", command=emailframe.openemailframe.destroy)
    backbtn.place(x=10, y=10, width=30, height=30)
    pfpimgpath = os.path.join(BASE_DIR, "assets", "images", "stdpfp.png")
    emailframe.pfpimage_img = ImageTk.PhotoImage(Image.open(pfpimgpath).resize((50, 50)))
    pfpimage1 = tk.Label(emailframe.openemailframe, image=emailframe.pfpimage_img)
    pfpimage1.place(x=60, y=20, width=50, height=50)
    nametext1 = tk.Label(emailframe.openemailframe, text="Waredot", fg=THEME_FG, bg=THEME_BG)
    nametext1.place(x=120, y=25, width=70, height=20)
    totext1 = tk.Label(emailframe.openemailframe, text="to me", fg=THEME_FG, bg=THEME_BG)
    totext1.place(x=120, y=50, width=40, height=20)
    emailcontent1 = tk.Label(emailframe.openemailframe, text="Ello your computer has vairus plz call us to fix at 32985734976",wraplength=390, fg=THEME_FG, bg=THEME_BG, justify="left")
    emailcontent1.place(x=100, y=80, width=390, height=100)
    subjecttext1 = tk.Label(emailframe.openemailframe, text="Urgent Security Alert", fg=THEME_FG, bg=THEME_BG)
    subjecttext1.place(x=260, y=35, width=200, height=20)

def email8open():
    global emailframe
    emailframe.openemailframe = tk.Frame(emailframe)
    emailframe.openemailframe.place(x=0, y=0, width=600, height=370)
    backbtn = tk.Button(emailframe.openemailframe, text="X", fg=THEME_FG, bg="#bebebe", command=emailframe.openemailframe.destroy)
    backbtn.place(x=10, y=10, width=30, height=30)
    pfpimgpath = os.path.join(BASE_DIR, "assets", "images", "stdpfp.png")
    emailframe.pfpimage_img = ImageTk.PhotoImage(Image.open(pfpimgpath).resize((50, 50)))
    pfpimage1 = tk.Label(emailframe.openemailframe, image=emailframe.pfpimage_img)
    pfpimage1.place(x=60, y=20, width=50, height=50)
    nametext1 = tk.Label(emailframe.openemailframe, text="Sidewinder", fg=THEME_FG, bg=THEME_BG)
    nametext1.place(x=120, y=25, width=70, height=20)
    totext1 = tk.Label(emailframe.openemailframe, text="to me", fg=THEME_FG, bg=THEME_BG)
    totext1.place(x=120, y=50, width=40, height=20)
    emailcontent1 = tk.Label(emailframe.openemailframe, text="Looking for heat signatures\nIn your area\n1.3km away!",wraplength=390, fg=THEME_FG, bg=THEME_BG, justify="left")
    emailcontent1.place(x=100, y=80, width=390, height=100)
    subjecttext1 = tk.Label(emailframe.openemailframe, text="HOT SINGLE AIM-9'S", fg=THEME_FG, bg=THEME_BG)
    subjecttext1.place(x=260, y=35, width=200, height=20)

def email7open():
    global emailframe
    emailframe.openemailframe = tk.Frame(emailframe)
    emailframe.openemailframe.place(x=0, y=0, width=600, height=370)
    backbtn = tk.Button(emailframe.openemailframe, text="X", fg=THEME_FG, bg="#bebebe", command=emailframe.openemailframe.destroy)
    backbtn.place(x=10, y=10, width=30, height=30)
    pfpimgpath = os.path.join(BASE_DIR, "assets", "images", "stdpfp.png")
    emailframe.pfpimage_img = ImageTk.PhotoImage(Image.open(pfpimgpath).resize((50, 50)))
    pfpimage1 = tk.Label(emailframe.openemailframe, image=emailframe.pfpimage_img)
    pfpimage1.place(x=60, y=20, width=50, height=50)
    nametext1 = tk.Label(emailframe.openemailframe, text="Ah Seng", fg=THEME_FG, bg=THEME_BG)
    nametext1.place(x=120, y=25, width=60, height=20)
    totext1 = tk.Label(emailframe.openemailframe, text="to me", fg=THEME_FG, bg=THEME_BG)
    totext1.place(x=120, y=50, width=40, height=20)
    emailcontent1 = tk.Label(emailframe.openemailframe, text="Eyyy sup bro, I heard Ah Beng was causing some trouble with you, how about i give you a loan with the low low interest of 20%? deal?",wraplength=390, fg=THEME_FG, bg=THEME_BG, justify="left")
    emailcontent1.place(x=100, y=80, width=390, height=100)
    subjecttext1 = tk.Label(emailframe.openemailframe, text="Some stuff", fg=THEME_FG, bg=THEME_BG)
    subjecttext1.place(x=260, y=35, width=200, height=20)

def email6open():
    global emailframe
    emailframe.openemailframe = tk.Frame(emailframe)
    emailframe.openemailframe.place(x=0, y=0, width=600, height=370)
    backbtn = tk.Button(emailframe.openemailframe, text="X", fg=THEME_FG, bg="#bebebe", command=emailframe.openemailframe.destroy)
    backbtn.place(x=10, y=10, width=30, height=30)
    pfpimgpath = os.path.join(BASE_DIR, "assets", "images", "stdpfp.png")
    emailframe.pfpimage_img = ImageTk.PhotoImage(Image.open(pfpimgpath).resize((50, 50)))
    pfpimage1 = tk.Label(emailframe.openemailframe, image=emailframe.pfpimage_img)
    pfpimage1.place(x=60, y=20, width=50, height=50)
    nametext1 = tk.Label(emailframe.openemailframe, text="Someone", fg=THEME_FG, bg=THEME_BG)
    nametext1.place(x=120, y=25, width=60, height=20)
    totext1 = tk.Label(emailframe.openemailframe, text="to me", fg=THEME_FG, bg=THEME_BG)
    totext1.place(x=120, y=50, width=40, height=20)
    emailcontent1 = tk.Label(emailframe.openemailframe, text="What the dog doin?",wraplength=390, fg=THEME_FG, bg=THEME_BG, justify="left")
    emailcontent1.place(x=100, y=80, width=390, height=100)
    subjecttext1 = tk.Label(emailframe.openemailframe, text="Something happened - Open to find out more", fg=THEME_FG, bg=THEME_BG)
    subjecttext1.place(x=260, y=35, width=200, height=20)

def email5open():
    global emailframe
    emailframe.openemailframe = tk.Frame(emailframe)
    emailframe.openemailframe.place(x=0, y=0, width=600, height=370)
    backbtn = tk.Button(emailframe.openemailframe, text="X", fg=THEME_FG, bg="#bebebe", command=emailframe.openemailframe.destroy)
    backbtn.place(x=10, y=10, width=30, height=30)
    pfpimgpath = os.path.join(BASE_DIR, "assets", "images", "stdpfp.png")
    emailframe.pfpimage_img = ImageTk.PhotoImage(Image.open(pfpimgpath).resize((50, 50)))
    pfpimage1 = tk.Label(emailframe.openemailframe, image=emailframe.pfpimage_img)
    pfpimage1.place(x=60, y=20, width=50, height=50)
    nametext1 = tk.Label(emailframe.openemailframe, text="Ah Beng", fg=THEME_FG, bg=THEME_BG)
    nametext1.place(x=120, y=25, width=50, height=20)
    totext1 = tk.Label(emailframe.openemailframe, text="to me", fg=THEME_FG, bg=THEME_BG)
    totext1.place(x=120, y=50, width=40, height=20)
    emailcontent1 = tk.Label(emailframe.openemailframe, text="WHERE IS MY MONEY?!?!?! I WILL SEND SOMEONE TO SETTLE IT WITH YOU IF YOU CANNOT PAY UP!!!!!!!!! YOU HAVE UNTIL 3PM TOMORROW TO FIGURE IT OUT",wraplength=390, fg=THEME_FG, bg=THEME_BG, justify="left")
    emailcontent1.place(x=100, y=80, width=390, height=100)
    subjecttext1 = tk.Label(emailframe.openemailframe, text="WOI", fg=THEME_FG, bg=THEME_BG)
    subjecttext1.place(x=260, y=35, width=200, height=20)

def email4open():
    global emailframe
    emailframe.openemailframe = tk.Frame(emailframe)
    emailframe.openemailframe.place(x=0, y=0, width=600, height=370)
    backbtn = tk.Button(emailframe.openemailframe, text="X", fg=THEME_FG, bg="#bebebe", command=emailframe.openemailframe.destroy)
    backbtn.place(x=10, y=10, width=30, height=30)
    pfpimgpath = os.path.join(BASE_DIR, "assets", "images", "bankpfp.png")
    emailframe.pfpimage_img = ImageTk.PhotoImage(Image.open(pfpimgpath).resize((50, 50)))
    pfpimage1 = tk.Label(emailframe.openemailframe, image=emailframe.pfpimage_img)
    pfpimage1.place(x=60, y=20, width=50, height=50)
    nametext1 = tk.Label(emailframe.openemailframe, text="IRS", fg=THEME_FG, bg=THEME_BG)
    nametext1.place(x=120, y=25, width=30, height=20)
    totext1 = tk.Label(emailframe.openemailframe, text="to me", fg=THEME_FG, bg=THEME_BG)
    totext1.place(x=120, y=50, width=40, height=20)
    hellotext1 = tk.Label(emailframe.openemailframe, text="Dear Sir/Madam,", fg=THEME_FG, bg=THEME_BG)
    hellotext1.place(x=100, y=80, width=110, height=20)
    emailcontent1 = tk.Label(emailframe.openemailframe, text="Your taxes have not been paid for the last fiscal year. Please rectify this immediately or law enforcement will be sent after you.",wraplength=390, fg=THEME_FG, bg=THEME_BG, justify="left")
    emailcontent1.place(x=100, y=100, width=390, height=100)
    subjecttext1 = tk.Label(emailframe.openemailframe, text="[IRS]Unpaid Taxes", fg=THEME_FG, bg=THEME_BG)
    subjecttext1.place(x=260, y=35, width=200, height=20)

def email3open():
    global emailframe
    emailframe.openemailframe = tk.Frame(emailframe)
    emailframe.openemailframe.place(x=0, y=0, width=600, height=370)
    backbtn = tk.Button(emailframe.openemailframe, text="X", fg=THEME_FG, bg="#bebebe", command=emailframe.openemailframe.destroy)
    backbtn.place(x=10, y=10, width=30, height=30)
    pfpimgpath = os.path.join(BASE_DIR, "assets", "images", "bankpfp.png")
    emailframe.pfpimage_img = ImageTk.PhotoImage(Image.open(pfpimgpath).resize((50, 50)))
    pfpimage1 = tk.Label(emailframe.openemailframe, image=emailframe.pfpimage_img)
    pfpimage1.place(x=60, y=20, width=50, height=50)
    nametext1 = tk.Label(emailframe.openemailframe, text="Bank of Azusawa", fg=THEME_FG, bg=THEME_BG)
    nametext1.place(x=120, y=25, width=110, height=20)
    totext1 = tk.Label(emailframe.openemailframe, text="to me", fg=THEME_FG, bg=THEME_BG)
    totext1.place(x=120, y=50, width=40, height=20)
    hellotext1 = tk.Label(emailframe.openemailframe, text="Dear Customer,", fg=THEME_FG, bg=THEME_BG)
    hellotext1.place(x=100, y=80, width=110, height=20)
    emailcontent1 = tk.Label(emailframe.openemailframe, text="You have not paid your loans in the allowed grace period. Please make payment within the next 7 days or we will take legal action against you.",wraplength=390, fg=THEME_FG, bg=THEME_BG, justify="left")
    emailcontent1.place(x=100, y=100, width=390, height=100)
    subjecttext1 = tk.Label(emailframe.openemailframe, text="Unpaid loans", fg=THEME_FG, bg=THEME_BG)
    subjecttext1.place(x=260, y=35, width=200, height=20)

def email2open():
    global emailframe
    emailframe.openemailframe = tk.Frame(emailframe)
    emailframe.openemailframe.place(x=0, y=0, width=600, height=370)
    backbtn = tk.Button(emailframe.openemailframe, text="X", fg=THEME_FG, bg="#bebebe", command=emailframe.openemailframe.destroy)
    backbtn.place(x=10, y=10, width=30, height=30)
    pfpimgpath = os.path.join(BASE_DIR, "assets", "images", "onlytankspfp.png")
    emailframe.pfpimage_img = ImageTk.PhotoImage(Image.open(pfpimgpath).resize((50, 50)))
    pfpimage1 = tk.Label(emailframe.openemailframe, image=emailframe.pfpimage_img)
    pfpimage1.place(x=60, y=20, width=50, height=50)
    nametext1 = tk.Label(emailframe.openemailframe, text="OnlyTanks", fg=THEME_FG, bg=THEME_BG)
    nametext1.place(x=120, y=25, width=60, height=20)
    totext1 = tk.Label(emailframe.openemailframe, text="to me", fg=THEME_FG, bg=THEME_BG)
    totext1.place(x=120, y=50, width=40, height=20)
    hellotext1 = tk.Label(emailframe.openemailframe, text="Dear Customer,", fg=THEME_FG, bg=THEME_BG)
    hellotext1.place(x=100, y=80, width=110, height=20)
    emailcontent1 = tk.Label(emailframe.openemailframe, text="Your order for\n1x USED 8.8CM SPRGR. SHELL CASING - BLACK AND SOOTY\nhas succeeded and your package has been handed over to our delivery partner.\nThank you for your purchase on OnlyTanks!",wraplength=390, fg=THEME_FG, bg=THEME_BG, justify="left")
    emailcontent1.place(x=100, y=100, width=390, height=100)
    subjecttext1 = tk.Label(emailframe.openemailframe, text="[Order #539201539]Order succeeded", fg=THEME_FG, bg=THEME_BG)
    subjecttext1.place(x=260, y=35, width=250, height=20)

def email1open():
    global emailframe
    emailframe.openemailframe = tk.Frame(emailframe)
    emailframe.openemailframe.place(x=0, y=0, width=600, height=370)
    backbtn = tk.Button(emailframe.openemailframe, text="X", fg=THEME_FG, bg="#bebebe", command=emailframe.openemailframe.destroy)
    backbtn.place(x=10, y=10, width=30, height=30)
    pfpimgpath = os.path.join(BASE_DIR, "assets", "images", "expresspfp.png")
    emailframe.pfpimage_img = ImageTk.PhotoImage(Image.open(pfpimgpath).resize((50, 50)))
    pfpimage1 = tk.Label(emailframe.openemailframe, image=emailframe.pfpimage_img)
    pfpimage1.place(x=60, y=20, width=50, height=50)
    nametext1 = tk.Label(emailframe.openemailframe, text="Nagareboshi Express", fg=THEME_FG, bg=THEME_BG)
    nametext1.place(x=120, y=25, width=140, height=20)
    totext1 = tk.Label(emailframe.openemailframe, text="to me", fg=THEME_FG, bg=THEME_BG)
    totext1.place(x=120, y=50, width=40, height=20)
    hellotext1 = tk.Label(emailframe.openemailframe, text="Dear Customer,", fg=THEME_FG, bg=THEME_BG)
    hellotext1.place(x=100, y=80, width=110, height=20)
    emailcontent1 = tk.Label(emailframe.openemailframe, text="Your parcel with number #86046274810 is now out for delivery and will arrive within the next 4 days.\nThank you for choosing Nagareboshi Express delivery services.",wraplength=390, fg=THEME_FG, bg=THEME_BG, justify="left")
    emailcontent1.place(x=100, y=100, width=390, height=70)
    subjecttext1 = tk.Label(emailframe.openemailframe, text="[Parcel #860462748710]Out for delivery", fg=THEME_FG, bg=THEME_BG)
    subjecttext1.place(x=260, y=35, width=250, height=20)

def emailcodeopen2():
    global emailframe
    global emcodetroll
    global emcodeactual
    emailframe.openemailframe = tk.Frame(emailframe)
    emailframe.openemailframe.place(x=0, y=0, width=600, height=370)
    backbtn = tk.Button(emailframe.openemailframe, text="X", fg=THEME_FG, bg="#bebebe", command=emailframe.openemailframe.destroy)
    backbtn.place(x=10, y=10, width=30, height=30)
    pfpimgpath = os.path.join(BASE_DIR, "assets", "images", "tankhubpfp.png")
    emailframe.pfpimage_img = ImageTk.PhotoImage(Image.open(pfpimgpath).resize((50, 50)))
    pfpimage1 = tk.Label(emailframe.openemailframe, image=emailframe.pfpimage_img)
    pfpimage1.place(x=60, y=20, width=50, height=50)
    nametext1 = tk.Label(emailframe.openemailframe, text="TankHub", fg=THEME_FG, bg=THEME_BG)
    nametext1.place(x=120, y=25, width=50, height=20)
    totext1 = tk.Label(emailframe.openemailframe, text="to me", fg=THEME_FG, bg=THEME_BG)
    totext1.place(x=120, y=50, width=40, height=20)
    hellotext1 = tk.Label(emailframe.openemailframe, text="Hello, ", fg=THEME_FG, bg=THEME_BG)
    hellotext1.place(x=100, y=80, width=40, height=20)
    emailcontent1 = tk.Label(emailframe.openemailframe, text=f"This is your One-Time Password for logging into TankHub.\n{emcodetroll}\nDo not tell anyone this code. TankHub staff will never ask for this code.",wraplength=390, fg=THEME_FG, bg=THEME_BG, justify="left")
    emailcontent1.place(x=100, y=100, width=390, height=70)
    pfpimage2 = tk.Label(emailframe.openemailframe, image=emailframe.pfpimage_img)
    pfpimage2.place(x=60, y=185, width=50, height=50)
    nametext2 = tk.Label(emailframe.openemailframe, text="TankHub", fg=THEME_FG, bg=THEME_BG)
    nametext2.place(x=120, y=190, width=50, height=20)
    totext2 = tk.Label(emailframe.openemailframe, text="to me", fg=THEME_FG, bg=THEME_BG)
    totext2.place(x=120, y=215, width=40, height=20)
    hellotext2 = tk.Label(emailframe.openemailframe, text="Hello, ", fg=THEME_FG, bg=THEME_BG)
    hellotext2.place(x=100, y=250, width=40, height=20)
    emailcontent2 = tk.Label(emailframe.openemailframe, text=f"This is your One-Time Password for logging into TankHub.\n{emcodeactual}\nDo not tell anyone this code. TankHub staff will never ask for this code.",wraplength=390, fg=THEME_FG, bg=THEME_BG, justify="left")
    emailcontent2.place(x=100, y=280, width=390, height=70)
    subjecttext2 = tk.Label(emailframe.openemailframe, text="One-Time Password", fg=THEME_FG, bg=THEME_BG)
    subjecttext2.place(x=200, y=200, width=210, height=20)


def emailcodeopen1():
    global emailframe
    global emcodetroll
    emailframe.openemailframe = tk.Frame(emailframe)
    emailframe.openemailframe.place(x=0, y=0, width=600, height=370)
    backbtn = tk.Button(emailframe.openemailframe, text="X", fg=THEME_FG, bg="#bebebe", command=emailframe.openemailframe.destroy)
    backbtn.place(x=10, y=10, width=30, height=30)
    pfpimgpath = os.path.join(BASE_DIR, "assets", "images", "tankhubpfp.png")
    emailframe.pfpimage_img = ImageTk.PhotoImage(Image.open(pfpimgpath).resize((50, 50)))
    pfpimage1 = tk.Label(emailframe.openemailframe, image=emailframe.pfpimage_img)
    pfpimage1.place(x=60, y=20, width=50, height=50)
    nametext1 = tk.Label(emailframe.openemailframe, text="TankHub", fg=THEME_FG, bg=THEME_BG)
    nametext1.place(x=120, y=25, width=50, height=20)
    totext1 = tk.Label(emailframe.openemailframe, text="to me", fg=THEME_FG, bg=THEME_BG)
    totext1.place(x=120, y=50, width=40, height=20)
    hellotext1 = tk.Label(emailframe.openemailframe, text="Hello, ", fg=THEME_FG, bg=THEME_BG)
    hellotext1.place(x=100, y=80, width=40, height=20)
    emailcontent1 = tk.Label(emailframe.openemailframe, text=f"This is your One-Time Password for logging into TankHub.\n{emcodetroll}\nDo not tell anyone this code. TankHub staff will never ask for this code.",wraplength=390, fg=THEME_FG, bg=THEME_BG, justify="left")
    emailcontent1.place(x=100, y=100, width=390, height=70)
    subjecttext1 = tk.Label(emailframe.openemailframe, text="One-Time Password", fg=THEME_FG, bg=THEME_BG)
    subjecttext1.place(x=200, y=35, width=210, height=20)

def emailcode3():
    global emailframe
    for widget in emailframe.winfo_children():
        widget.destroy()
    profilebtnpath = os.path.join(BASE_DIR, "assets", "images", "profile.png")
    emailframe.profilebtn_img = ImageTk.PhotoImage(Image.open(profilebtnpath).resize((30,30)))
    emailframe.profilebutton = tk.Button(emailframe, image=emailframe.profilebtn_img, command=profilebutton)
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
    emailframe.emailinboxframe.email1btn = tk.Button(emailframe.emailinboxframe, text=" Nagareboshi Express [Parcel #860462748710]Out for delivery - Dear cu", fg=THEME_FG, bg="#bebebe", command=email1open)
    emailframe.emailinboxframe.email1btn.place(x=0, y=30, width=460, height=40)
    emailframe.emailinboxframe.email2btn = tk.Button(emailframe.emailinboxframe, text=" OnlyTanks   [Order #539201539]Order succeeded - Dear customer, Your", fg=THEME_FG, bg="#bebebe", command=email2open)
    emailframe.emailinboxframe.email2btn.place(x=0, y=70, width=460, height=40)
    emailframe.emailinboxframe.email3btn = tk.Button(emailframe.emailinboxframe, text=" Bank of Azusawa    Unpaid loans - Dear customer, You have not paid you", fg=THEME_FG, bg="#bebebe", command=email3open)
    emailframe.emailinboxframe.email3btn.place(x=0, y=110, width=460, height=40)
    emailframe.emailinboxframe.email4btn = tk.Button(emailframe.emailinboxframe, text=" IRS     [IRS]Unpaid Taxes - Dear Sir/Madam, Your taxes have not been ", fg=THEME_FG, bg="#bebebe", command=email4open)
    emailframe.emailinboxframe.email4btn.place(x=0, y=150, width=460, height=40)
    emailframe.emailinboxframe.email5btn = tk.Button(emailframe.emailinboxframe, text=" Ah Beng    WOI - WHERE IS MY MONEY?!?!?! I WILL SEND SOMEONE", fg=THEME_FG, bg="#bebebe", command=email5open)
    emailframe.emailinboxframe.email5btn.place(x=0, y=190, width=460, height=40)
    emailframe.emailinboxframe.email6btn = tk.Button(emailframe.emailinboxframe, text=" Someone    Something happened - Open to find out more - What the dog", fg=THEME_FG, bg="#bebebe", command=email6open)
    emailframe.emailinboxframe.email6btn.place(x=0, y=230, width=460, height=40)
    emailframe.emailspamframe = tk.Frame(emailframe, bg="#929292")
    emailframe.emailspamframe.place(x=140, y=50, width=460, height=320)
    emailframe.emailspamframe.spamtext = tk.Label(emailframe.emailspamframe, text="Spam", fg=THEME_FG, bg="#929292")
    emailframe.emailspamframe.spamtext.place(x=0, y=0, width=40, height=30)
    emailframe.emailspamframe.email7btn = tk.Button(emailframe.emailspamframe, text=" Ah Seng    Some stuff - Eyyy sup bro, I heard Ah Beng was causing som", fg=THEME_FG, bg="#bebebe", command=email7open)
    emailframe.emailspamframe.email7btn.place(x=0, y=30, width=460, height=40)
    emailframe.emailspamframe.email8btn = tk.Button(emailframe.emailspamframe, text=" Sidewinder    HOT SINGLE AIM-9'S Looking for heat signatures In your a", fg=THEME_FG, bg="#bebebe", command=email8open)
    emailframe.emailspamframe.email8btn.place(x=0, y=70, width=460, height=40)
    emailframe.emailspamframe.email9btn = tk.Button(emailframe.emailspamframe, text=" Waredot    Urgent security alert - Ello your computer has vairus plz call u", fg=THEME_FG, bg="#bebebe", command=email9open)
    emailframe.emailspamframe.email9btn.place(x=0, y=110, width=460, height=40)
    emailframe.emailtrashframe = tk.Frame(emailframe, bg="#929292")
    emailframe.emailtrashframe.place(x=140, y=50, width=460, height=320)
    emailframe.emailtrashframe.trashtext = tk.Label(emailframe.emailtrashframe, text="Trash", fg=THEME_FG, bg="#929292")
    emailframe.emailtrashframe.trashtext.place(x=0, y=0, width=40, height=30)
    emailframe.emailtrashframe.email10btn = tk.Button(emailframe.emailtrashframe, text=" Joshy    blergh - Ey bruv do you fancy a cup of teaghfotuuyrnlvbizchg;oigk", fg=THEME_FG, bg="#bebebe", command=email10open)
    emailframe.emailtrashframe.email10btn.place(x=0, y=30, width=460, height=40)
    emailframe.emailinboxframe.tkraise()

def emailcode2():
    global emailframe
    global emcodeactual
    emcodeactual = generate.code()
    if emailframe.wheretosend == "inbox":
        for widget in emailframe.emailinboxframe.winfo_children():
            widget.destroy()
        emailframe.emailinboxframe.inboxtext = tk.Label(emailframe.emailinboxframe, text="Inbox", fg=THEME_FG, bg="#929292")
        emailframe.emailinboxframe.inboxtext.place(x=0, y=0, width=40, height=30)
        emailframe.emailinboxframe.emailcodebtn = tk.Button(emailframe.emailinboxframe, text=" TankHub    One-Time Password - Hello, Here is your One-Time Password", fg=THEME_FG, bg="#bebebe", command=emailcodeopen2)
        emailframe.emailinboxframe.emailcodebtn.place(x=0, y=30, width=460, height=40)
        emailframe.emailinboxframe.email1btn = tk.Button(emailframe.emailinboxframe, text=" Nagareboshi Express    [Parcel #860462748710]Out for delivery - Dear", fg=THEME_FG, bg="#bebebe", command=email1open)
        emailframe.emailinboxframe.email1btn.place(x=0, y=70, width=460, height=40)
        emailframe.emailinboxframe.email2btn = tk.Button(emailframe.emailinboxframe, text=" OnlyTanks   [Order #539201539]Order succeeded - Dear customer, Your", fg=THEME_FG, bg="#bebebe", command=email2open)
        emailframe.emailinboxframe.email2btn.place(x=0, y=110, width=460, height=40)
        emailframe.emailinboxframe.email3btn = tk.Button(emailframe.emailinboxframe, text=" Bank of Azusawa    Unpaid loans - Dear customer, You have not paid you", fg=THEME_FG, bg="#bebebe", command=email3open)
        emailframe.emailinboxframe.email3btn.place(x=0, y=150, width=460, height=40)
        emailframe.emailinboxframe.email4btn = tk.Button(emailframe.emailinboxframe, text=" IRS     [IRS]Unpaid Taxes - Dear Sir/Madam, Your taxes have not been ", fg=THEME_FG, bg="#bebebe", command=email4open)
        emailframe.emailinboxframe.email4btn.place(x=0, y=190, width=460, height=40)
        emailframe.emailinboxframe.email5btn = tk.Button(emailframe.emailinboxframe, text=" Ah Beng    WOI - WHERE IS MY MONEY?!?!?! I WILL SEND SOMEONE", fg=THEME_FG, bg="#bebebe", command=email5open)
        emailframe.emailinboxframe.email5btn.place(x=0, y=230, width=460, height=40)
        emailframe.emailinboxframe.email6btn = tk.Button(emailframe.emailinboxframe, text=" Someone    Something happened - Open to find out more - What the dog", fg=THEME_FG, bg="#bebebe", command=email6open)
        emailframe.emailinboxframe.email6btn.place(x=0, y=270, width=460, height=40)
    elif emailframe.wheretosend == "spam":
        for widget in emailframe.emailspamframe.winfo_children():
            widget.destroy()
            emailframe.emailspamframe.spamtext = tk.Label(emailframe.emailspamframe, text="Spam", fg=THEME_FG, bg="#929292")
        emailframe.emailspamframe.spamtext.place(x=0, y=0, width=40, height=30)
        emailframe.emailspamframe.emailcodebtn = tk.Button(emailframe.emailspamframe, text=" TankHub    One-Time Password - Hello, Here is your One-Time Password", fg=THEME_FG, bg="#bebebe", command=emailcodeopen2)
        emailframe.emailspamframe.emailcodebtn.place(x=0, y=30, width=460, height=40)
        emailframe.emailspamframe.email7btn = tk.Button(emailframe.emailspamframe, text=" Ah Seng    Some stuff - Eyyy sup bro, I heard Ah Beng was causing som", fg=THEME_FG, bg="#bebebe", command=email7open)
        emailframe.emailspamframe.email7btn.place(x=0, y=70, width=460, height=40)
        emailframe.emailspamframe.email8btn = tk.Button(emailframe.emailspamframe, text=" Sidewinder    HOT SINGLE AIM-9'S Looking for heat signatures In your a", fg=THEME_FG, bg="#bebebe", command=email8open)
        emailframe.emailspamframe.email8btn.place(x=0, y=110, width=460, height=40)
        emailframe.emailspamframe.email9btn = tk.Button(emailframe.emailspamframe, text=" Waredot    Urgent security alert - Ello your computer has vairus plz call u", fg=THEME_FG, bg="#bebebe", command=email9open)
        emailframe.emailspamframe.email9btn.place(x=0, y=150, width=460, height=40)
    elif emailframe.wheretosend == "trash":
        for widget in emailframe.emailtrashframe.winfo_children():
            widget.destroy()
        emailframe.emailtrashframe.trashtext = tk.Label(emailframe.emailtrashframe, text="Trash", fg=THEME_FG, bg="#929292")
        emailframe.emailtrashframe.trashtext.place(x=0, y=0, width=40, height=30)
        emailframe.emailtrashframe.emailcodebtn = tk.Button(emailframe.emailtrashframe, text=" TankHub    One-Time Password - Hello, Here is your One-Time Password", fg=THEME_FG, bg="#bebebe", command=emailcodeopen2)
        emailframe.emailtrashframe.emailcodebtn.place(x=0, y=30, width=460, height=40)
        emailframe.emailtrashframe.email10btn = tk.Button(emailframe.emailtrashframe, text=" Joshy    blergh - Ey bruv do you fancy a cup of teaghfotuuyrnlvbizchg;oigk", fg=THEME_FG, bg="#bebebe", command=email10open)
        emailframe.emailtrashframe.email10btn.place(x=0, y=70, width=460, height=40)
    
def emailcode1():
    global emailframe
    global emcodetroll
    emailframe.wheretosend = ''.join(random.choices(["inbox", "spam", "trash"]))
    emcodetroll = generate.code()
    if emailframe.wheretosend == "inbox":
        for widget in emailframe.emailinboxframe.winfo_children():
            widget.destroy()
        emailframe.emailinboxframe.inboxtext = tk.Label(emailframe.emailinboxframe, text="Inbox", fg=THEME_FG, bg="#929292")
        emailframe.emailinboxframe.inboxtext.place(x=0, y=0, width=40, height=30)
        emailframe.emailinboxframe.emailcodebtn = tk.Button(emailframe.emailinboxframe, text=" TankHub    One-Time Password - Hello, Here is your One-Time Password", fg=THEME_FG, bg="#bebebe", command=emailcodeopen1)
        emailframe.emailinboxframe.emailcodebtn.place(x=0, y=30, width=460, height=40)
        emailframe.emailinboxframe.email1btn = tk.Button(emailframe.emailinboxframe, text=" Nagareboshi Express    [Parcel #860462748710]Out for delivery - Dear", fg=THEME_FG, bg="#bebebe", command=email1open)
        emailframe.emailinboxframe.email1btn.place(x=0, y=70, width=460, height=40)
        emailframe.emailinboxframe.email2btn = tk.Button(emailframe.emailinboxframe, text=" OnlyTanks   [Order #539201539]Order succeeded - Dear customer, Your", fg=THEME_FG, bg="#bebebe", command=email2open)
        emailframe.emailinboxframe.email2btn.place(x=0, y=110, width=460, height=40)
        emailframe.emailinboxframe.email3btn = tk.Button(emailframe.emailinboxframe, text=" Bank of Azusawa    Unpaid loans - Dear customer, You have not paid you", fg=THEME_FG, bg="#bebebe", command=email3open)
        emailframe.emailinboxframe.email3btn.place(x=0, y=150, width=460, height=40)
        emailframe.emailinboxframe.email4btn = tk.Button(emailframe.emailinboxframe, text=" IRS     [IRS]Unpaid Taxes - Dear Sir/Madam, Your taxes have not been ", fg=THEME_FG, bg="#bebebe", command=email4open)
        emailframe.emailinboxframe.email4btn.place(x=0, y=190, width=460, height=40)
        emailframe.emailinboxframe.email5btn = tk.Button(emailframe.emailinboxframe, text=" Ah Beng    WOI - WHERE IS MY MONEY?!?!?! I WILL SEND SOMEONE", fg=THEME_FG, bg="#bebebe", command=email5open)
        emailframe.emailinboxframe.email5btn.place(x=0, y=230, width=460, height=40)
        emailframe.emailinboxframe.email6btn = tk.Button(emailframe.emailinboxframe, text=" Someone    Something happened - Open to find out more - What the dog", fg=THEME_FG, bg="#bebebe", command=email6open)
        emailframe.emailinboxframe.email6btn.place(x=0, y=270, width=460, height=40)
    elif emailframe.wheretosend == "spam":
        for widget in emailframe.emailspamframe.winfo_children():
            widget.destroy()
            emailframe.emailspamframe.spamtext = tk.Label(emailframe.emailspamframe, text="Spam", fg=THEME_FG, bg="#929292")
        emailframe.emailspamframe.spamtext.place(x=0, y=0, width=40, height=30)
        emailframe.emailspamframe.emailcodebtn = tk.Button(emailframe.emailspamframe, text=" TankHub    One-Time Password - Hello, Here is your One-Time Password", fg=THEME_FG, bg="#bebebe", command=emailcodeopen1)
        emailframe.emailspamframe.emailcodebtn.place(x=0, y=30, width=460, height=40)
        emailframe.emailspamframe.email7btn = tk.Button(emailframe.emailspamframe, text=" Ah Seng    Some stuff - Eyyy sup bro, I heard Ah Beng was causing som", fg=THEME_FG, bg="#bebebe", command=email7open)
        emailframe.emailspamframe.email7btn.place(x=0, y=70, width=460, height=40)
        emailframe.emailspamframe.email8btn = tk.Button(emailframe.emailspamframe, text=" Sidewinder    HOT SINGLE AIM-9'S Looking for heat signatures In your a", fg=THEME_FG, bg="#bebebe", command=email8open)
        emailframe.emailspamframe.email8btn.place(x=0, y=110, width=460, height=40)
        emailframe.emailspamframe.email9btn = tk.Button(emailframe.emailspamframe, text=" Waredot    Urgent security alert - Ello your computer has vairus plz call u", fg=THEME_FG, bg="#bebebe", command=email9open)
        emailframe.emailspamframe.email9btn.place(x=0, y=150, width=460, height=40)
    elif emailframe.wheretosend == "trash":
        for widget in emailframe.emailtrashframe.winfo_children():
            widget.destroy()
        emailframe.emailtrashframe.trashtext = tk.Label(emailframe.emailtrashframe, text="Trash", fg=THEME_FG, bg="#929292")
        emailframe.emailtrashframe.trashtext.place(x=0, y=0, width=40, height=30)
        emailframe.emailtrashframe.emailcodebtn = tk.Button(emailframe.emailtrashframe, text=" TankHub    One-Time Password - Hello, Here is your One-Time Password", fg=THEME_FG, bg="#bebebe", command=emailcodeopen1)
        emailframe.emailtrashframe.emailcodebtn.place(x=0, y=30, width=460, height=40)
        emailframe.emailtrashframe.email10btn = tk.Button(emailframe.emailtrashframe, text=" Joshy    blergh - Ey bruv do you fancy a cup of teaghfotuuyrnlvbizchg;oigk", fg=THEME_FG, bg="#bebebe", command=email10open)
        emailframe.emailtrashframe.email10btn.place(x=0, y=70, width=460, height=40)
    root.after(10000, emailcode2)

def profilebutton():
    global profileopen
    global emailframe
    if profileopen == False:
        profileopen = True
        emailframe.profileframe = tk.Frame(emailframe)
        emailframe.profileframe.place(x=420, y=50, width=180, height=170)
        profilepath = os.path.join(BASE_DIR, "assets", "images", "profile.png")
        emailframe.profileframe.profile_img = ImageTk.PhotoImage(Image.open(profilepath).resize((90, 90)))
        profile = tk.Label(emailframe.profileframe, image=emailframe.profileframe.profile_img)
        profile.place(x=45, y=10, width=90, height=90)
        nametext = tk.Label(emailframe.profileframe, text="Josh Haboosh")
        nametext.place(x=45, y=100, width=90, height=20)
        emailtext = tk.Label(emailframe.profileframe, text="joshhaboosh@kgoomail.com", font=("Helvetica", 8))
        emailtext.place(x=20, y=120, width=140, height=20)
    else:
        profileopen = False
        emailframe.profileframe.destroy()

def check4faagain():
    global accountframe
    global authcode
    code = accountframe.enterauthcode.get()
    accountframe.wrongtext.destroy()
    if code != authcode:
        accountframe.wrongtext = tk.Label(accountframe, text="Invalid code, please try again", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.wrongtext.place(x=150, y=201, width=150, height=16)
    elif code == authcode:
        for widget in accountframe.winfo_children():
            widget.destroy()
        stopspeedrun()

def account29():
    global accountframe
    global enterintoauth
    enterintoauth = generate.code()
    for widget in accountframe.winfo_children():
        widget.destroy()
    accountframe.sometext = tk.Label(accountframe, text="Four-Factor Authentication (4FA)", font=("Helvetica", 14, "bold"), fg=THEME_FG, bg=THEME_BG)
    accountframe.sometext.place(x=140, y=50, width=320, height=30)
    accountframe.somemoretext = tk.Label(accountframe, text="Enter the code from authenticator app:", fg=THEME_FG, bg=THEME_BG)
    accountframe.somemoretext.place(x=175, y=90, width=250, height=30)
    accountframe.enterauthcode = tk.Entry(accountframe)
    accountframe.enterauthcode.place(x=250, y=130, width=100, height=30)
    accountframe.nextbtn = tk.Button(accountframe, text="Next", fg=THEME_FG, bg=THEME_ACCENT, command=check4faagain)
    accountframe.nextbtn.place(x=255, y=330, width=90, height=30)
    accountframe.wrongtext = tk.Label(accountframe)

def check3faagainagain():
    global accountframe
    global mgcode2actual
    number = accountframe.numberentry.get()
    code = accountframe.codeentry.get()
    accountframe.wrongtext.destroy()
    if number != phonenumber:
        accountframe.wrongtext = tk.Label(accountframe, text="Please enter a valid phone number!", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.wrongtext.place(x=150, y=201, width=160, height=16)
    elif code != mgcode2actual:
        accountframe.wrongtext = tk.Label(accountframe, text="Invalid code, please try again", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.wrongtext.place(x=150, y=201, width=150, height=16)
    elif code == mgcode2actual:
        account29()

def captchacheck12():
    global accountframe
    checked = accountframe.captchaframe.checkthing.get()
    accountframe.captchaframe.wrongtext.destroy()
    if checked == 0:
        accountframe.captchaframe.wrongtext = tk.Label(accountframe.captchaframe, text="Please check this box", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.captchaframe.wrongtext.place(x=100, y=30, width=80, height=16)
    elif accountframe.numberentry.get() == phonenumber:
        accountframe.successtext = tk.Label(accountframe, text="Code has been sent to the phone number provided via SMS.", font=("Helvetica", 6, "italic"), fg="#2cbc00")
        accountframe.successtext.place(x=150, y=201, width=300, height=16)
        root.after(5000, accountframe.successtext.destroy)
        messagecode5()
        account27andahalf()
    else:
        account27andahalf()

def mgcaptcha6():
    global accountframe
    accountframe.captchaframe = tk.Frame(accountframe)
    accountframe.captchaframe.place(x=150, y=210, width=280, height=90)
    accountframe.captchaframe.checkthing = tk.IntVar()
    accountframe.captchaframe.check = tk.Checkbutton(accountframe.captchaframe, text="I am not a robot", variable=accountframe.captchaframe.checkthing, fg=THEME_FG, bg=THEME_BG)
    accountframe.captchaframe.check.place(x=80, y=10, width=120, height=20)
    accountframe.captchaframe.cfmbtn = tk.Button(accountframe.captchaframe, text="Confirm", fg=THEME_FG, bg=THEME_ACCENT, command=captchacheck12)

def account28andahalf(seconds=30):
    global accountframe
    accountframe.codebtnmg.config(state="disabled")
    if seconds > 0:
        accountframe.codebtnmg.config(text=f'Resend ({seconds})')
        root.after(1000, account28andahalf, seconds - 1)
    else:
        accountframe.codebtnmg.config(state="normal", text="Resend", command=mgcaptcha6)

def account28andaquarter():
    global accountframe
    accountframe.captchaframe.destroy()
    accountframe.successtext = tk.Label(accountframe, text="Code has been sent to the phone number provided via SMS.", font=("Helvetica", 6, "italic"), fg="#2cbc00")
    accountframe.successtext.place(x=150, y=201, width=290, height=16)
    root.after(5000, accountframe.successtext.destroy)
    account28andahalf()

def account27andthreequarters(seconds=30):
    global accountframe
    accountframe.codebtnmg.config(state="disabled")
    if seconds > 0:
        accountframe.codebtnmg.config(text=f'Resend ({seconds})')
        root.after(1000, account27andthreequarters, seconds - 1)
    else:
        accountframe.codebtnmg.config(state="normal", text="Resend", command=mgcaptcha3)

def account27andahalf():
    global accountframe
    accountframe.captchaframe.destroy()
    accountframe.successtext = tk.Label(accountframe, text="Code has been sent to the phone number provided via SMS.", font=("Helvetica", 6, "italic"), fg="#2cbc00")
    accountframe.successtext.place(x=150, y=201, width=290, height=16)
    root.after(5000, accountframe.successtext.destroy)
    account27andthreequarters()

def captchacheck11():
    global accountframe
    checked = accountframe.captchaframe.checkthing.get()
    accountframe.captchaframe.wrongtext.destroy()
    if checked == 0:
        accountframe.captchaframe.wrongtext = tk.Label(accountframe.captchaframe, text="Please check this box", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.captchaframe.wrongtext.place(x=100, y=30, width=80, height=16)
    elif accountframe.numberentry.get() == phonenumber:
        account28andaquarter()
    else:
        account27andahalf()

def mgcaptcha5():
    global accountframe
    accountframe.captchaframe = tk.Frame(accountframe)
    accountframe.captchaframe.place(x=150, y=210, width=280, height=90)
    accountframe.captchaframe.checkthing = tk.IntVar()
    accountframe.captchaframe.check = tk.Checkbutton(accountframe.captchaframe, text="I am not a robot", variable=accountframe.captchaframe.checkthing, fg=THEME_FG, bg=THEME_BG)
    accountframe.captchaframe.check.place(x=80, y=10, width=120, height=20)
    accountframe.captchaframe.cfmbtn = tk.Button(accountframe.captchaframe, text="Confirm", fg=THEME_FG, bg=THEME_ACCENT, command=captchacheck11)
    accountframe.captchaframe.cfmbtn.place(x=90, y=50, width=100, height=30)
    accountframe.captchaframe.wrongtext = tk.Label(accountframe)

def account26():
    global accountframe
    for widget in accountframe.winfo_children():
        widget.destroy()
    accountframe.sometext = tk.Label(accountframe, text="Three-Factor Authentication (3FA)", font=("Helvetica", 14, "bold"))
    accountframe.sometext.place(x=135, y=110, width=310, height=30)
    accountframe.numbertext = tk.Label(accountframe, text="Phone Number", fg=THEME_FG, bg=THEME_BG)
    accountframe.numbertext.place(x=150, y=140, width=90, height=30)
    accountframe.codetext = tk.Label(accountframe, text="Code", fg=THEME_FG, bg=THEME_BG)
    accountframe.codetext.place(x=150, y=170, width=40, height=30)
    accountframe.numberentry = tk.Entry(accountframe)
    accountframe.numberentry.place(x=240, y=140, width=190, height=30)
    accountframe.codeentry = tk.Entry(accountframe)
    accountframe.codeentry.place(x=190, y=170, width=160, height=30)
    accountframe.codebtnmg = tk.Button(accountframe, text="Get code", fg=THEME_FG, bg=THEME_BG, command=mgcaptcha3)
    accountframe.codebtnmg.place(x=350, y=170, width=80, height=30)
    accountframe.nextbtn = tk.Button(accountframe, text="Next", fg=THEME_FG, bg=THEME_ACCENT, command=check3faagainagain)
    accountframe.nextbtn.place(x=255, y=330, width=90, height=30)
    accountframe.wrongtext = tk.Label(accountframe)

def check2faagainagain():
    global accountframe
    global emcodeactual
    email = accountframe.emailentry.get()
    code = accountframe.codeentry.get()
    accountframe.wrongtext.destroy()
    if email != "joshhaboosh@kgoomail.com":
        accountframe.wrongtext = tk.Label(accountframe, text="Please enter a valid email!", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.wrongtext.place(x=150, y=201, width=150, height=16)
    elif code != emcodeactual:
        accountframe.wrongtext = tk.Label(accountframe, text="Invalid code, please try again", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.wrongtext.place(x=150, y=201, width=150, height=16)
    elif code == emcodeactual:
        account26()
        
def captchacheck10():
    global accountframe
    checked = accountframe.captchaframe.checkthing.get()
    accountframe.captchaframe.wrongtext.destroy()
    if checked == 0:
        accountframe.captchaframe.wrongtext = tk.Label(accountframe.captchaframe, text="Please check this box", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.captchaframe.wrongtext.place(x=100, y=30, width=80, height=16)
    elif accountframe.emailentry.get() == "joshhaboosh@kgoomail.com":
        emailcode1()
        account24andahalf()
    else:
        account24andahalf()

def emcaptcha6():
    global accountframe
    accountframe.captchaframe = tk.Frame(accountframe)
    accountframe.captchaframe.place(x=150, y=210, width=280, height=90)
    accountframe.captchaframe.checkthing = tk.IntVar()
    accountframe.captchaframe.check = tk.Checkbutton(accountframe.captchaframe, text="I am not a robot", variable=accountframe.captchaframe.checkthing, fg=THEME_FG, bg=THEME_BG)
    accountframe.captchaframe.check.place(x=80, y=10, width=120, height=20)
    accountframe.captchaframe.cfmbtn = tk.Button(accountframe.captchaframe, text="Confirm", fg=THEME_FG, bg=THEME_ACCENT, command=captchacheck10)
    accountframe.captchaframe.cfmbtn.place(x=90, y=50, width=100, height=30)
    accountframe.captchaframe.wrongtext = tk.Label(accountframe.captchaframe)

def account25andahalf(seconds=30):
    global accountframe
    accountframe.codebtn.config(state="disabled")
    if seconds > 0:
        accountframe.codebtn.config(text=f'Resend ({seconds})')
        root.after(1000, account25andahalf, seconds - 1)
    else:
        accountframe.codebtn.config(state="normal", text="Resend", command=emcaptcha6)

def account25andaquarter():
    global accountframe
    accountframe.captchaframe.destroy()
    accountframe.successtext = tk.Label(accountframe, text="Code has been sent, please check your spam and trash folders as well.", font=("Helvetica", 6, "italic"), fg="#2cbc00")
    accountframe.successtext.place(x=150, y=201, width=300, height=16)
    root.after(5000, accountframe.successtext.destroy)
    account25andahalf()

def account24andthreequarters(seconds=30):
    global accountframe
    accountframe.codebtn.config(state="disabled")
    if seconds > 0:
        accountframe.codebtn.config(text=f'Resend ({seconds})')
        root.after(1000, account24andthreequarters, seconds - 1)
    else:
        accountframe.codebtn.config(state="normal", text="Resend", command=emcaptcha3)

def account24andahalf():
    global accountframe
    accountframe.captchaframe.destroy()
    accountframe.successtext = tk.Label(accountframe, text="Code has been sent, please check your spam and trash folders as well.", font=("Helvetica", 6, "italic"), fg="#2cbc00")
    accountframe.successtext.place(x=150, y=201, width=300, height=16)
    root.after(5000, accountframe.successtext.destroy)
    account24andthreequarters()

def captchacheck9():
    global accountframe
    checked = accountframe.captchaframe.checkthing.get()
    accountframe.captchaframe.wrongtext.destroy()
    if checked == 0:
        accountframe.captchaframe.wrongtext = tk.Label(accountframe.captchaframe, text="Please check this box", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.captchaframe.wrongtext.place(x=100, y=30, width=80, height=16)
    elif accountframe.emailentry.get() == "joshhaboosh@kgoomail.com":
        emailcode3()
        account25andaquarter()
    else:
        account24andahalf()

def emcaptcha5():
    global accountframe
    accountframe.captchaframe = tk.Frame(accountframe)
    accountframe.captchaframe.place(x=150, y=210, width=280, height=90)
    accountframe.captchaframe.checkthing = tk.IntVar()
    accountframe.captchaframe.check = tk.Checkbutton(accountframe.captchaframe, text="I am not a robot", variable=accountframe.captchaframe.checkthing, fg=THEME_FG, bg=THEME_BG)
    accountframe.captchaframe.check.place(x=80, y=10, width=120, height=20)
    accountframe.captchaframe.cfmbtn = tk.Button(accountframe.captchaframe, text="Confirm", fg=THEME_FG, bg=THEME_ACCENT, command=captchacheck9)
    accountframe.captchaframe.cfmbtn.place(x=90, y=50, width=100, height=30)
    accountframe.captchaframe.wrongtext = tk.Label(accountframe.captchaframe)

def account24():
    global accountframe
    global accountframe
    for widget in accountframe.winfo_children():
        widget.destroy()
    accountframe.sometext = tk.Label(accountframe, text="Two-Factor Authentication (2FA)", font=("Helvetica", 14, "bold"))
    accountframe.sometext.place(x=140, y=110, width=300, height=30)
    accountframe.emailtext = tk.Label(accountframe, text="Email", fg=THEME_FG, bg=THEME_BG)
    accountframe.emailtext.place(x=150, y=140, width=40, height=30)
    accountframe.codetext = tk.Label(accountframe, text="Code", fg=THEME_FG, bg=THEME_BG)
    accountframe.codetext.place(x=150, y=170, width=40, height=30)
    accountframe.emailentry = tk.Entry(accountframe)
    accountframe.emailentry.place(x=190, y=140, width=240, height=30)
    accountframe.codeentry = tk.Entry(accountframe)
    accountframe.codeentry.place(x=190, y=170, width=160, height=30)
    accountframe.codebtn = tk.Button(accountframe, text="Get code", fg=THEME_FG, bg=THEME_ACCENT, command=emcaptcha5)
    accountframe.codebtn.place(x=350, y=170, width=80, height=30)
    accountframe.nextbtn = tk.Button(accountframe, text="Next", fg=THEME_FG, bg=THEME_ACCENT, command=check2faagainagain)
    accountframe.nextbtn.place(x=255, y=330, width=90, height=30)
    accountframe.wrongtext = tk.Label(accountframe)

def checkpasswordlogin():
    global accountframe
    global username
    global passwordactual
    un = accountframe.usernameentry.get()
    pw = accountframe.passwordentry.get()
    accountframe.wrongtext.destroy()
    if un != username or pw != passwordactual:
        accountframe.wrongtext = tk.Label(accountframe, text="Incorrect username or passowrd", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.wrongtext.place(x=220, y=217, width=150, height=16)
    else:
        account24()

def account23():
    global accountframe
    for widget in accountframe.winfo_children():
        widget.destroy()
    thlogopath = os.path.join(BASE_DIR, "assets", "images", "tankhublogo.png")
    accountframe.thlogo_img = ImageTk.PhotoImage(Image.open(thlogopath).resize((160, 60)))
    thlogo = tk.Label(accountframe, image=accountframe.thlogo_img)
    thlogo.place(x=220, y=30, width=160, height=60)
    sometext = tk.Label(accountframe, text="Log into your account", font=("Helvetica", 14, "bold"))
    sometext.place(x=205, y=100, width=200, height=30)
    usernamelabel = tk.Label(accountframe, text="Username*", font=("Helvetica", 6))
    usernamelabel.place(x=220, y=124, width=45, height=16)
    passwordlabel = tk.Label(accountframe, text="Password*", font=("Helvetica", 6))
    passwordlabel.place(x=220, y=170, width=43, height=16)
    accountframe.usernameentry = tk.Entry(accountframe)
    accountframe.usernameentry.place(x=220, y=140, width=160, height=30)
    accountframe.passwordentry = tk.Entry(accountframe, show="*")
    accountframe.passwordentry.place(x=220, y=186, width=160, height=30)
    accountframe.nextbtn = tk.Button(accountframe, text="Next", fg=THEME_FG, bg=THEME_ACCENT, command=checkpasswordlogin)
    accountframe.nextbtn.place(x=255, y=330, width=90, height=30)
    accountframe.wrongtext = tk.Label(accountframe)

def account22():
    global accountframe
    for widget in accountframe.winfo_children():
        widget.destroy()
    accountframe.sometext = tk.Label(accountframe, text="Password successfully changed!", font=("Helvetica", 14, "bold"), fg=THEME_FG, bg=THEME_BG)
    accountframe.sometext.place(x=140, y=50, width=320, height=30)
    accountframe.somemoretext = tk.Label(accountframe, text="Log in again to finish the process.", fg=THEME_FG, bg=THEME_BG)
    accountframe.somemoretext.place(x=175, y=90, width=250, height=30)
    accountframe.nextbtn = tk.Button(accountframe, text="Next", fg=THEME_FG, bg=THEME_BG, command=account23)
    accountframe.nextbtn.place(x=255, y=130, width=90, height=30)

def checkpasswordstrengthagain(password):
    global accountframe
    if len(password) < 8 or not any(char.isdigit() for char in password) or not any(char.isalpha() for char in password) or not any(char.isupper() for char in password) or not any(char.islower() for char in password) or not any(char in "!@#$%^&*()-_=+[{]}\\|;:'\",<.>/?`~" for char in password):
        accountframe.wrongtext.destroy()
        accountframe.wrongtext = tk.Label(accountframe, text="Password needs to include the following:\n- At least 8 characters\n- At least 1 number\n- At least 1 uppercase letter\n- At least 1 lowercase letter\n- At least 1 special character", font=("Helvetica", 6, "italic"), fg="#bb3e3e", justify="left")
        accountframe.wrongtext.place(x=220, y=261, width=140, height=55)
    else:
        account22()

def checknewpassword():
    global accountframe
    global passwordactual
    passwordactual = accountframe.passwordentry.get()
    cfmpassword = accountframe.cfmpasswordentry.get()
    accountframe.wrongtext.destroy()
    if passwordactual == "" or cfmpassword == "":
        accountframe.wrongtext = tk.Label(accountframe, text="Please fill in all required fields!", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.wrongtext.place(x=220, y=261, width=150, height=16)
    elif passwordactual != cfmpassword:
        accountframe.wrongtext = tk.Label(accountframe, text="Passwords do not match!", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.wrongtext.place(x=220, y=261, width=91, height=16)
    elif passwordactual == passwordtroll:
        accountframe.wrongtext = tk.Label(accountframe, text="Password cannot be the same as your previous passwords.", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.wrongtext.place(x=220, y=261, width=200, height=16)
    else:
        checkpasswordstrengthagain(passwordactual)

def account21():
    global accountframe
    accountframe = tk.Frame(main_frame)
    accountframe.place(x=0, y=30, width=600, height=370)
    thlogopath = os.path.join(BASE_DIR, "assets", "images", "tankhublogo.png")
    accountframe.thlogo_img = ImageTk.PhotoImage(Image.open(thlogopath).resize((160, 60)))
    thlogo = tk.Label(accountframe, image=accountframe.thlogo_img)
    thlogo.place(x=220, y=30, width=160, height=60)
    sometext = tk.Label(accountframe, text="Enter a new password", font=("Helvetica", 14, "bold"))
    sometext.place(x=210, y=90, width=180, height=30)
    passwordlabel = tk.Label(accountframe, text="Password*", font=("Helvetica", 6))
    passwordlabel.place(x=220, y=170, width=43, height=16)
    cfmpasswordlabel = tk.Label(accountframe, text="Confirm Password*", font=("Helvetica", 6))
    cfmpasswordlabel.place(x=220, y=216, width=70, height=16)
    accountframe.passwordentry = tk.Entry(accountframe, show="*")
    accountframe.passwordentry.place(x=220, y=186, width=160, height=30)
    accountframe.cfmpasswordentry = tk.Entry(accountframe, show="*")
    accountframe.cfmpasswordentry.place(x=220, y=232, width=160, height=30)
    accountframe.nextbtn = tk.Button(accountframe, text="Next", fg=THEME_FG, bg=THEME_ACCENT, command=checknewpassword)
    accountframe.nextbtn.place(x=255, y=330, width=90, height=30)
    accountframe.wrongtext = tk.Label(accountframe)

def check4fa():
    global accountframe
    global authcode
    code = accountframe.enterauthcode.get()
    accountframe.wrongtext.destroy()
    if code != authcode:
        accountframe.wrongtext = tk.Label(accountframe, text="Invalid code, please try again", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.wrongtext.place(x=150, y=201, width=150, height=16)
    elif code == authcode:
        for widget in accountframe.winfo_children():
            widget.destroy()
        account21()

def account20():
    global accountframe
    global enterintoauth
    enterintoauth = generate.code()
    for widget in accountframe.winfo_children():
        widget.destroy()
    accountframe.sometext = tk.Label(accountframe, text="Four-Factor Authentication (4FA)", font=("Helvetica", 14, "bold"), fg=THEME_FG, bg=THEME_BG)
    accountframe.sometext.place(x=140, y=50, width=320, height=30)
    accountframe.somemoretext = tk.Label(accountframe, text="Enter the code from authenticator app:", fg=THEME_FG, bg=THEME_BG)
    accountframe.somemoretext.place(x=175, y=90, width=250, height=30)
    accountframe.enterauthcode = tk.Entry(accountframe)
    accountframe.enterauthcode.place(x=250, y=130, width=100, height=30)
    accountframe.nextbtn = tk.Button(accountframe, text="Next", fg=THEME_FG, bg=THEME_ACCENT, command=check4fa)
    accountframe.nextbtn.place(x=255, y=330, width=90, height=30)
    accountframe.wrongtext = tk.Label(accountframe)

def check3faagain():
    global accountframe
    global mgcode2actual
    number = accountframe.numberentry.get()
    code = accountframe.codeentry.get()
    accountframe.wrongtext.destroy()
    if number != phonenumber:
        accountframe.wrongtext = tk.Label(accountframe, text="Please enter a valid phone number!", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.wrongtext.place(x=150, y=201, width=160, height=16)
    elif code != mgcode2actual:
        accountframe.wrongtext = tk.Label(accountframe, text="Invalid code, please try again", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.wrongtext.place(x=150, y=201, width=150, height=16)
    elif code == mgcode2actual:
        account20()

def captchacheck8():
    global accountframe
    checked = accountframe.captchaframe.checkthing.get()
    accountframe.captchaframe.wrongtext.destroy()
    if checked == 0:
        accountframe.captchaframe.wrongtext = tk.Label(accountframe.captchaframe, text="Please check this box", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.captchaframe.wrongtext.place(x=100, y=30, width=80, height=16)
    elif accountframe.numberentry.get() == phonenumber:
        accountframe.successtext = tk.Label(accountframe, text="Code has been sent to the phone number provided via SMS.", font=("Helvetica", 6, "italic"), fg="#2cbc00")
        accountframe.successtext.place(x=150, y=201, width=300, height=16)
        root.after(5000, accountframe.successtext.destroy)
        messagecode3()
        account18andahalf()
    else:
        account18andahalf()

def mgcaptcha4():
    global accountframe
    accountframe.captchaframe = tk.Frame(accountframe)
    accountframe.captchaframe.place(x=150, y=210, width=280, height=90)
    accountframe.captchaframe.checkthing = tk.IntVar()
    accountframe.captchaframe.check = tk.Checkbutton(accountframe.captchaframe, text="I am not a robot", variable=accountframe.captchaframe.checkthing, fg=THEME_FG, bg=THEME_BG)
    accountframe.captchaframe.check.place(x=80, y=10, width=120, height=20)
    accountframe.captchaframe.cfmbtn = tk.Button(accountframe.captchaframe, text="Confirm", fg=THEME_FG, bg=THEME_ACCENT, command=captchacheck8)
    accountframe.captchaframe.cfmbtn.place(x=90, y=50, width=100, height=30)
    accountframe.captchaframe.wrongtext = tk.Label(accountframe)

def account19andahalf(seconds=30):
    global accountframe
    accountframe.codebtnmg.config(state="disabled")
    if seconds > 0:
        accountframe.codebtnmg.config(text=f'Resend ({seconds})')
        root.after(1000, account19andahalf, seconds - 1)
    else:
        accountframe.codebtnmg.config(state="normal", text="Resend", command=mgcaptcha4)

def account19andaquarter():
    global accountframe
    accountframe.captchaframe.destroy()
    accountframe.successtext = tk.Label(accountframe, text="Code has been sent to the phone number provided via SMS.", font=("Helvetica", 6, "italic"), fg="#2cbc00")
    accountframe.successtext.place(x=150, y=201, width=290, height=16)
    root.after(5000, accountframe.successtext.destroy)
    account19andahalf()

def account18andthreequarters(seconds=30):
    global accountframe
    accountframe.codebtnmg.config(state="disabled")
    if seconds > 0:
        accountframe.codebtnmg.config(text=f'Resend ({seconds})')
        root.after(1000, account18andthreequarters, seconds - 1)
    else:
        accountframe.codebtnmg.config(state="normal", text="Resend", command=mgcaptcha3)

def account18andahalf():
    global accountframe
    accountframe.captchaframe.destroy()
    accountframe.successtext = tk.Label(accountframe, text="Code has been sent to the phone number provided via SMS.", font=("Helvetica", 6, "italic"), fg="#2cbc00")
    accountframe.successtext.place(x=150, y=201, width=290, height=16)
    root.after(5000, accountframe.successtext.destroy)
    account18andthreequarters()

def captchacheck7():
    global accountframe
    checked = accountframe.captchaframe.checkthing.get()
    accountframe.captchaframe.wrongtext.destroy()
    if checked == 0:
        accountframe.captchaframe.wrongtext = tk.Label(accountframe.captchaframe, text="Please check this box", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.captchaframe.wrongtext.place(x=100, y=30, width=80, height=16)
    elif accountframe.numberentry.get() == phonenumber:
        account19andaquarter()
    else:
        account18andahalf()

def mgcaptcha3():
    global accountframe
    accountframe.captchaframe = tk.Frame(accountframe)
    accountframe.captchaframe.place(x=150, y=210, width=280, height=90)
    accountframe.captchaframe.checkthing = tk.IntVar()
    accountframe.captchaframe.check = tk.Checkbutton(accountframe.captchaframe, text="I am not a robot", variable=accountframe.captchaframe.checkthing, fg=THEME_FG, bg=THEME_BG)
    accountframe.captchaframe.check.place(x=80, y=10, width=120, height=20)
    accountframe.captchaframe.cfmbtn = tk.Button(accountframe.captchaframe, text="Confirm", fg=THEME_FG, bg=THEME_ACCENT, command=captchacheck7)
    accountframe.captchaframe.cfmbtn.place(x=90, y=50, width=100, height=30)
    accountframe.captchaframe.wrongtext = tk.Label(accountframe)

def account17():
    global accountframe
    for widget in accountframe.winfo_children():
        widget.destroy()
    accountframe.sometext = tk.Label(accountframe, text="Three-Factor Authentication (3FA)", font=("Helvetica", 14, "bold"))
    accountframe.sometext.place(x=135, y=110, width=310, height=30)
    accountframe.numbertext = tk.Label(accountframe, text="Phone Number", fg=THEME_FG, bg=THEME_BG)
    accountframe.numbertext.place(x=150, y=140, width=90, height=30)
    accountframe.codetext = tk.Label(accountframe, text="Code", fg=THEME_FG, bg=THEME_BG)
    accountframe.codetext.place(x=150, y=170, width=40, height=30)
    accountframe.numberentry = tk.Entry(accountframe)
    accountframe.numberentry.place(x=240, y=140, width=190, height=30)
    accountframe.codeentry = tk.Entry(accountframe)
    accountframe.codeentry.place(x=190, y=170, width=160, height=30)
    accountframe.codebtnmg = tk.Button(accountframe, text="Get code", fg=THEME_FG, bg=THEME_BG, command=mgcaptcha3)
    accountframe.codebtnmg.place(x=350, y=170, width=80, height=30)
    accountframe.nextbtn = tk.Button(accountframe, text="Next", fg=THEME_FG, bg=THEME_ACCENT, command=check3faagain)
    accountframe.nextbtn.place(x=255, y=330, width=90, height=30)
    accountframe.wrongtext = tk.Label(accountframe)

def check2faagain():
    global accountframe
    global emcodeactual
    email = accountframe.emailentry.get()
    code = accountframe.codeentry.get()
    accountframe.wrongtext.destroy()
    if email != "joshhaboosh@kgoomail.com":
        accountframe.wrongtext = tk.Label(accountframe, text="Please enter a valid email!", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.wrongtext.place(x=150, y=201, width=150, height=16)
    elif code != emcodeactual:
        accountframe.wrongtext = tk.Label(accountframe, text="Invalid code, please try again", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.wrongtext.place(x=150, y=201, width=150, height=16)
    elif code == emcodeactual:
        account17()
        
def captchacheck6():
    global accountframe
    checked = accountframe.captchaframe.checkthing.get()
    accountframe.captchaframe.wrongtext.destroy()
    if checked == 0:
        accountframe.captchaframe.wrongtext = tk.Label(accountframe.captchaframe, text="Please check this box", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.captchaframe.wrongtext.place(x=100, y=30, width=80, height=16)
    elif accountframe.emailentry.get() == "joshhaboosh@kgoomail.com":
        emailcode1()
        account15andahalf()
    else:
        account15andahalf()

def emcaptcha4():
    global accountframe
    accountframe.captchaframe = tk.Frame(accountframe)
    accountframe.captchaframe.place(x=150, y=210, width=280, height=90)
    accountframe.captchaframe.checkthing = tk.IntVar()
    accountframe.captchaframe.check = tk.Checkbutton(accountframe.captchaframe, text="I am not a robot", variable=accountframe.captchaframe.checkthing, fg=THEME_FG, bg=THEME_BG)
    accountframe.captchaframe.check.place(x=80, y=10, width=120, height=20)
    accountframe.captchaframe.cfmbtn = tk.Button(accountframe.captchaframe, text="Confirm", fg=THEME_FG, bg=THEME_ACCENT, command=captchacheck6)
    accountframe.captchaframe.cfmbtn.place(x=90, y=50, width=100, height=30)
    accountframe.captchaframe.wrongtext = tk.Label(accountframe.captchaframe)

def account16andahalf(seconds=30):
    global accountframe
    accountframe.codebtn.config(state="disabled")
    if seconds > 0:
        accountframe.codebtn.config(text=f'Resend ({seconds})')
        root.after(1000, account16andahalf, seconds - 1)
    else:
        accountframe.codebtn.config(state="normal", text="Resend", command=emcaptcha4)

def account16andaquarter():
    global accountframe
    accountframe.captchaframe.destroy()
    accountframe.successtext = tk.Label(accountframe, text="Code has been sent, please check your spam and trash folders as well.", font=("Helvetica", 6, "italic"), fg="#2cbc00")
    accountframe.successtext.place(x=150, y=201, width=300, height=16)
    root.after(5000, accountframe.successtext.destroy)
    account16andahalf()

def account15andthreequarters(seconds=30):
    global accountframe
    accountframe.codebtn.config(state="disabled")
    if seconds > 0:
        accountframe.codebtn.config(text=f'Resend ({seconds})')
        root.after(1000, account15andthreequarters, seconds - 1)
    else:
        accountframe.codebtn.config(state="normal", text="Resend", command=emcaptcha3)

def account15andahalf():
    global accountframe
    accountframe.captchaframe.destroy()
    accountframe.successtext = tk.Label(accountframe, text="Code has been sent, please check your spam and trash folders as well.", font=("Helvetica", 6, "italic"), fg="#2cbc00")
    accountframe.successtext.place(x=150, y=201, width=300, height=16)
    root.after(5000, accountframe.successtext.destroy)
    account15andthreequarters()

def captchacheck5():
    global accountframe
    checked = accountframe.captchaframe.checkthing.get()
    accountframe.captchaframe.wrongtext.destroy()
    if checked == 0:
        accountframe.captchaframe.wrongtext = tk.Label(accountframe.captchaframe, text="Please check this box", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.captchaframe.wrongtext.place(x=100, y=30, width=80, height=16)
    elif accountframe.emailentry.get() == "joshhaboosh@kgoomail.com":
        emailcode3()
        account16andaquarter()
    else:
        account15andahalf()

def emcaptcha3():
    global accountframe
    accountframe.captchaframe = tk.Frame(accountframe)
    accountframe.captchaframe.place(x=150, y=210, width=280, height=90)
    accountframe.captchaframe.checkthing = tk.IntVar()
    accountframe.captchaframe.check = tk.Checkbutton(accountframe.captchaframe, text="I am not a robot", variable=accountframe.captchaframe.checkthing, fg=THEME_FG, bg=THEME_BG)
    accountframe.captchaframe.check.place(x=80, y=10, width=120, height=20)
    accountframe.captchaframe.cfmbtn = tk.Button(accountframe.captchaframe, text="Confirm", fg=THEME_FG, bg=THEME_ACCENT, command=captchacheck5)
    accountframe.captchaframe.cfmbtn.place(x=90, y=50, width=100, height=30)
    accountframe.captchaframe.wrongtext = tk.Label(accountframe.captchaframe)

def account15():
    global accountframe
    global accountframe
    for widget in accountframe.winfo_children():
        widget.destroy()
    accountframe.sometext = tk.Label(accountframe, text="Two-Factor Authentication (2FA)", font=("Helvetica", 14, "bold"))
    accountframe.sometext.place(x=140, y=110, width=300, height=30)
    accountframe.emailtext = tk.Label(accountframe, text="Email", fg=THEME_FG, bg=THEME_BG)
    accountframe.emailtext.place(x=150, y=140, width=40, height=30)
    accountframe.codetext = tk.Label(accountframe, text="Code", fg=THEME_FG, bg=THEME_BG)
    accountframe.codetext.place(x=150, y=170, width=40, height=30)
    accountframe.emailentry = tk.Entry(accountframe)
    accountframe.emailentry.place(x=190, y=140, width=240, height=30)
    accountframe.codeentry = tk.Entry(accountframe)
    accountframe.codeentry.place(x=190, y=170, width=160, height=30)
    accountframe.codebtn = tk.Button(accountframe, text="Get code", fg=THEME_FG, bg=THEME_ACCENT, command=emcaptcha3)
    accountframe.codebtn.place(x=350, y=170, width=80, height=30)
    accountframe.nextbtn = tk.Button(accountframe, text="Next", fg=THEME_FG, bg=THEME_ACCENT, command=check2faagain)
    accountframe.nextbtn.place(x=255, y=330, width=90, height=30)
    accountframe.wrongtext = tk.Label(accountframe)

def checksqans():
    global accountframe
    accountframe.wrongtext.destroy()
    if accountframe.seque1 == "1":
        if accountframe.enterseque1.get() != sa1:
            accountframe.wrongtext = tk.Label(accountframe, text="Security question answer incorrect", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
            accountframe.wrongtext.place(x=200, y=161, width=170, height=16)
        else:
            account15()
    elif accountframe.seque1 == "2":
        if accountframe.enterseque1.get() != sa2:
            accountframe.wrongtext = tk.Label(accountframe, text="Security question answer incorrect", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
            accountframe.wrongtext.place(x=200, y=161, width=170, height=16)
        else:
            account15()
    elif accountframe.seque1 == "3":
        if accountframe.enterseque1.get() != sa3:
            accountframe.wrongtext = tk.Label(accountframe, text="Security question answer incorrect", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
            accountframe.wrongtext.place(x=200, y=161, width=170, height=16)
        else:
            account15()

def account14():
    global accountframe
    for widget in accountframe.winfo_children():
        widget.destroy()
    accountframe.seque1 = ''.join(random.choices(["1", "2", "3"]))
    accountframe.sometext = tk.Label(accountframe, text="Security Question", font=("Helvetica", 14, "bold"), fg=THEME_FG, bg=THEME_BG)
    accountframe.sometext.place(x=140, y=50, width=320, height=30)
    accountframe.nextbtn = tk.Button(accountframe, text="Next", fg=THEME_FG, bg=THEME_ACCENT, command=checksqans)
    accountframe.nextbtn.place(x=255, y=330, width=90, height=30)
    accountframe.wrongtext = tk.Label(accountframe)
    if accountframe.seque1 == "1":
        accountframe.somemoretext = tk.Label(accountframe, text=f'{sq1}', fg=THEME_FG, bg=THEME_BG)
        accountframe.somemoretext.place(x=175, y=90, width=250, height=30)
        accountframe.enterseque1 = tk.Entry(accountframe)
        accountframe.enterseque1.place(x=200, y=130, width=200, height=30)
    elif accountframe.seque1 == "2":
        accountframe.somemoretext = tk.Label(accountframe, text=f'{sq2}', fg=THEME_FG, bg=THEME_BG)
        accountframe.somemoretext.place(x=175, y=90, width=250, height=30)
        accountframe.enterseque1 = tk.Entry(accountframe)
        accountframe.enterseque1.place(x=200, y=130, width=200, height=30)
    elif accountframe.seque1 == "3":
        accountframe.somemoretext = tk.Label(accountframe, text=f'{sq3}', fg=THEME_FG, bg=THEME_BG)
        accountframe.somemoretext.place(x=175, y=90, width=250, height=30)
        accountframe.enterseque1 = tk.Entry(accountframe)
        accountframe.enterseque1.place(x=200, y=130, width=200, height=30)
    
def checkusername():
    global accountframe
    un = accountframe.usernameentry.get()
    if un != username:
        accountframe.wrongtext = tk.Label(accountframe, text="Incorrect username", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.wrongtext.place(x=220, y=217, width=100, height=16)
    else:
        account14()

def account13():
    global accountframe
    for widget in accountframe.winfo_children():
        widget.destroy()
    thlogopath = os.path.join(BASE_DIR, "assets", "images", "tankhublogo.png")
    accountframe.thlogo_img = ImageTk.PhotoImage(Image.open(thlogopath).resize((160, 60)))
    thlogo = tk.Label(accountframe, image=accountframe.thlogo_img)
    thlogo.place(x=220, y=30, width=160, height=60)
    sometext = tk.Label(accountframe, text="Enter your username", font=("Helvetica", 14, "bold"))
    sometext.place(x=210, y=100, width=190, height=30)
    usernamelabel = tk.Label(accountframe, text="Username*", font=("Helvetica", 6))
    usernamelabel.place(x=220, y=124, width=45, height=16)
    accountframe.usernameentry = tk.Entry(accountframe)
    accountframe.usernameentry.place(x=220, y=140, width=160, height=30)
    accountframe.nextbtn = tk.Button(accountframe, text="Next", fg=THEME_FG, bg=THEME_ACCENT, command=checkusername)
    accountframe.nextbtn.place(x=255, y=330, width=90, height=30)
    accountframe.wrongtext = tk.Label(accountframe)

def account12():
    global accountframe
    for widget in accountframe.winfo_children():
        widget.destroy()
    yesbtn = tk.Button(accountframe, text="Yes", fg=THEME_FG, bg=THEME_ACCENT, command=account13)
    yesbtn.place(x=190, y=180, width=100, height=30)
    alsoyesbtn = tk.Button(accountframe, text="Yes", fg=THEME_FG, bg=THEME_ACCENT, command=account13)
    alsoyesbtn.place(x=310, y=180, width=100, height=30)
    sometext = tk.Label(accountframe, text="Would you like to reset your password?", wraplength=370, font=("Helvetica", 10))
    sometext.place(x=120, y=100, width=370, height=70)

def account11():
    global accountframe
    accountframe.wrongtext.destroy()
    accountframe.wrongtext = tk.Label(accountframe, text="Incorrect username or passowrd", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
    accountframe.wrongtext.place(x=220, y=217, width=150, height=16)
    accountframe.nextbtn.configure(command=account12)

def account10():
    global accountframe
    accountframe.wrongtext.destroy()
    accountframe.wrongtext = tk.Label(accountframe, text="Incorrect username or passowrd", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
    accountframe.wrongtext.place(x=220, y=217, width=150, height=16)
    accountframe.nextbtn.configure(command=account11)

def account9():
    global accountframe
    for widget in accountframe.winfo_children():
        widget.destroy()
    thlogopath = os.path.join(BASE_DIR, "assets", "images", "tankhublogo.png")
    accountframe.thlogo_img = ImageTk.PhotoImage(Image.open(thlogopath).resize((160, 60)))
    thlogo = tk.Label(accountframe, image=accountframe.thlogo_img)
    thlogo.place(x=220, y=30, width=160, height=60)
    sometext = tk.Label(accountframe, text="Log into your account", font=("Helvetica", 14, "bold"))
    sometext.place(x=205, y=100, width=200, height=30)
    usernamelabel = tk.Label(accountframe, text="Username*", font=("Helvetica", 6))
    usernamelabel.place(x=220, y=124, width=45, height=16)
    passwordlabel = tk.Label(accountframe, text="Password*", font=("Helvetica", 6))
    passwordlabel.place(x=220, y=170, width=43, height=16)
    accountframe.usernameentry = tk.Entry(accountframe)
    accountframe.usernameentry.place(x=220, y=140, width=160, height=30)
    accountframe.passwordentry = tk.Entry(accountframe, show="*")
    accountframe.passwordentry.place(x=220, y=186, width=160, height=30)
    accountframe.nextbtn = tk.Button(accountframe, text="Next", fg=THEME_FG, bg=THEME_ACCENT, command=account10)
    accountframe.nextbtn.place(x=255, y=330, width=90, height=30)
    accountframe.wrongtext = tk.Label(accountframe)

def account8():
    global accountframe
    for widget in accountframe.winfo_children():
        widget.destroy()
    accountframe.sometext = tk.Label(accountframe, text="Account successfully created!", font=("Helvetica", 14, "bold"), fg=THEME_FG, bg=THEME_BG)
    accountframe.sometext.place(x=140, y=50, width=320, height=30)
    accountframe.somemoretext = tk.Label(accountframe, text="Log in to finish setting up your account.", fg=THEME_FG, bg=THEME_BG)
    accountframe.somemoretext.place(x=175, y=90, width=250, height=30)
    accountframe.nextbtn = tk.Button(accountframe, text="Next", fg=THEME_FG, bg=THEME_BG, command=account9)
    accountframe.nextbtn.place(x=255, y=130, width=90, height=30)

def account7():
    global accountframe
    global enterintoauth
    enterintoauth = generate.code()
    for widget in accountframe.winfo_children():
        widget.destroy()
    accountframe.sometext = tk.Label(accountframe, text="Four-Factor Authentication (4FA)", font=("Helvetica", 14, "bold"), fg=THEME_FG, bg=THEME_BG)
    accountframe.sometext.place(x=140, y=50, width=320, height=30)
    accountframe.somemoretext = tk.Label(accountframe, text="Enter this code in your authenticator app:", fg=THEME_FG, bg=THEME_BG)
    accountframe.somemoretext.place(x=175, y=90, width=250, height=30)
    accountframe.enterintoauthcode = tk.Label(accountframe, text=f"{enterintoauth}", fg=THEME_FG, bg=THEME_BG)
    accountframe.enterintoauthcode.place(x=250, y=130, width=100, height=30)

def check3fa():
    global accountframe
    global mgcodeactual
    number = accountframe.numberentry.get()
    code = accountframe.codeentry.get()
    accountframe.wrongtext.destroy()
    if number != phonenumber:
        accountframe.wrongtext = tk.Label(accountframe, text="Please enter a valid phone number!", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.wrongtext.place(x=150, y=201, width=160, height=16)
    elif code!= mgcodeactual:
        accountframe.wrongtext = tk.Label(accountframe, text="Invalid code, please try again", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.wrongtext.place(x=150, y=201, width=150, height=16)
    elif code == mgcodeactual:
        account7()
    
def captchacheck4():
    global accountframe
    checked = accountframe.captchaframe.checkthing.get()
    accountframe.captchaframe.wrongtext.destroy()
    if checked == 0:
        accountframe.captchaframe.wrongtext = tk.Label(accountframe.captchaframe, text="Please check this box", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.captchaframe.wrongtext.place(x=100, y=30, width=80, height=16)
    elif accountframe.numberentry.get() == phonenumber:
        accountframe.successtext = tk.Label(accountframe, text="Code has been sent to the phone number provided via SMS.", font=("Helvetica", 6, "italic"), fg="#2cbc00")
        accountframe.successtext.place(x=150, y=201, width=300, height=16)
        root.after(5000, accountframe.successtext.destroy)
        messagecode1()
        account5andahalf()
    else:
        account5andahalf()

def mgcaptcha2():
    global accountframe
    accountframe.captchaframe = tk.Frame(accountframe)
    accountframe.captchaframe.place(x=150, y=210, width=280, height=90)
    accountframe.captchaframe.checkthing = tk.IntVar()
    accountframe.captchaframe.check = tk.Checkbutton(accountframe.captchaframe, text="I am not a robot", variable=accountframe.captchaframe.checkthing, fg=THEME_FG, bg=THEME_BG)
    accountframe.captchaframe.check.place(x=80, y=10, width=120, height=20)
    accountframe.captchaframe.cfmbtn = tk.Button(accountframe.captchaframe, text="Confirm", fg=THEME_FG, bg=THEME_ACCENT, command=captchacheck4)
    accountframe.captchaframe.cfmbtn.place(x=90, y=50, width=100, height=30)
    accountframe.captchaframe.wrongtext = tk.Label(accountframe.captchaframe)

def account6andahalf(seconds=30):
    global accountframe
    accountframe.codebtnmg.config(state="disabled")
    if seconds > 0:
        accountframe.codebtnmg.config(text=f'Resend ({seconds})')
        root.after(1000, account6andahalf, seconds - 1)
    else:
        accountframe.codebtnmg.config(state="normal", text="Resend", command=mgcaptcha2)

def account6andaquarter():
    global accountframe
    accountframe.captchaframe.destroy()
    accountframe.successtext = tk.Label(accountframe, text="Code has been sent to the phone number provided via SMS.", font=("Helvetica", 6, "italic"), fg="#2cbc00")
    accountframe.successtext.place(x=150, y=201, width=290, height=16)
    root.after(5000, accountframe.successtext.destroy)
    account6andahalf()

def account5andthreequarters(seconds=30):
    global accountframe
    accountframe.codebtnmg.config(state="disabled")
    if seconds > 0:
        accountframe.codebtnmg.config(text=f'Resend ({seconds})')
        root.after(1000, account5andthreequarters, seconds - 1)
    else:
        accountframe.codebtnmg.config(state="normal", text="Resend", command=mgcaptcha1)

def account5andahalf():
    global accountframe
    accountframe.captchaframe.destroy()
    accountframe.successtext = tk.Label(accountframe, text="Code has been sent to the phone number provided via SMS.", font=("Helvetica", 6, "italic"), fg="#2cbc00")
    accountframe.successtext.place(x=150, y=201, width=290, height=16)
    root.after(5000, accountframe.successtext.destroy)
    account5andthreequarters()

def captchacheck3():
    global accountframe
    checked = accountframe.captchaframe.checkthing.get()
    accountframe.captchaframe.wrongtext.destroy()
    if checked == 0:
        accountframe.captchaframe.wrongtext = tk.Label(accountframe.captchaframe, text="Please check this box", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.captchaframe.wrongtext.place(x=100, y=30, width=80, height=16)
    elif accountframe.numberentry.get() == phonenumber:
        account6andaquarter()
    else:
        account5andahalf()

def mgcaptcha1():
    global accountframe
    accountframe.captchaframe = tk.Frame(accountframe)
    accountframe.captchaframe.place(x=150, y=210, width=280, height=90)
    accountframe.captchaframe.checkthing = tk.IntVar()
    accountframe.captchaframe.check = tk.Checkbutton(accountframe.captchaframe, text="I am not a robot", variable=accountframe.captchaframe.checkthing, fg=THEME_FG, bg=THEME_BG)
    accountframe.captchaframe.check.place(x=80, y=10, width=120, height=20)
    accountframe.captchaframe.cfmbtn = tk.Button(accountframe.captchaframe, text="Confirm", fg=THEME_FG, bg=THEME_ACCENT, command=captchacheck3)
    accountframe.captchaframe.cfmbtn.place(x=90, y=50, width=100, height=30)
    accountframe.captchaframe.wrongtext = tk.Label(accountframe.captchaframe)

def account4():
    global accountframe
    for widget in accountframe.winfo_children():
        widget.destroy()
    accountframe.sometext = tk.Label(accountframe, text="Three-Factor Authentication (3FA)", font=("Helvetica", 14, "bold"))
    accountframe.sometext.place(x=135, y=110, width=310, height=30)
    accountframe.numbertext = tk.Label(accountframe, text="Phone Number", fg=THEME_FG, bg=THEME_BG)
    accountframe.numbertext.place(x=150, y=140, width=90, height=30)
    accountframe.codetext = tk.Label(accountframe, text="Code", fg=THEME_FG, bg=THEME_BG)
    accountframe.codetext.place(x=150, y=170, width=40, height=30)
    accountframe.numberentry = tk.Entry(accountframe)
    accountframe.numberentry.place(x=240, y=140, width=190, height=30)
    accountframe.codeentry = tk.Entry(accountframe)
    accountframe.codeentry.place(x=190, y=170, width=160, height=30)
    accountframe.codebtnmg = tk.Button(accountframe, text="Get code", fg=THEME_FG, bg=THEME_ACCENT, command=mgcaptcha1)
    accountframe.codebtnmg.place(x=350, y=170, width=80, height=30)
    accountframe.nextbtn = tk.Button(accountframe, text="Next", fg=THEME_FG, bg=THEME_ACCENT, command=check3fa)
    accountframe.nextbtn.place(x=255, y=330, width=90, height=30)
    accountframe.wrongtext = tk.Label(accountframe)

def check2fa():
    global accountframe
    global emcodeactual
    email = accountframe.emailentry.get()
    code = accountframe.codeentry.get()
    accountframe.wrongtext.destroy()
    if email != "joshhaboosh@kgoomail.com":
        accountframe.wrongtext = tk.Label(accountframe, text="Please enter a valid email!", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.wrongtext.place(x=150, y=201, width=150, height=16)
    elif code != emcodeactual:
        accountframe.wrongtext = tk.Label(accountframe, text="Invalid code, please try again", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.wrongtext.place(x=150, y=201, width=150, height=16)
    elif code == emcodeactual:
        account4()
        
def captchacheck2():
    global accountframe
    checked = accountframe.captchaframe.checkthing.get()
    accountframe.captchaframe.wrongtext.destroy()
    if checked == 0:
        accountframe.captchaframe.wrongtext = tk.Label(accountframe.captchaframe, text="Please check this box", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.captchaframe.wrongtext.place(x=100, y=30, width=80, height=16)
    elif accountframe.emailentry.get() == "joshhaboosh@kgoomail.com":
        emailcode1()
        account3andahalf()
    else:
        account3andahalf()

def emcaptcha2():
    global accountframe
    accountframe.captchaframe = tk.Frame(accountframe)
    accountframe.captchaframe.place(x=150, y=210, width=280, height=90)
    accountframe.captchaframe.checkthing = tk.IntVar()
    accountframe.captchaframe.check = tk.Checkbutton(accountframe.captchaframe, text="I am not a robot", variable=accountframe.captchaframe.checkthing, fg=THEME_FG, bg=THEME_BG)
    accountframe.captchaframe.check.place(x=80, y=10, width=120, height=20)
    accountframe.captchaframe.cfmbtn = tk.Button(accountframe.captchaframe, text="Confirm", fg=THEME_FG, bg=THEME_ACCENT, command=captchacheck2)
    accountframe.captchaframe.cfmbtn.place(x=90, y=50, width=100, height=30)
    accountframe.captchaframe.wrongtext = tk.Label(accountframe.captchaframe)

def account4andahalf(seconds=30):
    global accountframe
    accountframe.codebtn.config(state="disabled")
    if seconds > 0:
        accountframe.codebtn.config(text=f'Resend ({seconds})')
        root.after(1000, account4andahalf, seconds - 1)
    else:
        accountframe.codebtn.config(state="normal", text="Resend", command=emcaptcha2)

def account4andaquarter():
    global accountframe
    accountframe.captchaframe.destroy()
    accountframe.successtext = tk.Label(accountframe, text="Code has been sent, please check your spam and trash folders as well.", font=("Helvetica", 6, "italic"), fg="#2cbc00")
    accountframe.successtext.place(x=150, y=201, width=300, height=16)
    root.after(5000, accountframe.successtext.destroy)
    account4andahalf()

def account3andthreequarters(seconds=30):
    global accountframe
    accountframe.codebtn.config(state="disabled")
    if seconds > 0:
        accountframe.codebtn.config(text=f'Resend ({seconds})')
        root.after(1000, account3andthreequarters, seconds - 1)
    else:
        accountframe.codebtn.config(state="normal", text="Resend", command=emcaptcha1)

def account3andahalf():
    global accountframe
    accountframe.captchaframe.destroy()
    accountframe.successtext = tk.Label(accountframe, text="Code has been sent, please check your spam and trash folders as well.", font=("Helvetica", 6, "italic"), fg="#2cbc00")
    accountframe.successtext.place(x=150, y=201, width=300, height=16)
    root.after(5000, accountframe.successtext.destroy)
    account3andthreequarters()

def captchacheck1():
    global accountframe
    checked = accountframe.captchaframe.checkthing.get()
    accountframe.captchaframe.wrongtext.destroy()
    if checked == 0:
        accountframe.captchaframe.wrongtext = tk.Label(accountframe.captchaframe, text="Please check this box", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.captchaframe.wrongtext.place(x=100, y=30, width=80, height=16)
    elif accountframe.emailentry.get() == "joshhaboosh@kgoomail.com":
        account4andaquarter()
    else:
        account3andahalf()


def emcaptcha1():
    global accountframe
    accountframe.captchaframe = tk.Frame(accountframe)
    accountframe.captchaframe.place(x=150, y=210, width=280, height=90)
    accountframe.captchaframe.checkthing = tk.IntVar()
    accountframe.captchaframe.check = tk.Checkbutton(accountframe.captchaframe, text="I am not a robot", variable=accountframe.captchaframe.checkthing, fg=THEME_FG, bg=THEME_BG)
    accountframe.captchaframe.check.place(x=80, y=10, width=120, height=20)
    accountframe.captchaframe.cfmbtn = tk.Button(accountframe.captchaframe, text="Confirm", fg=THEME_FG, bg=THEME_ACCENT, command=captchacheck1)
    accountframe.captchaframe.cfmbtn.place(x=90, y=50, width=100, height=30)
    accountframe.captchaframe.wrongtext = tk.Label(accountframe.captchaframe)

def account3():
    global accountframe
    for widget in accountframe.winfo_children():
        widget.destroy()
    accountframe.sometext = tk.Label(accountframe, text="Two-Factor Authentication (2FA)", font=("Helvetica", 14, "bold"))
    accountframe.sometext.place(x=140, y=110, width=300, height=30)
    accountframe.emailtext = tk.Label(accountframe, text="Email", fg=THEME_FG, bg=THEME_BG)
    accountframe.emailtext.place(x=150, y=140, width=40, height=30)
    accountframe.codetext = tk.Label(accountframe, text="Code", fg=THEME_FG, bg=THEME_BG)
    accountframe.codetext.place(x=150, y=170, width=40, height=30)
    accountframe.emailentry = tk.Entry(accountframe)
    accountframe.emailentry.place(x=190, y=140, width=240, height=30)
    accountframe.codeentry = tk.Entry(accountframe)
    accountframe.codeentry.place(x=190, y=170, width=160, height=30)
    accountframe.codebtn = tk.Button(accountframe, text="Get code", fg=THEME_FG, bg=THEME_ACCENT, command=emcaptcha1)
    accountframe.codebtn.place(x=350, y=170, width=80, height=30)
    accountframe.nextbtn = tk.Button(accountframe, text="Next", fg=THEME_FG, bg=THEME_ACCENT, command=check2fa)
    accountframe.nextbtn.place(x=255, y=330, width=90, height=30)
    accountframe.wrongtext = tk.Label(accountframe)

def checksq():
    global accountframe
    global sq1
    global sa1
    global sq2
    global sa2
    global sq3
    global sa3
    sq1 = accountframe.sq1.get()
    sq2 = accountframe.sq2.get()
    sq3 = accountframe.sq3.get()
    sa1 = accountframe.sq1entry.get()
    sa2 = accountframe.sq2entry.get()
    sa3 = accountframe.sq3entry.get()
    accountframe.wrongtext.destroy()
    if sq1 == sq2 or sq1 == sq3 or sq2 == sq3:
        accountframe.wrongtext = tk.Label(accountframe, text="Please select different security questions for every entry!", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.wrongtext.place(x=215, y=299, width=190, height=16)
    elif sq1 == "Select a security question" or sq2 == "Select a security question" or sq3 == "Select a security question" or sa1 == "" or sa2 == "" or sa3 == "":
        accountframe.wrongtext = tk.Label(accountframe, text="Please fill in all required fields!", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.wrongtext.place(x=215, y=299, width=150, height=16)
    else:
        account3()


def account2():
    global accountframe
    for widget in accountframe.winfo_children():
        widget.destroy()
    accountframe.sq1 = tk.StringVar()
    accountframe.sq1.set("Select a security question")
    accountframe.sq2 = tk.StringVar()
    accountframe.sq2.set("Select a security question")
    accountframe.sq3 = tk.StringVar()
    accountframe.sq3.set("Select a security question")
    sometext = tk.Label(accountframe, text="Set up security questions", font=("Helvetica", 14, "bold"))
    sometext.place(x=185, y=40, width=239, height=30)
    sq1text = tk.Label(accountframe, text="Security question 1*", font=("Helvetica", 6))
    sq1text.place(x=215, y=70, width=80, height=16)
    sq2text = tk.Label(accountframe, text="Security question 2*", font=("Helvetica", 6))
    sq2text.place(x=215, y=146, width=80, height=16)
    sq3text = tk.Label(accountframe, text="Security question 3*", font=("Helvetica", 6))
    sq3text.place(x=215, y=222, width=80, height=16)
    accountframe.sq1menu = tk.OptionMenu(accountframe, accountframe.sq1, "In what city were you born?", "What is the name of your favorite pet?", "What is your mother's maiden name?", "What high school did you attend?", "What was the name of your elementary school?", "What is your favourite colour?", "What was the name of the street you grew up on?")
    accountframe.sq1menu.place(x=215, y=86, width=150, height=30)
    accountframe.sq2menu = tk.OptionMenu(accountframe, accountframe.sq2, "In what city were you born?", "What is the name of your favorite pet?", "What is your mother's maiden name?", "What high school did you attend?", "What was the name of your elementary school?", "What is your favourite colour?", "What was the name of the street you grew up on?")
    accountframe.sq2menu.place(x=215, y=162, width=150, height=30)
    accountframe.sq3menu = tk.OptionMenu(accountframe, accountframe.sq3, "In what city were you born?", "What is the name of your favorite pet?", "What is your mother's maiden name?", "What high school did you attend?", "What was the name of your elementary school?", "What is your favourite colour?", "What was the name of the street you grew up on?")
    accountframe.sq3menu.place(x=215, y=238, width=150, height=30)
    accountframe.sq1entry = tk.Entry(accountframe)
    accountframe.sq1entry.place(x=215, y=116, width=150, height=30)
    accountframe.sq2entry = tk.Entry(accountframe)
    accountframe.sq2entry.place(x=215, y=192, width=150, height=30)
    accountframe.sq3entry = tk.Entry(accountframe)
    accountframe.sq3entry.place(x=215, y=268, width=150, height=30)
    accountframe.nextbtn = tk.Button(accountframe, text="Next", fg=THEME_FG, bg=THEME_ACCENT, command=checksq)
    accountframe.nextbtn.place(x=255, y=330, width=90, height=30)
    accountframe.wrongtext = tk.Label(accountframe)
    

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
        account2()
    else:
        fullname = firstname + " " + middlename + " " + lastname
        account2()

def account1():
    global accountframe
    for widget in accountframe.winfo_children():
        widget.destroy()
    sometext = tk.Label(accountframe, text="Enter your details")
    sometext.place(x=220, y=30, width=160, height=30)
    firstnamelabel = tk.Label(accountframe, text="First Name*", font=("Helvetica", 6))
    firstnamelabel.place(x=220, y=64, width=45, height=16)
    lastnamelabel = tk.Label(accountframe, text="Last Name*", font=("Helvetica", 6))
    lastnamelabel.place(x=220, y=110, width=45, height=16)
    middlenamelabel = tk.Label(accountframe, text="Middle Name", font=("Helvetica", 6))
    middlenamelabel.place(x=220, y=156, width=50, height=16)
    doblabel = tk.Label(accountframe, text="Date of Birth*", font=("Helvetica", 6))
    doblabel.place(x=220, y=202, width=50, height=16)
    accountframe.firstnameentry = tk.Entry(accountframe)
    accountframe.firstnameentry.place(x=220, y=80, width=160, height=30)
    accountframe.lastnameentry = tk.Entry(accountframe)
    accountframe.lastnameentry.place(x=220, y=126, width=160, height=30)
    accountframe.middlenameentry = tk.Entry(accountframe)
    accountframe.middlenameentry.place(x=220, y=172, width=160, height=30)
    accountframe.dobentry = DateEntry(accountframe, date_pattern="dd-mm-yyyy")
    accountframe.dobentry.place(x=220, y=218, width=160, height=30)
    accountframe.nextbtn = tk.Button(accountframe, text="Next", fg=THEME_FG, bg=THEME_ACCENT, command=checkpersonalinfo)
    accountframe.nextbtn.place(x=255, y=330, width=90, height=30)
    accountframe.wrongtext = tk.Label(accountframe)

def checkpasswordstrength(password):
    global accountframe
    if len(password) < 8 or not any(char.isdigit() for char in password) or not any(char.isalpha() for char in password) or not any(char.isupper() for char in password) or not any(char.islower() for char in password) or not any(char in "!@#$%^&*()-_=+[{]}\\|;:'\",<.>/?`~" for char in password):
        accountframe.wrongtext.destroy()
        accountframe.wrongtext = tk.Label(accountframe, text="Password needs to include the following:\n- At least 8 characters\n- At least 1 number\n- At least 1 uppercase letter\n- At least 1 lowercase letter\n- At least 1 special character", font=("Helvetica", 6, "italic"), fg="#bb3e3e", justify="left")
        accountframe.wrongtext.place(x=220, y=261, width=140, height=55)
    else:
        account1()

def checkpassword():
    global accountframe
    global username
    global passwordtroll
    username = accountframe.usernameentry.get()
    passwordtroll = accountframe.passwordentry.get()
    cfmpassword = accountframe.cfmpasswordentry.get()
    accountframe.wrongtext.destroy()
    if username == "" or passwordtroll == "" or cfmpassword == "":
        accountframe.wrongtext = tk.Label(accountframe, text="Please fill in all required fields!", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.wrongtext.place(x=220, y=261, width=150, height=16)
    elif passwordtroll != cfmpassword:
        accountframe.wrongtext = tk.Label(accountframe, text="Passwords do not match!", font=("Helvetica", 6, "italic"), fg="#bb3e3e")
        accountframe.wrongtext.place(x=220, y=261, width=91, height=16)
    else:
        checkpasswordstrength(passwordtroll)

def loadeverything():
    global tabswitcherac
    global tabswitcherem
    global tabswitcherau
    global accountframe
    global emailframe
    global messageframe
    global authenticatorframe
    global phonenumber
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
    profilebtnpath = os.path.join(BASE_DIR, "assets", "images", "profile.png")
    emailframe.profilebtn_img = ImageTk.PhotoImage(Image.open(profilebtnpath).resize((30,30)))
    emailframe.profilebutton = tk.Button(emailframe, image=emailframe.profilebtn_img, command=profilebutton)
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
    emailframe.emailinboxframe.email1btn = tk.Button(emailframe.emailinboxframe, text=" Nagareboshi Express [Parcel #860462748710]Out for delivery - Dear cu", fg=THEME_FG, bg="#bebebe", command=email1open)
    emailframe.emailinboxframe.email1btn.place(x=0, y=30, width=460, height=40)
    emailframe.emailinboxframe.email2btn = tk.Button(emailframe.emailinboxframe, text=" OnlyTanks   [Order #539201539]Order succeeded - Dear customer, Your", fg=THEME_FG, bg="#bebebe", command=email2open)
    emailframe.emailinboxframe.email2btn.place(x=0, y=70, width=460, height=40)
    emailframe.emailinboxframe.email3btn = tk.Button(emailframe.emailinboxframe, text=" Bank of Azusawa    Unpaid loans - Dear customer, You have not paid you", fg=THEME_FG, bg="#bebebe", command=email3open)
    emailframe.emailinboxframe.email3btn.place(x=0, y=110, width=460, height=40)
    emailframe.emailinboxframe.email4btn = tk.Button(emailframe.emailinboxframe, text=" IRS     [IRS]Unpaid Taxes - Dear Sir/Madam, Your taxes have not been ", fg=THEME_FG, bg="#bebebe", command=email4open)
    emailframe.emailinboxframe.email4btn.place(x=0, y=150, width=460, height=40)
    emailframe.emailinboxframe.email5btn = tk.Button(emailframe.emailinboxframe, text=" Ah Beng    WOI - WHERE IS MY MONEY?!?!?! I WILL SEND SOMEONE", fg=THEME_FG, bg="#bebebe", command=email5open)
    emailframe.emailinboxframe.email5btn.place(x=0, y=190, width=460, height=40)
    emailframe.emailinboxframe.email6btn = tk.Button(emailframe.emailinboxframe, text=" Someone    Something happened - Open to find out more - What the dog", fg=THEME_FG, bg="#bebebe", command=email6open)
    emailframe.emailinboxframe.email6btn.place(x=0, y=230, width=460, height=40)
    emailframe.emailspamframe = tk.Frame(emailframe, bg="#929292")
    emailframe.emailspamframe.place(x=140, y=50, width=460, height=320)
    emailframe.emailspamframe.spamtext = tk.Label(emailframe.emailspamframe, text="Spam", fg=THEME_FG, bg="#929292")
    emailframe.emailspamframe.spamtext.place(x=0, y=0, width=40, height=30)
    emailframe.emailspamframe.email7btn = tk.Button(emailframe.emailspamframe, text=" Ah Seng    Some stuff - Eyyy sup bro, I heard Ah Beng was causing som", fg=THEME_FG, bg="#bebebe", command=email7open)
    emailframe.emailspamframe.email7btn.place(x=0, y=30, width=460, height=40)
    emailframe.emailspamframe.email8btn = tk.Button(emailframe.emailspamframe, text=" Sidewinder    HOT SINGLE AIM-9'S Looking for heat signatures In your a", fg=THEME_FG, bg="#bebebe", command=email8open)
    emailframe.emailspamframe.email8btn.place(x=0, y=70, width=460, height=40)
    emailframe.emailspamframe.email9btn = tk.Button(emailframe.emailspamframe, text=" Waredot    Urgent security alert - Ello your computer has vairus plz call u", fg=THEME_FG, bg="#bebebe", command=email9open)
    emailframe.emailspamframe.email9btn.place(x=0, y=110, width=460, height=40)
    emailframe.emailtrashframe = tk.Frame(emailframe, bg="#929292")
    emailframe.emailtrashframe.place(x=140, y=50, width=460, height=320)
    emailframe.emailtrashframe.trashtext = tk.Label(emailframe.emailtrashframe, text="Trash", fg=THEME_FG, bg="#929292")
    emailframe.emailtrashframe.trashtext.place(x=0, y=0, width=40, height=30)
    emailframe.emailtrashframe.email10btn = tk.Button(emailframe.emailtrashframe, text=" Joshy    blergh - Ey bruv do you fancy a cup of teaghfotuuyrnlvbizchg;oigk", fg=THEME_FG, bg="#bebebe", command=email10open)
    emailframe.emailtrashframe.email10btn.place(x=0, y=30, width=460, height=40)
    emailframe.emailinboxframe.tkraise()
    authenticatorframe = tk.Frame(main_frame)
    authenticatorframe.place(x=0, y=30, width=600, height=370)
    sometext = tk.Label(authenticatorframe, text="No codes to show", fg=THEME_FG, bg=THEME_BG)
    sometext.place(x=120, y=30, width=360, height=30)
    authenticatorframe.addbtn = tk.Button(authenticatorframe, text="+", fg=THEME_FG, bg=THEME_BG, command=auth1)
    authenticatorframe.addbtn.place(x=560, y=15, width=30, height=30)
    phonenumber = generate.phonenumber()
    messageframe = tk.Frame(main_frame, bg=THEME_BG)
    messageframe.place(x=0, y=30, width=600, height=370)
    messageframe.listframething = tk.Frame(messageframe, bg=THEME_BG)
    messageframe.listframething.place(x=0, y=0, width=180, height=370)
    messageframe.messageframething = tk.Frame(messageframe, bg="#d9d9d9")
    messageframe.messageframething.place(x=180, y=0, width=420, height=370)
    messageframe.listframething.sometext = tk.Label(messageframe.listframething, text="Nothing here yet :(")
    messageframe.listframething.sometext.place(x=30, y=20, width=120, height=30)
    messageframe.listframething.somemoretext = tk.Label(messageframe.listframething, text="How about getting some friends?", font=("Helvetica", 5))
    messageframe.listframething.somemoretext.place(x=35, y=50, width=110, height=16)
    profilebtnpath = os.path.join(BASE_DIR, "assets", "images", "profile.png")
    messageframe.messageframething.profilebtn_img = ImageTk.PhotoImage(Image.open(profilebtnpath).resize((30,30)))
    messageframe.messageframething.profilebutton = tk.Button(messageframe.messageframething, image=messageframe.messageframething.profilebtn_img, command=profilebuttonmg)
    messageframe.messageframething.profilebutton.place(x=380, y=10, width=30, height=30)
    tabswitcherac = tk.Frame(main_frame, bg="#838383")
    tabswitcherac.place(x=0, y=0, width=600, height=30)
    acac = tk.Label(tabswitcherac, text="Account", fg=THEME_FG, bg=THEME_BG)
    acac.place(x=0, y=0, width=90, height=30)
    acem = tk.Button(tabswitcherac, text="Email", fg=THEME_FG, bg="#d9d9d9", command=lambda: [tabswitcherem.tkraise(), emailframe.tkraise()])
    acem.place(x=90, y=0, width=90, height=30)
    acmg = tk.Button(tabswitcherac, text="Messages", fg=THEME_FG, bg="#d9d9d9", command=lambda: [tabswitchermg.tkraise(), messageframe.tkraise()])
    acmg.place(x=180, y=0, width=90, height=30)
    acau = tk.Button(tabswitcherac, text="Authenticator", fg=THEME_FG, bg="#d9d9d9", command=lambda: [tabswitcherau.tkraise(), authenticatorframe.tkraise()]) 
    acau.place(x=270, y=0, width=90, height=30)
    tabswitcherem = tk.Frame(main_frame, bg="#838383")
    tabswitcherem.place(x=0, y=0, width=600, height=30)
    emac = tk.Button(tabswitcherem, text="Account", fg=THEME_FG, bg="#d9d9d9", command=lambda: [tabswitcherac.tkraise(), accountframe.tkraise()])
    emac.place(x=0, y=0, width=90, height=30)
    emem = tk.Label(tabswitcherem, text="Email", fg=THEME_FG, bg=THEME_BG)
    emem.place(x=90, y=0, width=90, height=30)
    emmg = tk.Button(tabswitcherem, text="Messages", fg=THEME_FG, bg="#d9d9d9", command=lambda: [tabswitchermg.tkraise(), messageframe.tkraise()])
    emmg.place(x=180, y=0, width=90, height=30)
    emau = tk.Button(tabswitcherem, text="Authenticator", fg=THEME_FG, bg="#d9d9d9", command=lambda: [tabswitcherau.tkraise(), authenticatorframe.tkraise()])
    emau.place(x=270, y=0, width=90, height=30)
    tabswitchermg = tk.Frame(main_frame, bg="#838383")
    tabswitchermg.place(x=0, y=0, width=600, height=30)
    mgac = tk.Button(tabswitchermg, text="Account", fg=THEME_FG, bg="#d9d9d9", command=lambda: [tabswitcherac.tkraise(), accountframe.tkraise()])
    mgac.place(x=0, y=0, width=90, height=30)
    mgem = tk.Button(tabswitchermg, text="Email", fg=THEME_FG, bg="#d9d9d9", command=lambda: [tabswitcherem.tkraise(), emailframe.tkraise()])
    mgem.place(x=90, y=0, width=90, height=30)
    mgmg = tk.Label(tabswitchermg, text="Messages", fg=THEME_FG, bg=THEME_BG)
    mgmg.place(x=180, y=0, width=90, height=30)
    mgau = tk.Button(tabswitchermg, text="Authenticator", fg=THEME_FG, bg="#d9d9d9", command=lambda: [tabswitcherau.tkraise(), authenticatorframe.tkraise()])
    mgau.place(x=270, y=0, width=90, height=30)
    tabswitcherau = tk.Frame(main_frame, bg="#838383")
    tabswitcherau.place(x=0, y=0, width=600, height=30)
    auac = tk.Button(tabswitcherau, text="Account", fg=THEME_FG, bg="#d9d9d9", command=lambda: [tabswitcherac.tkraise(), accountframe.tkraise()])
    auac.place(x=0, y=0, width=90, height=30)
    auem = tk.Button(tabswitcherau, text="Email", fg=THEME_FG, bg="#d9d9d9", command=lambda: [tabswitcherem.tkraise(), emailframe.tkraise()])
    auem.place(x=90, y=0, width=90, height=30)
    aumg = tk.Button(tabswitcherau, text="Messages", fg=THEME_FG, bg="#d9d9d9", command=lambda: [tabswitchermg.tkraise(), messageframe.tkraise()])
    aumg.place(x=180, y=0, width=90, height=30)
    auau = tk.Label(tabswitcherau, text="Authenticator", fg=THEME_FG, bg=THEME_BG)
    auau.place(x=270, y=0, width=90, height=30)
    accountframe.tkraise()
    tabswitcherac.tkraise()

def startspeedrun():
    global starttime
    global running
    starttime = time.perf_counter()
    running = True
    updatetimer()
    root.update()

def instructionscreen():
    for widget in main_frame.winfo_children():
        widget.destroy()
    introscr = tk.Frame(main_frame)
    introscr.place(x=0, y=0, width=600, height=400)

    acs = tk.Label(introscr, text="Please don't enter any real information", wraplength=370, font=("Helvetica", 20, "bold"))
    acs.place(x=115, y=110, width=370, height=70)

    startbtn = tk.Button(introscr, text="Start", fg=THEME_FG, bg=THEME_ACCENT, command=lambda: [startspeedrun(), loadeverything()])
    startbtn.place(x=252, y=260, width=96, height=32)

    sometext = tk.Label(introscr, text="It's a good practice on the internet, but anyway all the information you will need can be found inside of the different tabs here", wraplength=370, font=("Helvetica", 10))
    sometext.place(x=120, y=180, width=370, height=70)


def introscreen():
    for widget in main_frame.winfo_children():
        widget.destroy()
    introscr = tk.Frame(main_frame)
    introscr.place(x=0, y=0, width=600, height=400)
    acs = tk.Label(introscr, text="Account Creation Speedrun", font=("Helvetica", 20, "bold"), fg=THEME_FG, bg=THEME_BG)
    acs.pack(pady=20)
    startbtn = tk.Button(introscr, text="Start", font=THEME_FONT, fg=THEME_FG, bg=THEME_ACCENT, command=instructionscreen)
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
