import sys
from tkinter import *
from tkinter import filedialog

root = Tk()
root.title("Text Editor")

text = Text(root)
text.grid(row=0, column=0)

def saveas():
    t = text.get("1.0", "end-1c")  
    savelocation = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if savelocation: 
        with open(savelocation, "w", encoding="utf-8") as file1:
            file1.write(t)

button = Button(root, text="Save", command=saveas)
button.grid(row=1, column=0, sticky="ew")

root.mainloop()
