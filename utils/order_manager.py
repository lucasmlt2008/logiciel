import json
import os
from datetime import datetime
from pathlib import Path

class OrderManager:
    def __init__(self):
        self.orders = []
        self.data_file = self._get_data_file()
        self.load_orders()

    def _get_data_file(self):
        # Utiliser un chemin relatif au répertoire de l'application pour la portabilité
        # ou un chemin absolu dans le répertoire utilisateur pour la persistance.
        # Nous allons utiliser le répertoire utilisateur pour la persistance.
        # Pour une application multiplateforme, os.path.expanduser('~') est plus robuste.
        app_dir = os.path.join(os.path.expanduser('~'), '.gestionnaire_commandes')

        os.makedirs(app_dir, exist_ok=True)
        return os.path.join(app_dir, 'orders.json')

    def load_orders(self):
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                self.orders = json.load(f)
        except FileNotFoundError:
            self.orders = []
        except json.JSONDecodeError:
            # Gérer le cas où le fichier existe mais est vide ou mal formé
            print(f"Avertissement: Le fichier de données {self.data_file} est vide ou corrompu. Réinitialisation des commandes.")
            self.orders = []

    def save_orders(self):
        # La sérialisation JSON peut échouer si self.orders contient des objets non sérialisables
        # comme des objets 'datetime'. Cependant, la méthode add_order utilise strftime,
        # donc les données sont déjà des chaînes de caractères.
        # Nous allons ajouter un bloc try/except pour une meilleure robustesse.
        try:
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(self.orders, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Erreur lors de la sauvegarde des commandes: {e}")
            # Optionnel: afficher un message d'erreur à l'utilisateur si c'est une application GUI
            # messagebox.showerror("Erreur de Sauvegarde", f"Impossible de sauvegarder les données: {e}")
    
    def add_order(self, name, hour, items):
        order = {
            'date': datetime.now().strftime("%d/%m/%Y"),
            'hour': hour,
            'name': name.upper(),
            'items': items
        }
        self.orders.append(order)
        self._sort_orders()
        self.save_orders()
    
    def modify_hour(self, index, new_hour):
        if 0 <= index < len(self.orders):
            self.orders[index]['hour'] = new_hour
            self._sort_orders()
            self.save_orders()
    
    def delete_order(self, index):
        if 0 <= index < len(self.orders):
            del self.orders[index]
            self.save_orders()
    
    def get_orders(self):
        return self.orders

    def export_text(self, path):
        """Écrit toutes les commandes et les totaux dans un fichier texte lisible."""
        totals = {}
        lines = [
            "GESTIONNAIRE DE COMMANDES",
            f"Export du {datetime.now().strftime('%d/%m/%Y à %H:%M')}",
            "=" * 50,
            "",
        ]
        current_date = None
        for order in self.orders:
            if order['date'] != current_date:
                current_date = order['date']
                lines += [f"--- {current_date} ---", ""]
            lines.append(f"{order['hour']:02d}h  {order['name']}")
            for item, qty in order['items'].items():
                lines.append(f"      - {item} : {qty}")
                totals[item] = totals.get(item, 0) + qty
            lines.append("")
        if not self.orders:
            lines += ["Aucune commande.", ""]
        lines += ["=" * 50, "TOTAUX PAR ARTICLE", ""]
        for item, qty in sorted(totals.items()):
            lines.append(f"  {item} : {qty}")
        lines += [
            "",
            f"Nombre de commandes : {len(self.orders)}",
            f"Nombre total d'articles : {sum(totals.values())}",
        ]
        with open(path, 'w', encoding='utf-8') as f:
            f.write("\n".join(lines) + "\n")
    
    def _sort_orders(self):
        self.orders.sort(key=lambda x: (
            datetime.strptime(x['date'], "%d/%m/%Y"),
            x['hour'],
            x['name']
        ))