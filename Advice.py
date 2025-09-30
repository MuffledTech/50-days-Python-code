import tkinter as tk
import threading
import requests

def fetch_advice():
    try:
        data = requests.get("https://api.adviceslip.com/advice").json()
        lbl.config(text=data['slip']['advice'])
    except:
        lbl.config(text="Error getting advice.")

def get_advice():
    lbl.config(text="Loading advice...")  # show loading
    threading.Thread(target=fetch_advice).start()  # run in background

root = tk.Tk()
root.title("Advice")
root.geometry("500x300")

lbl = tk.Label(root, text="Click below to get advice!", wraplength=450, font=("Arial", 14))
lbl.pack(pady=30)

btn = tk.Button(root, text="Get Advice", command=get_advice, font=("Arial", 12))
btn.pack()

root.mainloop()
