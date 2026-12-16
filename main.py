import tkinter as tk
from tkinter import ttk
from gui.app import App
try:
    from ttkthemes import ThemedTk
except ImportError:  # ttkthemes absent : on démarre quand même avec le thème par défaut
    ThemedTk = None

def main():
    # Utiliser ThemedTk au lieu de tk.Tk pour appliquer un thème moderne
    root = ThemedTk(theme="arc") if ThemedTk else tk.Tk()
    root.title("Gestionnaire de Commandes")
    root.geometry("800x600")
    app = App(root)
    root.mainloop()

if __name__ == "__main__":
    main()