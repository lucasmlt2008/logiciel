import tkinter as tk
from tkinter import ttk
from collections import defaultdict
from datetime import datetime

class StatsView(ttk.Frame):
    def __init__(self, parent, order_manager):
        super().__init__(parent)
        self.order_manager = order_manager
        self._init_ui()
        
    def _init_ui(self):
        notebook = ttk.Notebook(self)
        notebook.pack(expand=True, fill='both', padx=5, pady=5)
        
        # Total par article
        items_frame = ttk.Frame(notebook)
        notebook.add(items_frame, text='Par Article')
        
        self.items_tree = ttk.Treeview(items_frame, columns=('item', 'total'), show='headings')
        self.items_tree.heading('item', text='Article')
        self.items_tree.heading('total', text='Total')
        self.items_tree.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Total par jour
        daily_frame = ttk.Frame(notebook)
        notebook.add(daily_frame, text='Par Jour')
        
        self.daily_tree = ttk.Treeview(daily_frame, 
                                     columns=('date', 'item', 'total'), 
                                     show='headings')
        self.daily_tree.heading('date', text='Date')
        self.daily_tree.heading('item', text='Article')
        self.daily_tree.heading('total', text='Total')
        self.daily_tree.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Refresh button
        ttk.Button(self, text="Actualiser", 
                  command=self.refresh_stats).pack(pady=5)
        
        pass # Le rafraîchissement est géré par la classe App
    
    def refresh_stats(self):
        # Clear trees
        for tree in (self.items_tree, self.daily_tree):
            for item in tree.get_children():
                tree.delete(item)
        
        # Calculate totals
        total_by_item = defaultdict(int)
        total_by_day = defaultdict(lambda: defaultdict(int))
        
        for order in self.order_manager.get_orders():
            for item, qty in order['items'].items():
                total_by_item[item] += qty
                total_by_day[order['date']][item] += qty
        
        # Update items tree
        for item, total in sorted(total_by_item.items()):
            self.items_tree.insert('', 'end', values=(item, total))
        
        # Update daily tree
        # Tri chronologique (les dates sont au format jj/mm/aaaa)
        for date in sorted(total_by_day.keys(), key=lambda d: datetime.strptime(d, "%d/%m/%Y")):
            for item, total in sorted(total_by_day[date].items()):
                self.daily_tree.insert('', 'end', values=(date, item, total))