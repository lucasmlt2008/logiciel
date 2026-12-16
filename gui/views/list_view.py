import tkinter as tk
import os
from datetime import datetime
from tkinter import ttk, messagebox, filedialog

class ListView(ttk.Frame):
    def __init__(self, parent, order_manager):
        super().__init__(parent)
        self.order_manager = order_manager
        self._init_ui()
        
    def _init_ui(self):
        # Orders list
        self.orders_tree = ttk.Treeview(self, columns=('date', 'hour', 'name', 'items'), show='headings')
        self.orders_tree.heading('date', text='Date')
        self.orders_tree.heading('hour', text='Heure')
        self.orders_tree.heading('name', text='Nom')
        self.orders_tree.heading('items', text='Articles')
        self.orders_tree.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Modification frame
        mod_frame = ttk.LabelFrame(self, text="Modifier", padding=10)
        mod_frame.pack(fill='x', padx=5, pady=5)
        
        ttk.Label(mod_frame, text="Nouvelle heure:").pack(side='left', padx=5)
        self.new_hour_var = tk.StringVar()
        ttk.Entry(mod_frame, textvariable=self.new_hour_var).pack(side='left', padx=5)
        
        ttk.Button(mod_frame, text="Modifier heure", 
                  command=self._modify_hour).pack(side='left', padx=5)
        ttk.Button(mod_frame, text="Supprimer commande",
                  command=self._delete_order).pack(side='left', padx=5)
        ttk.Button(mod_frame, text="Exporter en texte...",
                  command=self._export_text).pack(side='right', padx=5)
        
        pass # Le rafraîchissement est géré par la classe App
    
    def refresh_list(self):
        for item in self.orders_tree.get_children():
            self.orders_tree.delete(item)
            
        for order in self.order_manager.get_orders():
            items_str = ", ".join(f"{k}: {v}" for k, v in order['items'].items())
            self.orders_tree.insert('', 'end', values=(
                order['date'], 
                f"{order['hour']:02d}h", 
                order['name'], 
                items_str
            ))
    
    def _modify_hour(self):
        selection = self.orders_tree.selection()
        if not selection:
            messagebox.showerror("Erreur", "Veuillez sélectionner une commande")
            return
            
        try:
            new_hour = int(self.new_hour_var.get())
            if not 0 <= new_hour <= 23:
                raise ValueError()
        except ValueError:
            messagebox.showerror("Erreur", "L'heure doit être entre 0 et 23")
            return
            
        idx = self.orders_tree.index(selection[0])
        self.order_manager.modify_hour(idx, new_hour)
        self.refresh_list() # Utiliser la méthode publique
        messagebox.showinfo("Succès", "Heure modifiée")
    
    def _export_text(self):
        path = filedialog.asksaveasfilename(
            title="Exporter les commandes",
            defaultextension=".txt",
            initialdir=os.path.expanduser("~"),
            initialfile=f"commandes_{datetime.now().strftime('%Y-%m-%d')}.txt",
            filetypes=[("Fichier texte", "*.txt"), ("Tous les fichiers", "*.*")],
        )
        if not path:
            return
        try:
            self.order_manager.export_text(path)
        except OSError as e:
            messagebox.showerror("Erreur", f"Impossible d'écrire le fichier :\n{e}")
            return
        messagebox.showinfo("Succès", f"Commandes exportées dans :\n{path}")

    def _delete_order(self):
        selection = self.orders_tree.selection()
        if not selection:
            messagebox.showerror("Erreur", "Veuillez sélectionner une commande")
            return
            
        if messagebox.askyesno("Confirmation", "Voulez-vous vraiment supprimer cette commande ?"):
            idx = self.orders_tree.index(selection[0])
            self.order_manager.delete_order(idx)
            self.refresh_list() # Utiliser la méthode publique
            messagebox.showinfo("Succès", "Commande supprimée")