VERSION = "Diary program" + " Development " + "3.1"

#NOTE: bookmarks are currently mostly broken as I am redoing the backend to allow for multiple lists.

#This verion is AFTER the weird onedrive thing on that one computer in q zone

import shutil
from tkinter import *
from tkinter import messagebox
from tkinter import ttk
from tkinter.filedialog import askopenfile
try:
    #from PIL import Image, ImageTk
    pass
    #import PIL
except:
    messagebox.showerror("Error!", "Pillow is not installed, please run 'pip install pillow' in your command prompt")

import datetime
from tkinter.colorchooser import askcolor
import os
import sys
from calendar import monthrange
import tkinter.font as tkFont

#mainfol = r'C:\Users\c.hickinbotham20786\diary'

mainfolpath=os.path.join(os.path.expanduser("~"),"diary")


def setprofiles():
    global profilelist
    global ADDIMG
    try:
        os.makedirs(mainfolpath)
        with open(os.path.join(mainfolpath,"image.png"),"w") as file:
            file.write("")
        with open(os.path.join(mainfolpath,"addimage.png"),"w") as file:
            file.write("")
    except:
        pass

    profilelist = list()
    for i in os.listdir(os.path.join(mainfolpath)):
        #print(i[-4:len(i)])
        if not i[-4:len(i)] == ".png":
            profilelist.append(i)
            
    #for root, dirs, files in os.walk(mainfolpath, topdown=False):
    #    for name in dirs:
    #        print([i for i in os.listdir(os.path.join(mainfolpath)) if not os.path.isfile(i)])
    #        print(os.listdir(os.path.join(mainfolpath)))
    #        profilelist.append(os.path.join(name))
    try: ADDIMG = PhotoImage(file=os.path.join(mainfolpath,"addimage.png"))
    except: pass

day_cur = datetime.datetime.now().day
month_cur = datetime.datetime.now().month -1
year_cur = datetime.datetime.now().year

DAYSTR = "SaSuMoTuWeThFr"
MONTHLIST = ["January","Febuary","March","April","May","June","July","August","September","October","November","December"]
month_sel = month_cur
year_sel = year_cur
PREDAYS = 4
selectedcolour = "#FFFFFF"
TBOX_PADX = 100
TBOX_PADY = 100
TEMPFILEPATH = None


root = Tk()
root.title("Diary keeper")
root.configure(background="white")
root.minsize(1295, 800)  # width, height
root.geometry("1295x800")  # width x height + x + y
try: root.wm_iconphoto(False, (PhotoImage(file=os.path.join(mainfolpath,"icon.png"))))
except: pass

setprofiles()

def hideall(frame):
    for widgets in frame.winfo_children():
        widgets.destroy()


def setbarcolours():
    sidebar.config(background=buttoncolour)
    headpanel.config(background=selectedcolour)
    headpanelborder.config(background=buttoncolour)
    searchframe.config(background=selectedcolour)
    searchbutton.config(background=buttoncolour,activebackground=bbgcolour)
    searchbar.config(selectbackground=highlightcol)
    profilemenu()

sidebar=Frame(root,background="white",width=250)
sidebar.pack(fill=Y,side=LEFT)
sidebar.pack_propagate(0)

headpanel=Frame(root,background="white",height=60)
headpanel.pack_propagate(0)
headpanel.pack(fill=X,side=TOP)
headpanelborder=Frame(root,background="white",height=3)
headpanelborder.pack(fill=X,side=TOP)

calframe = Frame(root,width=0)
calframe.pack(side=RIGHT,fill=Y)
calframe.pack_propagate(0)
calframeborder = Frame(root,width=0)
calframeborder.pack(side=RIGHT,fill=Y)
calframeborder.pack_propagate(0)


bottomframe = Frame(root,width=0)
bottomframe.pack(side=BOTTOM,fill=X)
bottomframe.pack_propagate(0)
bottomframeborder = Frame(root,width=0)
bottomframeborder.pack(side=BOTTOM,fill=X)
bottomframeborder.pack_propagate(0)

mainframe = Frame(root,background="white")
mainframe.pack_propagate(1)
#mainframe.pack(side="top", expand=False, fill="both",padx=20,pady=20)
mainframe.place(relx=0.5,rely=0.45,anchor="c")
#mainframe.pack(side=TOP,fill="y")


DEFAULT_BUTTON_COLOR = "#EEEEEE"
VirtualPixel = PhotoImage(width=1, height=1)
DEFAULTFONT = tkFont.nametofont('TkTextFont').actual()
#print(DEFAULTFONT)

pref = Label(text = "Select Preferences")
underfont = tkFont.Font(pref, pref.cget("font"))
underfont.configure(underline=True)

def logout():
    global selectedcolour
    colourselect("bg",True,True)
    calframe.config(width=0,background="white")
    calframeborder.config(width=0,background="white")
    hideall(calframe)
    hideall(headpanel)
    mainmenu()

def updatebookmarkfile():
    global profileloaded, bookmarks
    
    for root, dirs, files in os.walk(os.path.join(mainfolpath,profileloaded,"lists"), topdown=False):
        for file in files:
            bookmarksfile = open(os.path.join(mainfolpath,profileloaded,"lists",file),"w")

            for item in bookmarks:
                if item[0] == file: bookmarkscut = item[1:len(item)]
                
            #bookmarkscut = bookmarks[index(file)][1:len(bookmarks[bookmarks.index(file)])]
            

            #bookmarkscut should be set to a list of the sublist of the file to be saved from bookmarks, minus index 0, which is the name of the file
            #HOW THE HELL DO I GET THE INDEX OF A LIST WHERE IT HAS THE FIRST ITEM THAT IS A THING HOWWW I DONT WANNA MAKE A WHOLE LOOP JUST FOR THIS
            tempmarks = ""
            for entry in bookmarkscut:
                tempmarks = tempmarks + entry + ","
            bookmarksfile.write(tempmarks[0:-1])

def updatesettingskfile():
    global profileloaded
    
    settingsfile = open(os.path.join(mainfolpath,profileloaded,"settings.txt"),"w")
    tempmarks = password + "," + str(selectedcolour) + "," + str(buttoncolour) + "," + str(bbgcolour) + "," + str(highlightcol) + "," + str(CALSIDE)
    if tempmarks is None: 
        messagebox.showerror("Error!", "Error while saving settings! (this usually happens when one a value is not entered properly)")
        return
    settingsfile.write(str(tempmarks))

def loadphotolist(i):
    global photolist
    try:
        photolist[i] = PhotoImage(file=os.path.join(mainfolpath,profilelist[i],"image.png"))
        #prof1 = Button(prof1frame,image=photolist[i],command=lambda i=i: loadprofile(i),background=col,activebackground=col2,width=200,height=200)
    except:
        try:
            photolist[i] = PhotoImage(file=os.path.join(mainfolpath,"image.png"))
            #prof1 = Button(prof1frame,image=photolist[i],command=lambda i=i: loadprofile(i),background=col,activebackground=col2,width=200,height=200)
        except:
            photolist[i] = VirtualPixel
            #prof1 = Button(prof1frame,text="No image found :(",image=VirtualPixel,command=lambda i=i: loadprofile(i),background=col,activebackground=col2,width=200,height=200)
            #messagebox.showerror("Error", "There was an error while loading a profile image!")

def mainmenu():
    global photolist, img, ADDIMG,folbutton
    photolist = [""]*len(profilelist)
    hideall(mainframe)
    mainframe.config(width=10)
    mainframe.place(relx=0.5,rely=0.45,anchor="c")

    hideall(sidebar)

    sidebar.config(background="white")
    headpanel.config(background="white")
    headpanelborder.config(background="white")

    Label(mainframe,text="Diary keeper",background="white",font=("",26)).pack(side="top")

    folbutton = Button(root,text="Folder",command=mainfolchange,height=1,width=(10),font=("",16))
    folbutton.place(x=(20),y=20)
    #folbutton is placed later in this function after mainframe is given proper width
   
    profiles = Frame(mainframe,background="white",width=40,height=200)
    profiles.pack(side="top",padx=20,pady=20)
    for i in range(len(profilelist)):
        try:
            with open(os.path.join(mainfolpath,profilelist[i],"settings.txt"),"r") as file:
                openedfile = (file.read().split(sep=","))
                col = (openedfile)[2]
                col2 = (openedfile)[3]
                file.close()
        except:
            col = DEFAULT_BUTTON_COLOR
            col2 = DEFAULT_BUTTON_COLOR
            messagebox.showerror("Error", "There was an error while loading a profile! \n"+profilelist[i]+" has a missing settings.txt file")
        


        prof1frame = Frame(profiles,background="white")
        prof1frame.pack(side=LEFT,padx=20,pady=20)
        
        loadphotolist(i)
        
        prof1 = Button(prof1frame,image=photolist[i],command=lambda i=i: loadprofile(i),background=col,activebackground=col2,width=200,height=200)

        #prof1 = Button(prof1frame,image=photolist[i],command=lambda i=i: loadprofile(i),background=col,activebackground=col2)
            #messagebox.showerror("Error", "There was an error while loading a profile images: \n "+str(error))
        

        prof1.pack(side=TOP,padx=10)

        prof1text = Label(prof1frame,text=profilelist[i],background="white")
        prof1text.config(font=("",16))
        prof1text.pack(side="top")



    addprofframe = Frame(profiles,background="white")
    addprofframe.pack(side=LEFT,padx=20,pady=20)

    try: addprof = Button(addprofframe,image=ADDIMG,command=addprofmenu,width=200,height=200)
    except: addprof = Button(addprofframe,image=VirtualPixel,command=addprofmenu,width=200,height=200)
    addprof.pack(side=TOP,padx=10)
    Label(addprofframe,text="Add profile",background="white",font=("",16)).pack(side="top")

    Button(mainframe,text="Quit",command=root.destroy,height=2,width=(20),font=("",16)).pack()

def mainfolchange():
    global mainfolpath,folbutton
    hideall(mainframe)

    folbutton.destroy()
    Label(mainframe,text="Enter new directory",background="white",font=("",26)).pack(side="top")

    entrybox = Entry(mainframe,width=35,font=("",16))
    entrybox.insert(END, (mainfolpath))
    entrybox.pack(side=TOP,pady=20)
    

    Button(mainframe,text="Set folder",command=lambda:setmainfol(entrybox.get()),height=2,width=(40),font=("",16)).pack(pady=5)

    formatframe = Frame(mainframe,width=488,height=66,background=selectedcolour)
    formatframe.pack_propagate(0)
    formatframe.pack(pady=5)

    Button(formatframe,text="Back",command=mainmenu,height=2,width=(19),font=("",16)).pack(side=LEFT)

    Button(formatframe,text="Reset",command=resetmainfol,height=2,width=(19),font=("",16)).pack(side=RIGHT)

def resetmainfol():
    global mainfolpath
    mainfolpath = os.path.join(os.path.expanduser("~"),"diary")
    setprofiles()
    mainfolchange()

def setmainfol(what):
    global mainfolpath
    if what == "od": mainfolpath = r"C:\Users\c.hickinbotham20786\OneDrive - Lutterworth College\Documents\diary"
    else: mainfolpath = what
    setprofiles()
    mainfolchange()

def setbookmarks():
    global bookmarks
    bookmarks = []
    for root, dirs, files in os.walk(os.path.join(mainfolpath,profileloaded,"lists"), topdown=False):
        for file in files:
            bookmarkfile = open(os.path.join(mainfolpath,profileloaded,"lists",file),"r")
            toappend= [file] + (bookmarkfile.read().split(sep=","))
            bookmarks.append(toappend)
               
    try: bookmarks.remove("")
    except: pass

    
def loadprofile(profindex):
    global profileloaded, bookmarks, selectedcolour, buttoncolour, bbgcolour, highlightcol, password, CALSIDE
    try:
        profileloaded = profilelist[profindex]
        
        bookmarks = []
        for root, dirs, files in os.walk(os.path.join(mainfolpath,profileloaded,"lists"), topdown=False):
            for file in files:
                bookmarkfile = open(os.path.join(mainfolpath,profileloaded,"lists",file),"r")
                toappend= [file] + (bookmarkfile.read().split(sep=","))
                bookmarks.append(toappend)
                
        try: bookmarks.remove("")
        except: pass


        settingfile = open(os.path.join(mainfolpath,profileloaded,"settings.txt"),"r")
        settings = (settingfile.read().split(sep=","))
        try: password = settings[0]
        except: password = "NONE"
        try: selectedcolour = settings[1]
        except: selectedcolour = "#FFFFFF"
        try: buttoncolour = settings[2]
        except: buttoncolour = "#EEEEEE"
        try: bbgcolour = settings[3]
        except: bbgcolour = "#EEEEEE"
        try: highlightcol = settings[4]
        except: highlightcol = "#0078d7"
        try: CALSIDE = settings[5]
        except: CALSIDE = 0
    except BaseException as error:
        messagebox.showerror("Error", "There was an error while loading the profile! \n" + str(error))
        return
    
    if password != "NONE":
        try:
            killpasswin()
        except:
            pass
        global passwin
        passwin = Toplevel()
        passwin.resizable(False,False)
        passwin.title("Password Required")
        passwin.configure(background="white")
        passwin.geometry("300x100")  # width x height + x + y

        global passinfo
        passinfo = Label(passwin,text="A password is required to access this profile.")
        passinfo.pack(pady=10)

        passboxframe = Frame(passwin,background="white",)
        passboxframe.pack(padx=20)
        
        Button(passboxframe,text="•",command=lambda: vhentry(passbox),width=2).pack(side=LEFT)
        
        global passbox
        passbox = Entry(passboxframe,width=50)
        passbox.config(show='•')
        passbox.pack(padx=4,pady=4,anchor="c")
        
        Button(passwin,text="Enter",command=checkpass).pack(side=RIGHT,padx=10)
        Button(passwin,text="Cancel",command=killpasswin).pack(side=RIGHT,padx=0)


        passwin.mainloop()
    else:
        login()

passsee = False

def vhentry(box):
    if box.cget("show") == "":
        box.config(show='•')
    else:
        box.config(show='')

def killpasswin():
    global passwin
    passwin.destroy()

def checkpass():
    global passbox, passwin, passinfo, password
    if str(int(''.join(format(ord(i), '08b') for i in passbox.get()),2)*73) == password:
        killpasswin()
        login()
    elif passbox.get() == "":
        passinfo.config(text="Please enter a password")
    else:
        passinfo.config(text="Incorrect password!")
        passbox.delete(0, END)

def login():
    global folbutton
    folbutton.destroy()
    sidebar.config(background=buttoncolour)
    headpanel.config(background=selectedcolour)
    headpanelborder.config(background=buttoncolour)
    profilemenu()
    homemenu()


def profilemenu():
    global passwin, passcwin, homebutton, viewcalendarbutton, bookmarksviewbutton, usettbutton, logoutbutton, searchframe, searchbutton

    hideall(sidebar)
    hideall(mainframe)
    global viewcalendarbutton
    try: killpasscwin(False)
    except: pass
    try: killpasswin()
    except: pass
    mainframe.config(background=selectedcolour)
    root.config(background=selectedcolour)
    mainframe.pack(fill=Y)
    
    profphoto = Label(sidebar,image=photolist[profilelist.index(profileloaded)],background=selectedcolour,width=200,height=200)
    profphoto.pack(pady=20)

    usertitle = Label(sidebar,text=str(profileloaded),background=buttoncolour,font=("",26))
    usertitle.pack(side="top",pady=5,padx=7)

    homebutton = Button(sidebar,text="Home",command= homemenu,height=2,width=(40),font=("",16),background=buttoncolour,activebackground=bbgcolour)
    homebutton.pack(pady=5,padx=7)

    viewcalendarbutton = Button(sidebar,text="Calendar",command=lambda: calendar(),height=2,width=(40),background=buttoncolour,activebackground=bbgcolour,font=("",16))
    viewcalendarbutton.pack(pady=5,padx=7)

    bookmarksviewbutton = Button(sidebar,text="Bookmarks",command=bookmarkview,height=2,width=(40),background=buttoncolour,activebackground=bbgcolour,font=("",16))
    bookmarksviewbutton.pack(pady=5,padx=7)

    usettbutton = Button(sidebar,text="Settings",command=usettings,height=2,width=(19),background=buttoncolour,activebackground=bbgcolour,font=("",16))
    usettbutton.pack(pady=5,side="top",padx=7)

    logoutbutton = Button(sidebar,text="Log out",command=logout,height=2,width=(19),font=("",16),background=buttoncolour,activebackground=bbgcolour)
    logoutbutton.pack(pady=5,side="top",padx=7)

    versiontext = Label(sidebar,text=str(VERSION),background=buttoncolour)
    versiontext.pack(pady=10,side="bottom",padx=7)

    searchframe = Frame(headpanel,background=selectedcolour)
    searchframe.pack(pady=12)
    #searchframe.place(relx=0.5,y=12)

    daystatus = Label(headpanel,text="Today is the "+ str(day_cur) + getdatest(day_cur) +" of " + MONTHLIST[month_cur] + " " + str(year_cur),background=selectedcolour)
    daystatus.place(x=40,y=19)

    global searchbar
    searchbar = Entry(searchframe,selectbackground=highlightcol,font=("",20))
    searchbar.pack(side=LEFT)

    searchbutton =Button(searchframe,text="Search",command=lambda: search(searchbar.get()),background=buttoncolour,activebackground=bbgcolour,font=("",20))
    searchbutton.pack(side=RIGHT,padx=12)

    #print("defined")


def allbuttonsactive():
    global calframe, mainframe, bottomframe, TEMPFILEPATH,entrybox

    try: saveentry(TEMPFILEPATH)
    except: pass
    TEMPFILEPATH = None
    
    #todaysentrybutton.config(state=ACTIVE)
    homebutton["state"] = NORMAL
    viewcalendarbutton["state"] = NORMAL
    bookmarksviewbutton["state"] = NORMAL
    usettbutton["state"] = NORMAL
    logoutbutton["state"] = NORMAL

    
    hideall(calframe)
    calframe.config(width=1)
    calframeborder.config(width=1)

    hideall(bottomframe)
    bottomframe.config(height=1)
    bottomframeborder.config(height=1)

    mainframe.pack(fill=X)


def saveentry(path):
    global entrybox
    #entrybox.edit_modified = False
    if str(entrybox.get(1.0,"end-1c")) != "":
        texttags = entrybox.dump("1.0","end",tag=True,text=True)
        file = ""
        for tag in texttags:
            for item in tag:
                file= file + (item)
                file= file + "©"
            file= file + "®"

        filetowrite = open(path,"w")
        filetowrite.write(str(file))

def loadentry(file):
    if not (file[0:3] == "tag" or file[0:4] == "text"):
        return [("text",file,"1.0")]
    taglist = []
    file = file[0:-1].split("®")
    taggedfile = []
    for tag in file:
        taggedfile.append(tag[0:-1].split("©"))
    return taggedfile



def editentry(year,month,day,fromprof=False):
    global bottomframeborder, bottomframe, TEMPFILEPATH
    allbuttonsactive()
    hideall(mainframe)
    hideall(bottomframe)

    #bottomframe.config(height=100,background=selectedcolour)
    #bottomframeborder.config(height=3,background=buttoncolour)

    global entrybox

    def change_bold():
        entrybox.tag_configure("boldtext",font=entrybox.cget("font")+" bold")
        #entrybox.tag_add("boldtext","sel.first","sel.last")
        if "boldtext" in entrybox.tag_names("sel.first"):
            entrybox.tag_remove("boldtext","sel.first","sel.last")
        else:
            entrybox.tag_add("boldtext","sel.first","sel.last")

    def change_italic():
        #entrybox.tag_remove("boldtext","sel.first","sel.last")
        entrybox.tag_configure("italext",font=entrybox.cget("font")+" italic")
        #entrybox.tag_add("italext","sel.first","sel.last")

        if "italext" in entrybox.tag_names("sel.first"):
            entrybox.tag_remove("italext","sel.first","sel.last")
        else:
            entrybox.tag_remove("boldtext","sel.first","sel.last")
            entrybox.tag_add("italext","sel.first","sel.last")
    
    def change_none(): 
        entrybox.tag_remove("boldtext","sel.first","sel.last")
        entrybox.tag_remove("italext","sel.first","sel.last")
        entrybox.tag_remove("underline","sel.first","sel.last")

    def change_underline():
        entrybox.tag_configure("underline",underline=True)
        #entrybox.tag_add("underline","sel.first","sel.last")
        if "underline" in entrybox.tag_names("sel.first"):
            entrybox.tag_remove("underline","sel.first","sel.last")
        else:
            entrybox.tag_add("underline","sel.first","sel.last")

    def addimagetotext():
        global image,entrybox
        global VirtualPixel
        #f = ""
        f = askopenfile(mode="r",filetypes=[("Image Files","*.png")])

        try: os.makedirs(os.path.join(mainfolpath,profileloaded,"images",(str(year)+"-"+make2dig(month+1)+"-"+make2dig(day)+".txt")))
        except: pass
        image = os.path.join(mainfolpath,profileloaded,"images",(str(year)+"-"+make2dig(month+1)+"-"+make2dig(day)+".txt"),"01.png")

        shutil.copy(f.name,image)



        imginsertwin = Toplevel()
        imginsertwin.title("Diary keeper")
        imginsertwin.configure(background="white")
        imginsertwin.minsize(200, 200)  # width, height

        global imglabel
        imglabel = Label(imginsertwin,image=VirtualPixel,background=selectedcolour)
        imglabel.pack(pady=20)

        def previewimage():
            global previm
            
            previm = PhotoImage(file=os.path.join(mainfolpath,profileloaded,"images",(str(year)+"-"+make2dig(month+1)+"-"+make2dig(day)+".txt"),"01.png"))

            imglabel.config(image=previm)

        def enterimage():
            #with open(os.path.join(mainfolpath,profileloaded,"images",(str(year)+"-"+make2dig(month+1)+"-"+make2dig(day)+".txt"),"01.png"),"w") as img:
            #    img.write(previm)
            entrybox.image_create("current",image=previm)
            imginsertwin.destroy()


        ttk.Combobox(imginsertwin,state="readonly",textvariable=f,width=10,font=("",16)).pack()

        Button(imginsertwin,text="Preview",command=previewimage,width=10,font=("",16)).pack()
        Button(imginsertwin,text="Enter",command=enterimage,width=10,font=("",16)).pack()

        #imginsertwin.mainloop()
        #image = PhotoImage(file=image)
        #entrybox.image_create("current",image=image)

    def debugdump(): 
        print(entrybox.dump("1.0","end",tag=True,text=True,image=True))
        #print(entrybox.dump("1.0","end",all=True))
        r = entrybox.dump("1.0","end",tag=True,text=True,image=True)[0][1]
        print(r)
        print(ImageTk(r).filename)


    toolbar = Frame(mainframe,background=buttoncolour)
    toolbar.pack(fill=X)
    if day == day_cur and month == month_cur and year == year_cur: 
        Label(toolbar,text="Today - "+(str(day)+getdatest(day)+" "+MONTHLIST[month]+" "+str(year)),background=buttoncolour,font=("",26)).pack(side="top",pady=10,padx=15)
    else: 
        Label(toolbar,text=(str(day)+getdatest(day)+" "+MONTHLIST[month]+" "+str(year)),background=buttoncolour,font=("",26)).pack(side="top",pady=10,padx=15)

    toolsbox = Frame(toolbar,background=buttoncolour)
    toolsbox.pack(pady=10)


    Button(toolsbox,background=buttoncolour,activebackground=bbgcolour,font=("",16),text="B",command=change_bold,width=3,height=1).pack(side=LEFT,padx=5)
    Button(toolsbox,background=buttoncolour,activebackground=bbgcolour,font=("",16),text="I",command=change_italic,width=3,height=1).pack(side=LEFT,padx=5)
    Button(toolsbox,background=buttoncolour,activebackground=bbgcolour,font=("",16),text="U",command=change_underline,width=3,height=1).pack(side=LEFT,padx=5)
    Button(toolsbox,background=buttoncolour,activebackground=bbgcolour,font=("",16),text="×",command=change_none,width=3,height=1).pack(side=LEFT,padx=5)
    #Button(toolbar,font=("",16),text="/",command=change_nounderline,width=3,height=1).pack(side=LEFT)
    #Button(mainframe,text="image",command=addimagetotext).pack()
    #Button(mainframe,text="dump",command=debugdump).pack()

    filetoopen = (str(year)+"-"+make2dig(month+1)+"-"+make2dig(day)+".txt")
    try: 
        with open(os.path.join(mainfolpath,profileloaded,filetoopen),"r") as file:
            entry = file.read()
    except FileNotFoundError: 
        entry = ""

    TEMPFILEPATH = os.path.join(mainfolpath,profileloaded,filetoopen)

    #filetags = [('text', 'Some text this bit is bold this bit', '1.0'), ('tagon', 'italext', '1.35'), ('text', ' is italic', '1.35'), ('tagoff', 'italext', '1.45'), ('text', ' thius bit is none.\n', '1.45'), ('text', '\n', '2.0'), ('text', 'hello\n', '3.0'), ('text', '\n', '4.0'), ('tagon', 'boldtext', '5.0'), ('tagon', 'sel', '5.0'), ('text', 'bold', '5.0'), ('tagoff', 'sel', '5.4'), ('tagoff', 'boldtext', '5.4'), ('text', '\n', '5.4'), ('text', 'hi, \n', '6.0')]
    filetags = loadentry(entry)
    entrybox = Text(mainframe,undo=True,maxundo=-1,autoseparators=True, height=35,wrap=WORD,selectbackground=highlightcol,pady=TBOX_PADY,padx=TBOX_PADX,font=("Century 12"))
    entrybox.pack(pady=15)

    loadtotextbox(entrybox,filetags)

    backbutton = Button(toolbar,text="Back",command= lambda: saveandback(os.path.join(mainfolpath,profileloaded,filetoopen),fromprof),height=2,width=(19),background=buttoncolour,activebackground=bbgcolour,font=("",16))
    backbutton.place(x=(5),y=5)

def saveandback(path,fromprof):
    saveentry(path)
    if fromprof: homemenu()
    else: calendar()


def loadtotextbox(entrybox,filetags):
    settoitalic = False
    settobold = False
    setunderline = False

    for i in range(len(filetags)):
        if filetags[i][0] == "text":
            tempinsertcur = entrybox.index("insert")
            entrybox.insert(END,filetags[i][1])
            if settoitalic:
                entrybox.tag_configure("italext",font=entrybox.cget("font")+" italic")
                entrybox.tag_add("italext",tempinsertcur,"end")
            else:
                entrybox.tag_remove("italext",tempinsertcur,"end")
            
            if settobold:
                entrybox.tag_configure("boldtext",font=entrybox.cget("font")+" bold")
                entrybox.tag_add("boldtext",tempinsertcur,"end")
            else:
                entrybox.tag_remove("boldtext",tempinsertcur,"end")

            if setunderline:
                entrybox.tag_configure("underline",underline=True)
                entrybox.tag_add("underline",tempinsertcur,"end")
            else:
                entrybox.tag_remove("underline",tempinsertcur,"end")
                

        elif filetags[i][0] == "tagon":
            if filetags[i][1] == "italext":
                settoitalic = True
            elif filetags[i][1] == "boldtext":
                settobold = True
            elif filetags[i][1] == "underline":
                setunderline = True
        
        elif filetags[i][0] == "tagoff":
            if filetags[i][1] == "italext":
                settoitalic = False
            elif filetags[i][1] == "boldtext":
                settobold = False
            elif filetags[i][1] == "underline":
                setunderline = False

def loadtorawtext(filetags):
    string = ""

    for i in range(len(filetags)):
        if filetags[i][0] == "text":
            string = string + filetags[i][1]
    return string

def make2dig(num):
    if len(str(num)) == 1:
        return "0"+str(num)
    else: return str(num)


def viewentry(year,month,day,frombmmenu=False):
    global bottomframeborder
    global bottomframe  
    hideall(mainframe)
    hideall(bottomframe)

    rendercal(hi=[year,month,day])

    bottomframe.config(height=100,background=selectedcolour)
    bottomframeborder.config(height=3,background=buttoncolour)
    youareseeing = Label(mainframe,text=(str(day)+getdatest(day)+" "+MONTHLIST[month]+" "+str(year)),background=selectedcolour,font=("",26))
    youareseeing.pack(side="top",pady=15)

    filetoopen = (str(year)+"-"+make2dig(month+1)+"-"+make2dig(day)+".txt")
    try: 
        with open(os.path.join(mainfolpath,profileloaded,filetoopen),"r") as file:
            entry = file.read()
    except FileNotFoundError: 
        entry = "No entry found"


    entrybox = Text(mainframe, height=35,wrap=WORD,selectbackground=highlightcol,pady=TBOX_PADY,padx=TBOX_PADX,font=("Century 12"))
    #entrybox.insert(END, (entry))

    if not entry == "No entry found":
        loadtotextbox(entrybox,loadentry(entry))
    else:
        entrybox.insert(END, (entry))
    
    entrybox.config(state=DISABLED,font=("Century 12"))
    entrybox.pack(pady=15)

    #bottomframe = Frame(mainframe,height=200,background="white")
    #bottomframe.pack_propagate(0)
    #bottomframe.pack(side="bottom",fill=X)
    

    formatframe = Frame(bottomframe,width=488,height=66,background=selectedcolour)
    formatframe.pack_propagate(0)
    formatframe.pack(pady=20)

    Button(formatframe,text="Edit",command= lambda: editentry(year,month,day),height=2,width=(19),background=buttoncolour,activebackground=bbgcolour,font=("",16)).pack(side=LEFT)#bookmark(year,month,day,frombmmenu)
    
    editbutton = Button(formatframe,text="Bookmark",command= lambda: listmenu(year,month,day) ,height=2,width=(19),background=buttoncolour,activebackground=bbgcolour,font=("",16))
    for list in bookmarks:
        if str(year)+"-"+make2dig(month)+"-"+make2dig(day) in list:
            editbutton.config(command= lambda: listmenu(year,month,day),background=list[1],activebackground=list[1],text=list[0][0:-4])
    editbutton.pack(side=RIGHT)


    #if (str(year)+"-"+make2dig(month)+"-"+make2dig(day)) in bookmarks:
    #    editbutton = Button(formatframe,text="Unbookmark",command= lambda: unbookmark(year,month,day,frombmmenu),height=2,width=(19),font=("",16),background="cyan",activebackground="cyan")
    #    editbutton.pack(side=RIGHT)
    #else:
    #    editbutton = Button(formatframe,text="Bookmark",command= lambda: bookmark(year,month,day,frombmmenu),height=2,width=(19),background=buttoncolour,activebackground=bbgcolour)
    #    editbutton.config(font=("",16))
    #    editbutton.pack(side=RIGHT)
    
    #if frombmmenu:
    #    exitbutton = Button(bottomframe,text="Back",command=bookmarkview,height=2,width=(40),background=buttoncolour,activebackground=bbgcolour)
    #    exitbutton.config(font=("",16))
    #    exitbutton.pack(pady=5,side=BOTTOM)
    #else:
    #    exitbutton = Button(bottomframe,text="Back",command=calendar,height=2,width=(40),background=buttoncolour,activebackground=bbgcolour)
    #    exitbutton.config(font=("",16))
    #    exitbutton.pack(pady=5,side=BOTTOM)


def listmenu(year,month,day):
    listwin = Toplevel()
    listwin.resizable(False,False)
    listwin.configure(background="white")
    listwin.title("Add to list")
    listwin.geometry("415x500")

    ######
    def myfunction(event):
        canvas.configure(scrollregion=canvas.bbox("all"),width=600,height=1000)

    myframe=Frame(listwin,width=50,height=1000,bd=1,background="white")
    myframe.pack(fill="both")

    canvas=Canvas(myframe,background="white")
    frame=Frame(canvas,background="white")
    myscrollbar=Scrollbar(myframe,orient="vertical",command=canvas.yview)
    canvas.configure(yscrollcommand=myscrollbar.set)

    myscrollbar.pack(side="right",fill="y")
    canvas.pack(side="left")
    canvas.create_window((0,0),window=frame,anchor='nw')
    frame.bind("<Configure>",myfunction)
    ######

    def listitemselected(year,month,day,item,frombmenu=False,indexofbutton=0):
        for list_of_marks in range(len(bookmarks)):
            try:
                #unbookmark(year,month,day,list_of_marks[0])
                bookmarks[list_of_marks].remove(str(year)+"-"+make2dig(month)+"-"+make2dig(day))
            
            except: pass
        NONEBUT.config(state=NORMAL)
        for i in range(len(listoflistbuttons)): listoflistbuttons[i-1].config(state=NORMAL)   
        if not item == "REMOVE":
            bookmark(year,month,day,frombmenu,item)
            listoflistbuttons[indexofbutton].config(state=DISABLED)
        else:
            NONEBUT.config(state=DISABLED)
            updatebookmarkfile()
            viewentry(year,month,day,False)


    
    NONEBUT=Button(frame,command = lambda: listitemselected(year,month,day,item="REMOVE"), text="Remove from list",height=2,width=30,font=("",16))
    NONEBUT.pack(pady=10,padx=10,side="top",fill="both")
    listoflistbuttons = []
    for i in range(len(bookmarks)):
        listoflistbuttons.append(Button(frame,command=lambda ii=i: listitemselected(year,month,day,item=bookmarks[ii][0],indexofbutton=ii), text=str(bookmarks[i][0][0:-4]),height=2,width=30,font=("",16),activebackground=bookmarks[i][1],background=bookmarks[i][1]))
        listoflistbuttons[i].pack(pady=10,padx=10,side="top",fill="both")

    

def bookmark(year,month,day,frombmenu,file="bookmarks.txt"):
    global bookmarks
    for item in bookmarks:
        if item[0] == file: bookmarks[bookmarks.index(item)].append(str(year)+"-"+make2dig(month)+"-"+make2dig(day))

    #bookmarks.append(str(year)+"-"+make2dig(month)+"-"+make2dig(day))
    updatebookmarkfile()
    viewentry(year,month,day,frombmenu)

def unbookmark(year,month,day,frombmenu,file="bookmarks.txt"):
    global bookmarks
    for item in bookmarks:
        if item[0] == file: bookmarks[bookmarks.index(item)].remove(str(year)+"-"+make2dig(month)+"-"+make2dig(day))

    #bookmarks.remove(str(year)+"-"+make2dig(month)+"-"+make2dig(day))
    #print(((bookmarks.split(sep=",")).remove((str(day))+"-"+str(month)+"-"+str(year))))
    #bookmarksfile.write(str((bookmarks.split(sep=",")).remove((str(day))+"-"+str(month)+"-"+str(year))))
    updatebookmarkfile()
    viewentry(year,month,day,frombmenu)

def usettings():
    global buttoncolour, selectedcolour, bbgcolour, usettbutton
    allbuttonsactive()
    hideall(mainframe)

    usettbutton.config(state=DISABLED)

    Label(mainframe,text=("User Settings"),background=selectedcolour,font=("",26)).pack(side="top",pady=5)

    settingsframe = Frame(mainframe,background=selectedcolour)
    settingsframe.pack()

    setcolourframe = Frame(settingsframe,background=buttoncolour)
    setcolourframe.pack(side=RIGHT,padx=30,pady=30,ipady=20,ipadx=25)
    Label(setcolourframe,text=("Colour Settings"),background=buttoncolour,font=("",26)).pack(pady=5)

    formatframe = Frame(setcolourframe,width=488,height=66,background=buttoncolour)
    formatframe.pack_propagate(0)
    formatframe.pack(pady=5)

    Button(formatframe,font=("",16),text="Background colour",command=lambda: colourselect("bg",oldcol=selectedcolour),height=2,width=(28),background=buttoncolour,activebackground=bbgcolour).pack(side=LEFT)
    Button(formatframe,font=("",16),text="Reset",command=lambda: colourselect("bg",True),height=2,width=(10),background=buttoncolour,activebackground=bbgcolour).pack(side=RIGHT)

    formatframe = Frame(setcolourframe,width=488,height=66,background=buttoncolour)
    formatframe.pack_propagate(0)
    formatframe.pack(pady=5)

    Button(formatframe,font=("",16),text="Button colour",command=lambda: colourselect("bu",oldcol=buttoncolour),height=2,width=(28),background=buttoncolour,activebackground=bbgcolour).pack(side=LEFT)
    Button(formatframe,font=("",16),text="Reset",command=lambda: colourselect("bu",True),height=2,width=(10),background=buttoncolour,activebackground=bbgcolour).pack(side=RIGHT)

    formatframe = Frame(setcolourframe,width=488,height=66,background=buttoncolour)
    formatframe.pack_propagate(0)
    formatframe.pack(pady=5)

    Button(formatframe,font=("",16),text="Pressed Button colour",command=lambda: colourselect("ab",oldcol=bbgcolour),height=2,width=(28),background=buttoncolour,activebackground=bbgcolour).pack(side=LEFT)
    Button(formatframe,font=("",16),text="Reset",command=lambda: colourselect("ab",True),height=2,width=(10),background=buttoncolour,activebackground=bbgcolour).pack(side=RIGHT)

    formatframe = Frame(setcolourframe,width=488,height=66,background=buttoncolour)
    formatframe.pack_propagate(0)
    formatframe.pack(pady=5)

    Button(formatframe,font=("",16),text="Hilight colour",command=lambda: colourselect("hi",oldcol=highlightcol),height=2,width=(28),background=buttoncolour,activebackground=bbgcolour).pack(side=LEFT)
    Button(formatframe,font=("",16),text="Reset",command=lambda: colourselect("hi",True),height=2,width=(10),background=buttoncolour,activebackground=bbgcolour).pack(side=RIGHT)


    accountsettingsframe = Frame(settingsframe,background=buttoncolour)
    accountsettingsframe.pack(side=RIGHT,padx=30,pady=30,ipady=20,ipadx=25)

    Label(accountsettingsframe,image=photolist[profilelist.index(profileloaded)],background=buttoncolour,width=200,height=200).pack(pady=20)
    Button(accountsettingsframe,text="i",background=buttoncolour,activebackground=bbgcolour,command=photoinfo,width=2).place(x=(15),y=15)

    hasphoto=False
    for root, dirs, files in os.walk(os.path.join(mainfolpath,profileloaded), topdown=False):
        for file in files: 
            if file == "image.png": hasphoto=True

    if not hasphoto:
        Button(accountsettingsframe,font=("",16),text="Add icon",command=photochange,height=2,width=(40),background=buttoncolour,activebackground=bbgcolour).pack(pady=5)
    else:
        formatframe = Frame(accountsettingsframe,width=488,height=66,background=buttoncolour)
        formatframe.pack_propagate(0)
        formatframe.pack(pady=5)

        Button(formatframe,font=("",16),text="Change icon",command=photochange,height=2,width=(19),background=buttoncolour,activebackground=bbgcolour).pack(side=LEFT)
        Button(formatframe,font=("",16),text="Remove icon",command=lambda:photochange("r"),height=2,width=(19),background=buttoncolour,activebackground=bbgcolour).pack(side=RIGHT)
    #####
    
    if password == "NONE":
        Button(accountsettingsframe,font=("",16),text="Add password",command=lambda:passchange("add"),height=2,width=(40),background=buttoncolour,activebackground=bbgcolour).pack(pady=5)
    else:
        formatframe = Frame(accountsettingsframe,width=488,height=66,background=selectedcolour)
        formatframe.pack_propagate(0)
        formatframe.pack(pady=5)

        Button(formatframe,font=("",16),text="Change password",command=passchange,height=2,width=(19),background=buttoncolour,activebackground=bbgcolour).pack(side=LEFT)
        Button(formatframe,font=("",16),text="Remove password",command=lambda:passchange("remove"),height=2,width=(19),background=buttoncolour,activebackground=bbgcolour).pack(side=RIGHT)

    formatframe = Frame(setcolourframe,width=488,height=66,background=buttoncolour)
    formatframe.pack_propagate(0)
    formatframe.pack(pady=5)

    global rcbut,lcbut,CALSIDE
    lcbut = Button(formatframe,font=("",16),text="Left",command=lambda: calside(1),height=2,width=(10),background=buttoncolour,activebackground=bbgcolour)
    lcbut.pack(side=LEFT)
    rcbut = Button(formatframe,font=("",16),text="Right",command=lambda: calside(0),height=2,width=(10),background=buttoncolour,activebackground=bbgcolour)
    rcbut.pack(side=RIGHT)
    if CALSIDE == 1: 
        lcbut.config(state=DISABLED)
    else:
        rcbut.config(state=DISABLED)

    Label(formatframe,text="Calendar display side",font=("",16),background=buttoncolour,height=3).pack(side=TOP)

def calside(i):
    global rcbut,lcbut,CALSIDE
    CALSIDE = i
    if i == 1: 
        lcbut.config(state=DISABLED)
        rcbut.config(state=NORMAL)
    else:
        rcbut.config(state=DISABLED)
        lcbut.config(state=NORMAL)

def photoinfo(): messagebox.showinfo("Info","Profile images are 200x200 pixel png images, if an image larger than that is selected, the middle 200x200 area will be used")

def photochange(i="a"):
    if i == "r": 
        #f = open(os.path.join(mainfolpath,"image.png"),"r")
        os.remove(os.path.join(mainfolpath,profileloaded,"image.png"))
        loadphotolist(profilelist.index(profileloaded))
        profilemenu()
        usettings()
        return
    else: f = askopenfile(mode="r",filetypes=[("Image Files","*.png")])
    
    if f.name[-4:-1] + f.name[-1] == ".png": 
        pfp = os.path.join(mainfolpath,profileloaded,"image.png")
        shutil.copy(f.name,pfp)
        loadphotolist(profilelist.index(profileloaded))
        profilemenu()
        usettings()



def colourselect(variable,towhite=False,tomenu=False,oldcol=None):
    global buttoncolour, selectedcolour, bbgcolour, highlightcol, mainframe
    if towhite == False:
        askedcol = askcolor(oldcol)[1]
    elif variable == "bu":
        askedcol = DEFAULT_BUTTON_COLOR
    elif variable == "ab":
        askedcol = buttoncolour
    elif variable == "bg":
        askedcol = "#ffffff"
    elif variable == "hi":
        askedcol = "#0078d7"

    if askedcol is None: return
    if variable == "ab":
        bbgcolour = askedcol
    elif variable == "bu":
        buttoncolour = askedcol
    elif variable == "bg":
        selectedcolour = askedcol
        mainframe.config(background=selectedcolour)
        root.config(background=selectedcolour)
    elif variable == "hi":
        highlightcol = askedcol

    if not tomenu:
        updatesettingskfile()
    else:
        mainframe.config(background="white")
        root.config(background="white")
    setbarcolours()
    usettings()

def passchange(mode="change"):
    global passcwin, passbox1, passbox2, passbox3
    
    try: killpasscwin()
    except: pass
    passcwin = Toplevel()
    passcwin.resizable(False,False)
    passcwin.configure(background="white")
    if mode == "change":
        passcwin.title("Change password")
        passcwin.geometry("300x250")
    elif mode == "remove":
        passcwin.title("Remove password")
        passcwin.geometry("300x150")
    elif mode == "add":
        passcwin.title("Add password")
        passcwin.geometry("300x200")

    global passcinfo

    passboxgrid = Frame(passcwin,background="white",)
    passboxgrid.pack(padx=20)
    passboxgrid.columnconfigure(1)
    passboxgrid.rowconfigure(3)
##########
    if not "add" == mode:
        passcinfo = Label(passboxgrid,text="Enter your old password",background="white")
        passcinfo.grid(row = 1, column = 1, sticky = W, pady = 2,padx=30)

        viewcharicterbutton = Button(passboxgrid,text="•",command=lambda: vhentry(passbox1),width=2)
        viewcharicterbutton.grid(row = 2, column = 0, sticky = W, pady = 2,padx=2)

        passbox1 = Entry(passboxgrid,width=35,show='•')
        passbox1.grid(row = 2, column = 1, sticky = W, pady = 2,padx=2)
##########
    if not "remove" == mode:
        passcinfo = Label(passboxgrid,text="Enter your new password",background="white")
        passcinfo.grid(row = 3, column = 1, sticky = W, pady = 2,padx=30)

        viewcharicterbutton = Button(passboxgrid,text="•",command=lambda: vhentry(passbox2),width=2)
        viewcharicterbutton.grid(row = 4, column = 0, sticky = W, pady = 2,padx=2)
    
        passbox2 = Entry(passboxgrid,width=35,show='•')
        passbox2.grid(row = 4, column = 1, sticky = W, pady = 2,padx=2)
#########
        passcinfo = Label(passboxgrid,text="Enter your new password again",background="white")
        passcinfo.grid(row = 5, column = 1, sticky = W, pady = 2,padx=10)

        viewcharicterbutton = Button(passboxgrid,text="•",command=lambda: vhentry(passbox3),width=2)
        viewcharicterbutton.grid(row = 6, column = 0, sticky = W, pady = 2,padx=2)
    
        passbox3 = Entry(passboxgrid,width=35,show='•')
        passbox3.grid(row = 6, column = 1, sticky = W, pady = 2,padx=2)
#########
    passcinfo = Label(passboxgrid,text="",background="white")
    passcinfo.grid(row = 7, column = 1, sticky = W, pady = 2,padx=0)


    if mode == "change":
        yezbut = Button(passcwin,text="Enter",command=lambda: checkpasschange(passbox1.get(),passbox2.get(),passbox3.get()))
    elif mode == "add":
        yezbut = Button(passcwin,text="Enter",command=lambda: checkpassadd(passbox2.get(),passbox3.get()))
    elif mode == "remove":
        yezbut = Button(passcwin,text="Enter",command=lambda: checkpassremv(passbox1.get()))
    
    yezbut.pack(side=RIGHT,padx=10)
    Button(passcwin,text="Cancel",command=killpasscwin).pack(side=RIGHT,padx=0)

    passcwin.mainloop()

def killpasscwin(spawnusettings=True):
    global passcwin
    passcwin.destroy()
    if spawnusettings: usettings()

def checkpassadd(new,new2):
    global password
    if new == "" or new2 == "":
            passcinfo.config(text="Password canot be blank!")
            return
    if "," in new: 
        messagebox.showerror("Error","Passwords cannot contain commas (stop trying to break my code :c)")
        return
    if new == new2:
        password = str(int(''.join(format(ord(i), '08b') for i in new),2)*73)
        updatesettingskfile()
        killpasscwin()
    else:
        passcinfo.config(text="passwords dont match")

def checkpassremv(old):
    global password
    if old == password:
        password = "NONE"
        updatesettingskfile()
        killpasscwin()
    else:
        passcinfo.config(text="Incorrect password!")

def checkpasschange(old,new,new2):
    global password
    if old == "" or new == "" or new2 == "":
            passcinfo.config(text="One or more of your boxes is empty")
            return
    if "," in new: 
        messagebox.showerror("Error","Passwords cannot contain commas (stop trying to break my code :c)")
        return
    if new == new2:
        if old == password:
            password = str(int(''.join(format(ord(i), '08b') for i in new),2)*73)
            updatesettingskfile()
            killpasscwin()
        else:
            passcinfo.config(text="password wrong")
    else:
        passcinfo.config(text="passwords dont match")

def rendercal(hi=[0,0,0]):
    global calwidgets
    daynum = datetime.date(year=year_sel, month=month_sel+1, day=1).weekday()
    if daynum <= 4:
        PREDAYS = daynum + 2
    else:
        PREDAYS= daynum - 5
    
    daysinmonth = monthrange(year_sel,month_sel+1)[1] +1


    #hideall(calendargrid)

    if len(calendargrid.winfo_children()) == 0:
        calwidgets = [[""] * 7 for i in range(7)]

        for i in range(7):
            days = Label(calendargrid,text=(DAYSTR[(2*i)]+DAYSTR[(2*i)+1]))
            days.grid(row=0,column=i)
            if not (i == 0 or i == 1):
                days.config(background="#DDDDDD")

        for i in range(6):
            for ii in range(7):
                calwidgets[i][ii] = (Button(calendargrid,width=2, height=1))
                calwidgets[i][ii].grid(row = i+1, column = ii, sticky = W, pady = 2,padx=2)




    for i in range(6):
        for ii in range(7):
            dayid = (0-PREDAYS)+1+ii+(7*i)
            if dayid < daysinmonth and dayid > 0:
                #buttonc = Button(calendargrid,width=2, height=1,text=str(dayid),command=lambda dayid=dayid:viewentry(year_sel,month_sel,(dayid)))
                #buttonc.grid(row = i+1, column = ii, sticky = W, pady = 2,padx=2)
                calwidgets[i][ii].config(text=str(dayid),state=NORMAL,command=lambda dayid=dayid:viewentry(year_sel,month_sel,(dayid)),background=DEFAULT_BUTTON_COLOR,activebackground=DEFAULT_BUTTON_COLOR,font=tkFont.Font(family=('Segoe UI'),weight="normal",size=9))

                if [year_sel,month_sel,dayid] == hi:
                    calwidgets[i][ii].config(font=tkFont.Font(weight="bold",size=9))
                if year_cur < year_sel:
                    calwidgets[i][ii].config(background="#BBBBBB",state=DISABLED)
                elif dayid == day_cur and month_sel == month_cur and year_sel == year_cur:
                    calwidgets[i][ii].config(background="yellow",activebackground="yellow")
                #elif str(year_sel)+"-"+make2dig(month_sel)+"-"+make2dig(dayid) in bookmarks:
                #    calwidgets[i][ii].config(background="cyan",activebackground="cyan")
                elif year_cur > year_sel or month_sel < month_cur: pass
                elif dayid > day_cur or month_sel > month_cur:
                    calwidgets[i][ii].config(background=("#BBBBBB"),state=DISABLED)

                
                for list in bookmarks:
                    if str(year_sel)+"-"+make2dig(month_sel)+"-"+make2dig(dayid) in list:
                        calwidgets[i][ii].config(background=list[1],activebackground=list[1])
            else:
                calwidgets[i][ii].config(state=DISABLED,background="gray",text="")
                #Button(calendargrid,state=DISABLED,background="gray",width=2, height=1).grid(row = i+1, column = ii, sticky = W, pady = 2,padx=2)

def calendar():
    global calframe, calframeborder, selectedcolour, PREDAYS, viewcalendarbutton
    allbuttonsactive()
    hideall(mainframe)
    hideall(calframe)

    if CALSIDE:
        calframe.pack(side=LEFT,fill=Y)
        calframeborder.pack(side=LEFT,fill=Y)
    else:
        calframe.pack(side=RIGHT,fill=Y)
        calframeborder.pack(side=RIGHT,fill=Y)
    viewcalendarbutton.config(state=DISABLED)

    calframe.config(width=350,background=selectedcolour)
    calframeborder.config(width=3,background=buttoncolour)


    Frame(calframe,background=selectedcolour,height=100).pack()
    navgrid = Frame(calframe,background=selectedcolour)
    navgrid.columnconfigure(3)
    navgrid.rowconfigure(2)
    navgrid.pack()

    prevmonth = Button(navgrid,text="<",command=lambda: month_change(-1),background=buttoncolour,activebackground=bbgcolour,width=2, height=1)
    prevmonth.grid(row = 1, column = 1, sticky = W, pady = 2,padx=2)
    #if month_sel == 0:
    #    prevmonth.config(background="grey",state=DISABLED)

    caltitle = Label(navgrid,text=(MONTHLIST[month_sel]),background=selectedcolour,width=10,font=("",26))
    caltitle.grid(row = 1, column = 2, sticky = W, pady = 2,padx=2)


    Button(navgrid,text=">",command=lambda: month_change(1),background=buttoncolour,activebackground=bbgcolour,width=2, height=1).grid(row = 1, column = 3, sticky = W, pady = 2,padx=2)
    #if month_sel == 11:
    #    nextmonth.config(background="grey",state=DISABLED)

    ################
    Button(navgrid,text="<",command=lambda: year_change(-1),background=buttoncolour,activebackground=bbgcolour,width=2, height=1).grid(row = 0, column = 1, sticky = W, pady = 2,padx=2)

    yeartitle = Label(navgrid,text=(str(year_sel)),background=selectedcolour,width=10,font=("",26))
    yeartitle.grid(row = 0, column = 2, sticky = W, pady = 2,padx=2)

    Button(navgrid,text=">",command=lambda:year_change(1),background=buttoncolour,activebackground=bbgcolour,width=2, height=1).grid(row = 0, column = 3, sticky = W, pady = 2,padx=2)
    ################

    daynum = datetime.date(year=year_sel, month=month_sel+1, day=1).weekday()
    if daynum <= 4:
        PREDAYS = daynum + 2
    else:
        PREDAYS= daynum - 5

    daysinmonth = monthrange(year_sel,month_sel+1)[1] +1

    global calendargrid
    calendargrid = Frame(calframe,background=selectedcolour)
    calendargrid.columnconfigure(6)
    calendargrid.rowconfigure(6)
    calendargrid.pack(pady=20)

    rendercal()

    def year_change(by):
        global year_sel
        year_sel = year_sel + by
        yeartitle.config(text=year_sel)
        rendercal()

    def month_change(by):
        global month_sel
        global year_sel
        if (by == 1 and not month_sel == 11) or (by == -1 and not month_sel == 0):
            month_sel = month_sel + by
        else:
            month_sel = int((11.5 + by/2) % 12)
            year_sel = year_sel + by
        caltitle.config(text=MONTHLIST[month_sel])
        yeartitle.config(text=year_sel)
        rendercal()
    
    def currentdaypls():
        global month_sel
        global year_sel
        viewentry(year_cur,month_cur,day_cur)
        if month_sel == month_cur and year_sel == year_cur: return
        month_sel = month_cur
        year_sel  = year_cur
        caltitle.config(text=MONTHLIST[month_sel])
        yeartitle.config(text=year_sel)
        rendercal(daysinmonth)


    Button(calframe,text="Go to today",command=currentdaypls,height=2,width=(20),background=buttoncolour,activebackground=bbgcolour,font=("",16)).pack(pady=5)

    if len(mainframe.winfo_children()) == 0: Label(mainframe,text="Select an entry to view",font=("",16),background=selectedcolour).pack(pady=300)

def enablelistbuttons():
    global listbuttons
    for i in listbuttons:
        i.config(state=NORMAL)

def createlist():
    listname = input() + ".txt"
    with open(os.path.join(mainfolpath,profileloaded,"lists",listname),"w") as file:
        file.write("#FFFFFF")
    setbookmarks()
    bookmarkview()


def bookmarkview():
    global bookmarks, bookmarksviewbutton, listbuttons
    allbuttonsactive()
    hideall(mainframe)

    bookmarksviewbutton.config(state=DISABLED)

    buttonlistframe = Frame(mainframe,height=20,background=selectedcolour)
    buttonlistframe.pack(side=TOP,fill=X)

    listbuttons = []
    listbuttons.append(Button(buttonlistframe,width=15,height=2,background=buttoncolour,activebackground=bbgcolour,font=("",16),text="All",command=lambda: switchlist(0)))
    #listbuttons.append(Button(buttonlistframe,width=15,height=2,background=buttoncolour,activebackground=bbgcolour,font=("",16),text="Bookmarks",command=lambda: switchlist(1)))
    for i in range(len(bookmarks)):
        listbuttons.append(Button(buttonlistframe,width=15,height=2,background=buttoncolour,activebackground=bbgcolour,font=("",16),text=bookmarks[i][0][0:-4],command=lambda i=i: switchlist(i+1)))
    for i in range(len(listbuttons)): listbuttons[i].pack(side=LEFT,pady=10,padx=10)

    Button(buttonlistframe,width=5,height=2,background=buttoncolour,activebackground=bbgcolour,font=("",16),text="+",command=lambda: createlist()).pack(side=LEFT,pady=10,padx=10)
    Button(buttonlistframe,width=5,height=2,background=buttoncolour,activebackground=bbgcolour,font=("",16),text="⛭",command=lambda: switchlist(0)).pack(side=RIGHT,pady=10,padx=10)

    lab = Label(mainframe,text=(""),font=("",26),background=selectedcolour)
    lab.pack(side="top")

    ######
    def myfunction(event):
        canvas.configure(scrollregion=canvas.bbox("all"),width=600,height=1000)

    myframe=Frame(mainframe,width=50,height=1000,bd=1,background="white")
    myframe.pack(pady=50)

    canvas=Canvas(myframe,background="white")
    frame=Frame(canvas,background="white")
    myscrollbar=Scrollbar(myframe,orient="vertical",command=canvas.yview)
    canvas.configure(yscrollcommand=myscrollbar.set)

    myscrollbar.pack(side="right",fill="y")
    canvas.pack(side="left")
    canvas.create_window((0,0),window=frame,anchor='nw')
    frame.bind("<Configure>",myfunction)
    ######

    r = Frame(mainframe,width=400,height=400,background="white")
    r.pack(pady=200)


    def switchlist(indexx):
        global bookmarks
        print(indexx)
        print(bookmarks)

        enablelistbuttons()
        listbuttons[indexx].config(state=DISABLED)
        hideall(frame)

        if indexx == 0:
            for root, dirs, files in os.walk(os.path.join(mainfolpath,profileloaded), topdown=False):
                for file in files:
                    if file[4] == "-":
                        day = int(file[8:10])
                        month = int(file[5:7])
                        year = int(file[0:4])
                        try: 
                            with open(os.path.join(mainfolpath,profileloaded,file),"r") as file2:
                                fileraw = loadtorawtext(loadentry(file2.read()))
                                prev = fileraw[0:30]
                                if "\n" in prev:
                                    prev = prev[0:prev.index("\n")]
                                if not prev == fileraw: prev = prev + "..."

                        except FileNotFoundError: 
                            prev = "No entry found!"

                        labell = (make2dig(day)+"/"+str(month)+"/"+str(year))
                        bookmarkbutton = Button(frame,command=lambda year=year,day=day,month=month: viewentrywithcalendar(year,month-1,day),height=2,width=(48),text=labell+"\n"+prev,background=buttoncolour,activebackground=bbgcolour)
                        bookmarkbutton.config(font=("",16))
                        bookmarkbutton.pack(pady=5,padx=5)

            if len(frame.winfo_children()) == 0:
                Label(frame,text=("You have no entries :("),background="white",anchor="center",font=("",16)).pack(side=TOP,padx=200,pady=180)

            lab.config(text="All Entries")
        else:
            print(bookmarks)
            print(bookmarks[indexx-1][1:len(bookmarks[indexx-1])])
            bookmarkssorted = bookmarks[indexx-1][2:len(bookmarks[indexx-1])]
            print(bookmarkssorted)
            bookmarkssorted.sort()
            print(bookmarkssorted)
            #bookmarkssorted = bookmarkssorted[::-1]
            print(len(bookmarkssorted) > 0)
            if len(bookmarkssorted) > 0:
                for entry1 in bookmarkssorted:
                    print(entry1)
                    if entry1 != "":
                        try:
                            day = int(entry1[8:10])
                            month = int(entry1[5:7])
                            year = int(entry1[0:4])
                        except: print("An entry failed to load")
                        filetoopen = (str(year)+"-"+make2dig(month+1)+"-"+make2dig(day)+".txt")
                        try: 
                            with open(os.path.join(mainfolpath,profileloaded,filetoopen),"r") as file:
                                fileraw = loadtorawtext(loadentry(file.read()))
                                prev = fileraw[0:30]
                                if "\n" in prev:
                                    prev = prev[0:prev.index("\n")]
                                if not prev == fileraw: prev = prev + "..."
                        except FileNotFoundError: 
                            prev = "No entry found!"

                        labell = (make2dig(day)+"/"+str(month+1)+"/"+str(year))
                        bookmarkbutton = Button(frame,command=lambda year=year,day=day,month=month: viewentrywithcalendar(year,month,day),height=2,width=(48),text=labell+"\n"+prev,background=buttoncolour,activebackground=bbgcolour)
                        bookmarkbutton.config(font=("",16))
                        bookmarkbutton.pack(pady=5,padx=5)
                lab.config(text="Bookmarks")
            else:
                Label(frame,text=("You have no bookmarks :("),background="white",anchor="center",font=("",16)).pack(side="top",padx=180,pady=180)
                lab.config(text="Bookmarks")

    
    switchlist(0)

createwithpass = False

def addprofmenu(inuserbox="",createwithpass=False):
    hideall(mainframe)
    global userboxnew, passboxnew, passboxnew2, newviewcharicterbutton, newviewcharicterbutton2, folbutton
    folbutton.destroy()

    addptitle = Label(mainframe,text=("Add Profile"),font=("",26),background="white")
    addptitle.pack(side="top",pady=20)

    addptitle = Label(mainframe,text=("Enter profile name"),font=("",16),background="white")
    addptitle.pack(side="top")

    userboxnew = Entry(mainframe,font=("",16),width=35)
    userboxnew.insert(END, (inuserbox))
    userboxnew.pack(side=TOP,pady=5)


    if createwithpass:
        addptitle = Label(mainframe,text=("Enter profile password"),font=("",16),background="white")
        addptitle.pack(side="top")


        addgrid1 = Frame(mainframe,background="white")
        addgrid1.columnconfigure(1)
        addgrid1.pack()
        newviewcharicterbutton = Button(addgrid1,text="•",command=lambda: vhentry(passboxnew),width=2)
        #newviewcharicterbutton.config(font=("",16))
        newviewcharicterbutton.pack(side=LEFT)
        passboxnew = Entry(addgrid1,font=("",16),width=33)
        passboxnew.pack(side=TOP,pady=5)

        addptitle = Label(mainframe,text=("Enter password again"),font=("",16),background="white")
        addptitle.pack(side="top")

        addgrid2 = Frame(mainframe,background="white")
        addgrid2.columnconfigure(1)
        addgrid2.pack()
        newviewcharicterbutton2 = Button(addgrid2,text="•",command=lambda: vhentry(passboxnew2),width=2)
        #newviewcharicterbutton2.config(font=("",16))
        newviewcharicterbutton2.pack(side=LEFT)
        passboxnew2 = Entry(addgrid2,width=33)
        passboxnew2.config(font=("",16))
        passboxnew2.pack(side=TOP,pady=5)

        passboxnew2.config(show='•')
        passboxnew.config(show='•')
    
    padframe = Frame(mainframe)
    padframe.pack(pady=10)

    formatframe = Frame(mainframe,width=488,height=66,background=selectedcolour)
    formatframe.pack_propagate(0)
    formatframe.pack(pady=5)

    Button(formatframe,text="Create Profile",command=createprofile,height=2,width=(19),font=("",16)).pack(pady=0,side= LEFT)

    if createwithpass:
        Button(formatframe,text="Remove password",command=lambda:addprofmenu(inuserbox=userboxnew.get(),createwithpass=False),height=2,width=(19),font=("",16)).pack(pady=0,side=RIGHT)
    else: 
        Button(formatframe,text="Require password",command=lambda:addprofmenu(inuserbox=userboxnew.get(),createwithpass=True),height=2,width=(19),font=("",16)).pack(pady=0,side=RIGHT)

    Button(mainframe,text="Cancel",command=mainmenu,height=2,width=(40),font=("",16)).pack(pady=5)

def createprofile():
    global userboxnew, passboxnew, mainfolpath
    try: 
        if passboxnew.get() == "": 
            messagebox.showerror("Error","Passwords cannot be blank!")
            return
        if "," in passboxnew.get(): 
            messagebox.showerror("Error","Passwords cannot contain commas (stop trying to break my code :c)")
            return
    except: pass

    try:
        os.makedirs(os.path.join(mainfolpath,userboxnew.get()))
        os.makedirs(os.path.join(mainfolpath,userboxnew.get(),"images"))
        os.makedirs(os.path.join(mainfolpath,userboxnew.get(),"lists"))
    except: 
        messagebox.showerror("Error","New profiles cannot have the same name as existing profiles!")
        return
    with open(os.path.join(mainfolpath,userboxnew.get(),"lists","bookmarks.txt"),"w") as file:
        file.write("#FFFFFF")
    with open(os.path.join(mainfolpath,userboxnew.get(),"settings.txt"),"w") as file:
        if not createwithpass:
            file.write("NONE,#FFFFFF," + DEFAULT_BUTTON_COLOR + "," + DEFAULT_BUTTON_COLOR)
        else:
            file.write(str(int(''.join(format(ord(i), '08b') for i in passboxnew.get()),2)*73) + ",#FFFFFF," + DEFAULT_BUTTON_COLOR + "," + DEFAULT_BUTTON_COLOR)


    setprofiles()
    mainmenu()

def getdatest(day):
    if len(str(day)) == 2 and str(day)[0] == "1":
        return "th"
    elif str(day)[-1] == "1":
        return "st"
    elif str(day)[-1] == "2":
        return "nd"
    elif str(day)[-1] == "3":
        return "rd"
    else: return "th"

def viewentrywithcalendar(i,ii,iii):
    allbuttonsactive()
    viewcalendarbutton.config(state=DISABLED)

    calendar()
    viewentry(i,ii,iii)

def homemenu():
    global entrybox, memoriesframe, memoryindexframe
    allbuttonsactive()
    homebutton.config(state=DISABLED)

    hideall(mainframe)

    homeframe = Frame(mainframe,background=selectedcolour)
    homeframe.pack(side=TOP)

    filetoopen = (str(year_cur)+"-"+make2dig(month_cur+1)+"-"+make2dig(day_cur)+".txt")
    try: 
        with open(os.path.join(mainfolpath,profileloaded,filetoopen),"r") as file:
            entry = file.read()
    except FileNotFoundError: 
        entry = ""

    formatframe = Frame(homeframe,width=488,height=500,background=buttoncolour)
    #formatframe.pack_propagate(0)
    formatframe.pack(anchor=W,side=LEFT,pady=20,padx=40,fill=Y,expand=True,ipady=10)

    formatframe2 =Frame(formatframe,background=buttoncolour)
    formatframe2.pack(fill=X,expand=True,side=BOTTOM)

    editbutton = Button(formatframe2,text="Edit",command= lambda: editentry(year_cur,month_cur,day_cur,fromprof=True),height=2,width=(19),font=("",16),background=buttoncolour,activebackground=bbgcolour)
    editbutton.pack(side=BOTTOM,pady=20)

    Label(formatframe,text=filetoopen[0:-4],font=("",26),background=buttoncolour).pack(pady=10)

    entrybox = Text(formatframe, height=100,wrap=WORD,selectbackground=highlightcol,pady=TBOX_PADY,padx=TBOX_PADX,font=("Century 12"))
    if not entry == "":
        loadtotextbox(entrybox,loadentry(entry))
    else:
        entrybox.insert(END, (entry))
    entrybox.config(state=DISABLED)
    entrybox.pack(pady=15,padx=20)

    dateframe = Frame(homeframe,width=400,height=400,background=buttoncolour)
    dateframe.pack_propagate(0)
    dateframe.pack(anchor=E,side=TOP,padx=20,pady=20,ipady=10,ipadx=10)

    Label(dateframe,font=("",26),background=buttoncolour,text=datetime.datetime.now().strftime("%A")).pack(pady=10)
    Label(dateframe,font=("",150),background=buttoncolour,text=day_cur).pack(pady=25)
    Label(dateframe,font=("",26),background=buttoncolour,text=getdatest(day_cur)).place(x=260,y=120)

    Label(dateframe,font=("",26),background=buttoncolour,text=MONTHLIST[month_cur]+" "+str(year_cur)).pack(pady=10,side=BOTTOM)


    memoriesframe = Frame(homeframe,width=400,height=400,background=buttoncolour)
    memoriesframe.pack_propagate(0)
    memoriesframe.pack(anchor=E,side=BOTTOM,padx=20,pady=20,ipady=10,ipadx=10)

    global lefbut, rigbut

    rigbut = Button(memoriesframe,command=lambda: loadmem(1),text=">",width=2)
    rigbut.pack(side=RIGHT,padx=10)
    lefbut = Button(memoriesframe,command=lambda: loadmem(-1),text="<",width=2)
    lefbut.pack(side=LEFT,padx=10)

    memoryindexframe = Frame(memoriesframe,width=400,height=400,background=buttoncolour)
    memoryindexframe.pack(side=TOP,pady=10)

    loadmem(0)


memoryindex=0

def loadmem(num):
    global memoryindex, lefbut, rigbut
    memories = []
    hideall(memoryindexframe)
    

    for i in range(1,4):
        try:
            open(os.path.join(mainfolpath,profileloaded,(str(year_cur-i)+"-"+make2dig(month_cur+1)+"-"+make2dig(day_cur)+".txt")),"r")
            memories.append(str(year_cur-i)+"-"+make2dig(month_cur+1)+"-"+make2dig(day_cur))
        except: pass

    for i in range(1,8):
        try:
            if (month_cur+1)-i > 0: min = 0
            else: min = 1
            open(os.path.join(mainfolpath,profileloaded,(str(year_cur-min)+"-"+make2dig(min*12-((month_cur+1)-i))+"-"+make2dig(day_cur)+".txt")),"r")
            memories.append(str(year_cur-min)+"-"+make2dig(min*12-((month_cur+1)-i))+"-"+make2dig(day_cur))
        except: pass
    

    memoryindex = memoryindex + num
    if memoryindex >= len(memories)-1: rigbut.config(state=DISABLED)
    else: rigbut.config(state=ACTIVE)
    if memoryindex <= 0: lefbut.config(state=DISABLED)
    else: lefbut.config(state=ACTIVE)



    if len(memories) == 0:
        Label(memoryindexframe,text="No memories today!",font=("",16),background=buttoncolour).pack(pady=190,side=TOP)
        return


    # print(int(os.path.basename(memories[memoryindex])[5:7]),",",month_cur+1,",",int(os.path.basename(memories[memoryindex])[0:4]) < year_cur,month_cur-1 != int(os.path.basename(memories[memoryindex])[5:7]))
    if int(os.path.basename(memories[memoryindex])[0:4]) == year_cur or (int(os.path.basename(memories[memoryindex])[0:4]) < year_cur and not month_cur+1 == int(os.path.basename(memories[memoryindex])[5:7])): 
        pasttext = "From " + str((12*(year_cur-int(os.path.basename(memories[memoryindex])[0:4]))-int(os.path.basename(memories[memoryindex])[5:7]))+1) + " month" + sorno(str((12*(year_cur-int(os.path.basename(memories[memoryindex])[0:4]))-int(os.path.basename(memories[memoryindex])[5:7]))+1)) + " ago"
    else: pasttext = "From " +str (year_cur-int(os.path.basename(memories[memoryindex])[0:4])) +" year"+ sorno(str (year_cur-int(os.path.basename(memories[memoryindex])[0:4]))) + " ago"

    Label(memoryindexframe,text=pasttext,font=("",26),background=buttoncolour).pack()
    Label(memoryindexframe,text=os.path.basename(memories[memoryindex]),font=("",26),background=buttoncolour).pack()

    entry = Text(memoryindexframe,width=50,height=35,wrap=WORD,selectbackground=highlightcol,pady=TBOX_PADY/4,padx=TBOX_PADX/4,font=("Century 12"))
    entry.pack(pady=10,padx=10)
    #entry.insert(END, (open(os.path.join(mainfolpath,profileloaded,(memories[memoryindex]+".txt")))).read())
    loadedentry = open(os.path.join(mainfolpath,profileloaded,(memories[memoryindex]+".txt"))).read()
    loadtotextbox(entry,loadentry(loadedentry))
    entry.config(state=DISABLED)
def sorno(i):
    if str(i)[-1] == "1": return ""
    else: return "s"

def search(text):
    if text == "": return
    #searchbar.delete(0, END)

    hideall(mainframe)
    allbuttonsactive()

    formatlist = [text.split(sep="-") , text.split(sep="/") , text.split(sep=",")]
    dateexact = "NONE"

    for item in formatlist:
        try:
            if len(item) == 3:
                dateexact = str(int(item[2])) +"-"+ make2dig(int(item[1])) +"-"+ make2dig(int(item[0]))
                dateexactformatted = str(int(item[0])) +"/"+ str(int(item[1])) +"/"+ str(int(item[2]))
                itemsaved = item
        except:
            pass

    if not dateexact == "NONE":
        try:
            
            file = open(os.path.join(mainfolpath,profileloaded,(dateexact+".txt")),"r").read()
            #print(loadtorawtext(file))
            exactsearchframe = Frame(mainframe,width=500,height=275,background=buttoncolour,highlightcolor=bbgcolour,highlightthickness=3)
            exactsearchframe.pack_propagate(0)
            exactsearchframe.pack(pady=10,padx=150)#fill=X,

            label = Label(exactsearchframe,text=dateexactformatted,background=buttoncolour,font=("",26))
            label.pack()

            filetext = Text(exactsearchframe,height=5,background=selectedcolour,wrap=WORD,selectbackground=highlightcol,pady=TBOX_PADY/4,padx=TBOX_PADX/4,font=("Century 12"))
            filetext.insert(END, (loadtorawtext(loadentry(file))))
            filetext.config(state=DISABLED)
            filetext.pack(padx=20)

            buon = Button(exactsearchframe,text="View in calendar",command= lambda item=item: viewentrywithcalendar(int(itemsaved[2]), int(itemsaved[1])-1, int(itemsaved[0])))
            #print(itemsaved)
            buon.config(font=("",16))
            buon.pack(pady=10)
        except BaseException as er:
            print(er)
            exactsearchframe = Frame(mainframe,width=500,height=100,background=buttoncolour,highlightcolor=bbgcolour,highlightthickness=3)
            exactsearchframe.pack_propagate(0)
            exactsearchframe.pack(pady=10,padx=150)#fill=X,

            Label(exactsearchframe,text=dateexact,background=buttoncolour,font=("",26)).pack()
            Label(exactsearchframe,text="There is no entry for that date",background=buttoncolour,font=("",26)).pack()

    for root, dirs, files in os.walk(os.path.join(mainfolpath,profileloaded), topdown=False):
        for file in files:
            if (not (file == "bookmarks.txt" or file == "settings.txt")) and (file[-3:len(file)] == "txt"):
                if text in loadtorawtext(loadentry(open(os.path.join(mainfolpath,profileloaded,(file)),"r").read())):

                    result = Frame(mainframe,width=100,height=100,background=selectedcolour)
                    result.pack(pady=20)

                    label = Label(result,text=file[0:-4],background=selectedcolour,cursor= "hand2",font=('Arial',26,'underline'))
                    label.bind("<Button-1>", lambda event, file=file: viewentrywithcalendar(int(file[0:4]),int(file[5:7])-1,int(file[8:10])))
                    label.pack()

                    displaytext = open(os.path.join(mainfolpath,profileloaded,(file)),"r").read()
                    displaytext = loadtorawtext(loadentry(displaytext))
                    index = displaytext.index(text)

                    low = index-15
                    high = index+len(text)+15

                    stdot,endot = "...","..."
                    if low <= 0: 
                        low = 0
                        stdot = ""
                    if high >= len(displaytext): 
                        high = len(displaytext)
                        endot = ""

                    #print(displaytext[low],displaytext[high])
                    displaytext = displaytext[low:high]

                    label = Label(result,text=stdot+displaytext+endot,font=("",16),background=selectedcolour)
                    label.pack()
            
    if len(mainframe.winfo_children()) == 0: Label(mainframe,text="No results found :c",font=("",16),background=selectedcolour).pack(pady=20)


mainmenu()
root.mainloop()
sys.exit()
