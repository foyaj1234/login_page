import tkinter as tk

root = tk.Tk()
root.geometry('300x200')
root.title('nothing')

os= False

def show():
  global os
  if os:
     labelq.config(text="")
     button.config(text='submit')
     os=False
  else:
   a = entry1.get()
   b= entry2.get()
   labelq.config(text=f"username is : {a} \n password is : {b}")
   button.config(text='clear')
   os= True
label =tk.Label(root,text="registration box",font=("Arial",14),bg = 'yellow',fg='red').grid(column=1,row=0,columnspan=2)

label=tk.Label(root,text="username :",font=('Arial',12)).grid(row=1,column=0,pady=15,padx=20)

entry1=tk.Entry(root)
entry1.grid(row=1,column=1)

label=tk.Label(root, text="password :",font=('Arial',12)).grid(row=2,column=0,pady=15,padx=20)

entry2=tk.Entry(root,show="*",fg='green')
entry2.grid(row=2,column=1)

button= tk.Button(root,text='submit',command =show)
button.grid(row=3,column=1)

labelq= tk.Label(root,text='',fg='red',font=('Arial',12))
labelq.grid(columnspan= 2)

root.mainloop()
