import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

class OrderView(ttk.Frame):
    def __init__(self, parent, order_manager):
        super().__init__(parent)
        self.order_manager = order_manager
        self._items = {}  # iid du Treeview -> (article, quantité)
        self._init_ui()
        
    def _init_ui(self):
        # Client info
        client_frame = ttk.LabelFrame(self, text="Client", padding=10)
        client_frame.pack(fill='x', padx=5, pady=5)
        
        ttk.Label(client_frame, text="Nom:").grid(row=0, column=0, padx=5, pady=5)
        self.name_var = tk.StringVar()
        ttk.Entry(client_frame, textvariable=self.name_var).grid(row=0, column=1, padx=5)
        
        ttk.Label(client_frame, text="Heure (0-23):").grid(row=1, column=0, padx=5, pady=5)
        self.hour_var = tk.StringVar(value=datetime.now().strftime("%H"))
        ttk.Entry(client_frame, textvariable=self.hour_var).grid(row=1, column=1, padx=5)
        
        # Order items
        items_frame = ttk.LabelFrame(self, text="Articles", padding=10)
        items_frame.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Add item form
        form_frame = ttk.Frame(items_frame)
        form_frame.pack(fill='x', pady=5)
        
        ttk.Label(form_frame, text="Article:").pack(side='left', padx=5)
        self.item_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.item_var).pack(side='left', padx=5)
        
        ttk.Label(form_frame, text="Quantité:").pack(side='left', padx=5)
        self.quantity_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.quantity_var).pack(side='left', padx=5)
        
        ttk.Button(form_frame, text="Ajouter", command=self._add_item).pack(side='left', padx=5)
        
        # Items list
        self.items_tree = ttk.Treeview(items_frame, columns=('item', 'quantity'), show='headings')
        self.items_tree.heading('item', text='Article')
        self.items_tree.heading('quantity', text='Quantité')
        self.items_tree.pack(fill='both', expand=True, pady=5)
        
        # Save button
        ttk.Button(self, text="Enregistrer la commande", 
                  command=self._save_order).pack(pady=10)
    
    def _add_item(self):
        item = self.item_var.get().strip()
        quantity = self.quantity_var.get().strip()
        
        if not item or not quantity:
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs")
            return
            
        try:
            quantity = int(quantity)
            if quantity <= 0:
                raise ValueError()
        except ValueError:
            messagebox.showerror("Erreur", "La quantité doit être un nombre positif")
            return
            
        # On garde les valeurs Python à part : Tk convertit "007" en 7 dans values
        self._items[self.items_tree.insert('', 'end', values=(item, quantity))] = (item, quantity)
        self.item_var.set('')
        self.quantity_var.set('')
    
    def _save_order(self):
        name = self.name_var.get().strip()
        hour = self.hour_var.get().strip()
        
        if not name:
            messagebox.showerror("Erreur", "Veuillez entrer un nom")
            return
            
        try:
            hour = int(hour)
            if not 0 <= hour <= 23:
                raise ValueError()
        except ValueError:
            messagebox.showerror("Erreur", "L'heure doit être entre 0 et 23")
            return
            
        items = {}
        for iid in self.items_tree.get_children():
            article, qty = self._items[iid]
            items[article] = items.get(article, 0) + qty
            
        if not items:
            messagebox.showerror("Erreur", "Veuillez ajouter au moins un article")
            return
            
        self.order_manager.add_order(name, hour, items)
        messagebox.showinfo("Succès", "Commande enregistrée")
        self._clear_form()
    
    def _clear_form(self):
        self.name_var.set('')
        self.hour_var.set(datetime.now().strftime("%H"))
        self.item_var.set('')
        self.quantity_var.set('')
        for item in self.items_tree.get_children():
            self.items_tree.delete(item)
        self._items.clear()