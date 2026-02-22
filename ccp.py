import tkinter as tk

def update_label(event=None):
    try:
        result = eval(entry.get())
        lbl.config(text=str(result))
    except Exception as e:
        lbl.config(text=f"Error: {e}")
        
main = tk.Tk()

entry = tk.Entry(main, bg="#DEDEDE", bd=3, relief="solid")
entry.place(x=10, y=10)
entry.bind("<Return>", update_label)

lbl = tk.Label(main, bg="#DDDDDD", bd=2, relief="solid")
lbl.place(x=10, y=35)

main.mainloop()
