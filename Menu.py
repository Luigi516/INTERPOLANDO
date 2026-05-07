import tkinter as tk
from tkinter import filedialog

def Graphics(): 
    print("""
  _____       _                        _                 _       
  \_   \_ __ | |_ ___ _ __ _ __   ___ | | __ _ _ __   __| | ___  
   / /\/ '_ \| __/ _ \ '__| '_ \ / _ \| |/ _` | '_ \ / _` |/ _ \ 
/\/ /_ | | | | ||  __/ |  | |_) | (_) | | (_| | | | | (_| | (_) |
\____/ |_| |_|\__\___|_|  | .__/ \___/|_|\__,_|_| |_|\__,_|\___/ 
                          |_|""")
    print("======INTERPOLANDO======")

def FilePicker():
    rt = tk.Tk()
    rt.withdraw()
    print("Seleziona un'immagine in formato PNG...")

    FilePath = filedialog.askopenfilename(
        title="Seleziona Immagine",
        filetypes=(("Immagini in formato PNG", "*.png"), ("Tutti i file", "*.*"))
    )

    if FilePath:
        print(f"Hai selezionato: {FilePath}")
        return 0, FilePath
    else:
        return -1, "null"
    

def Save():
    root = tk.Tk()
    root.withdraw()
    FileDestination = filedialog.asksaveasfilename(
        title="Seleziona Posizione di Salvataggio",
        defaultextension=".png",
    )

    if FileDestination:
        print(f"L'immagine verrà salvata in: {FileDestination}")
        return FileDestination
    else:
        print("Salvataggio annullato.")