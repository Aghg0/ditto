#import fun libraries

import tkinter as tk # the ui
from PIL import Image, ImageTk # needed to handle image data
import time # to do the gif animation over a set time
import sys, os # smth to do with exporting this to an .exe file i dont rly know i searched this up
import requests # used to search queries on the web
import io # decode image data
from bs4 import BeautifulSoup # parse data after searching smth up



#.exe things idrk im gonna be real nor will i question it
def resource_path(filename):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, filename)
    return os.path.join(os.path.abspath("."), filename)

# initialize UI elements 

root = tk.Tk()  # create the main window
root.title("Ditto!!") # set the window title
root.geometry('500x350') # set the size
search = '' # init variable


# creates the first ui element you see
name_label = tk.Label(root,text="What Will Ditto Transform Into? (Press Enter to Submit)") 

# formats name_label and displays it
name_label.pack()

# create entry box
entry = tk.Entry(root) 
entry.config(width=75)
entry.pack(pady=10) # put the entry box 10 units below whatevers on top of it

# get whatever data was entered in entry and perform extract_src on it
def song_url(event):
    search  = entry.get()
    extract_src(search)

# when press enter, do song_url (dw abt the name this was taken from smth else lmao)
root.bind("<Return>",song_url)
label = tk.Label(root) # make an empty ui element
label.pack() # put the empty ui element on the screen below whatever was before it

def extract_src(search):
    src_list = [] # my method is rly jank but i init an empty list to collect all src
    images = [] #high key i dont think i even used this list lmao

    # actually just search the web via that whole link below
    response = requests.get('https://www.google.com/search?client=firefox-b-1-d&sca_esv=8728115b13c098f3&q='+str(search)+'&udm=2&fbs=ABzOT_CWdhQLP1FcmU5B0fn3xuWpA-dk4wpBWOGsoR7DG5zJBsxayPSIAqObp_AgjkUGqel3rTRMIJGV_ECIUB00muput9Zp8VMKUi0ZjqPs3JlrgPeFrAnFlUitTiL3WcJlFn10ZVAeuxL5fSn-ULNu9lz3DIW3cy7rkKNmgHapdAFAoBFSl5-LQE_swXRSgVvZGy87KiusPiw1DSGvVAMCLf6f2K4DEg&sa=X&ved=2ahUKEwiw6tCgrKuNAxWgFFkFHRaSGboQtKgLegQIGxAB&biw=1536&bih=827&dpr=1.25')
    
    # yoink the html from above and organize it into a beautifulsoup object
    soup = BeautifulSoup(response.text, "html.parser")

    # find all instances of images in soup and add their src (source) file to src_list
    for img in soup.find_all("img"):
        src_list.append(img["src"])
    
    # but i only rly care abt the first image (src_list[0] is smth rly funky i dont rly get it anyway its not the first image that shows up when you search smth up)
    src_image=src_list[1]

    # now we get the actual source file of the image
    response = requests.get(src_image)

    # open the content of response (which is just the source file of the image) and convert it into rgba so we can alter it
    img2 = Image.open(io.BytesIO(response.content)).convert("RGBA")

    # do the same thing w/ ditto.png (which is stored in the same folder as this code)
    img1 = Image.open(resource_path("ditto.png")).convert("RGBA")

    # make sure the 2 images are the same size bc otherwise we literally cant do anything
    img2 = img2.resize(img1.size)
    
    # changes the framerate
    steps = 50

    # gradually make a new image tk_img that "blends" img1 and img2
    # (not rly im just interpolating btw img1 and img2 via changing alpha)
    for i in range(steps + 1):
        alpha = i / steps
        blended = Image.blend(img1, img2, alpha)
        tk_img = ImageTk.PhotoImage(blended)

        # stick new image in place of the empty label from before
        label.config(image=tk_img)

        # update everything so the new image actually displays
        root.update()
        time.sleep(0.05)
    # set final image to be img2
    label.config(image=img2)
    # final update
    root.update()


# start everything
root.mainloop()