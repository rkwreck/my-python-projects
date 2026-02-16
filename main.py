# SUCCCES !! :D 

import pyttsx3
import PyPDF2

from tkinter.filedialog import *    # the * means "import all" 

# we need to read the file from our user
user_pdf = askopenfilename()
pdf_reader = PyPDF2.PdfReader(user_pdf) # pdf_reader is an object

# figure out the number of pages 
total_pages = len(pdf_reader.pages)

# now we need to read all the data from the pdf file 
for i in range(total_pages):
   # page_ = pdf_reader.getPage(i) # get a specific page
    page_ = pdf_reader.pages[i] # get a specific page

    # extract the text from the page
    text_ = page_.extract_text() 

    # define our tts object
    audio_ = pyttsx3.init()
    audio_.say(text_)  # queue to speak 

    audio_.runAndWait()  # speaks whatever text is next in queue, and completes speaking queued text before moving on honestly you'd think that's common sense but no we had to write a function for it this is ridiculous 


# YAY IT WORKS 