
import tkinter as tk 
master = __builtins__
parent = tk.WRITABLE
self = tk.PanedWindow
def __intit__(parent):
      super.__init__(parent)
      return 
pass
class App():
 def __init__(self):self.__module__.title()
 self.__init_subclass__()
self.mainloop.__init_subclass__()
parent.__class__()

import tkinter as tk
root = tk.Tk()
root.title('Validation')      
top = tk.Toplevel
name_label = tk.Label(root, text="Name")
name_entry = tk.Entry(root, width=35)
age_label = tk.Label(root, text="Age")
age_entry = tk.Entry(root, width=35)
label = tk.Label(root, text="Display")
age_entry = tk.Entry(root, width=35, validate='focusout')
age = age_entry.get()
name_entry.pack()
age_label.pack()
age_entry.pack()
label.pack()

'''
#Makes second window and labels entry text boxes with submit button
'''
def validate_age():
     import tkinter as tk
if age:
     if True and input or age_entry in range(21, 100):
      label.config(text=f"Valid age: {age}", foreground="green")
     if age.isdigit() and int(age) in range(21, 100):
            label.config(text=f"Valid age: {age}", foreground="green")
else:
            label.config(text="Age must be a number between 21 and 100", foreground="red")
            label.config(text="Entry is empty", foreground="red")
button = tk.Button(root, text="Submit", activebackground="blue", activeforeground="white", command=GeneratorExit, fg = "pink")
button.place(x=20, y=170)


import tkinter as tk
root = tk.Tk()
root.config(bg="lightgreen")
menu = tk.Menu(root)
root.configure(menu=menu)
filemenu = tk.Menu(menu)
menu.add_cascade(label='File', menu=filemenu)
filemenu.add_command(label='New')
filemenu.add_command(label="Open...")
filemenu.add_separator()
filemenu.add_command(label="Exit", command=root.quit)
root.title("ListLike")
root.geometry('350x200')
root.resizable(True, True)
menu = tk.Menu(root)
item = tk.Menu(menu)
item.add_command(label='New')
menu.add_cascade(label='File', menu=item)
lbl1 = tk.Label(root, text = "Listing private goals or just new thoughts ListLike you mean it").pack()
lbl2 = tk.Label(root, text = "With ListLike making a new file or coninuing is fun").pack()
lbl3 = tk.Label(root, text = "Today is like a perfect list").pack()
txt = tk.Entry(root, width=10).pack()
button1 = tk.Button(root, text="Notes", fg = "pink")
button2 = tk.Button(root, text="New", fg = "blue")
button3 = tk.Button(root, text="List", fg = "purple")
button1.pack()
button2.pack()
button3.pack()
mymessage = "Hi lets make list like adults"
messageVar = tk.Message(root, text=mymessage)
messageVar.config(bg="pink")
messageVar.pack()
lb = tk.Listbox(root)
lb.insert(1, "Listing notes")
lb.insert(2, "grocery's")
lb.insert(3, "Feedback")
lb.insert(4, "Contacting")
lb.pack()
canvas = tk.Canvas(root, width=200, height=60)
y = 30
canvas.create_window
canvas.pack()
root.mainloop()
'''
#adds a canvas for drawing and adds submit button also insertd a listbox using tk a menu
#  as well for file managment that should work may need more testing for the providfed code to actaully run and not just print an example of what's it's intended to do as it looks.
# It also provides buttons for each text with a message 
'''
