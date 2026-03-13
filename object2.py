import urllib.parse
import math

# 1. Récupérer toutes les valeurs d'un objet
def get_values(obj):
    return list(obj.values())

scores = {
    "level1": 100,
    "level2": 85,
    "level3": 95
}
print(get_values(scores))  # [100, 85, 95]


# 2. Transformer les valeurs d'un objet
def transform_values(obj, transform_func):
    return {k: transform_func(v) for k, v in obj.items()}

prices_in_euros = {
    "book": 20,
    "pen": 5,
    "notebook": 10
}
to_dollars = lambda euros: euros * 1.1
print(transform_values(prices_in_euros, to_dollars))
# { "book": 22.0, "pen": 5.5, "notebook": 11.0 }


# 3. Fusionner deux objets en sommant les valeurs communes
def merge_objects(obj1, obj2):
    result = obj1.copy()
    for key, value in obj2.items():
        result[key] = result.get(key, 0) + value
    return result

store1_sales = { "january": 1000, "february": 1200, "march": 900 }
store2_sales = { "january": 800, "february": 950, "march": 1100 }
print(merge_objects(store1_sales, store2_sales))
# { "january": 1800, "february": 2150, "march": 2000 }


# 4. Filtrer un objet selon une condition
def filter_object(obj, condition_func):
    return {k: v for k, v in obj.items() if condition_func(v)}

inventory = {
    "laptop": 0,
    "smartphone": 5,
    "tablet": 0,
    "headphones": 8
}
print(filter_object(inventory, lambda stock: stock == 0))
# { "laptop": 0, "tablet": 0 }


# 5. Convertir un objet plat en objet imbriqué
def flat_to_nested(flat_dict):
    nested_dict = {}
    for key, value in flat_dict.items():
        parts = key.split('.')
        current = nested_dict
        # On parcourt les parties du chemin (ex: 'app', 'name')
        for part in parts[:-1]:
            if part not in current:
                current[part] = {}
            current = current[part]
        # On assigne la valeur à la dernière clé
        current[parts[-1]] = value
    return nested_dict

flat_config = {
    'app.name': 'MyApp',
    'app.version': '1.0.0',
    'database.host': 'localhost',
    'database.port': 5432
}
print(flat_to_nested(flat_config))
# {'app': {'name': 'MyApp', 'version': '1.0.0'}, 'database': {'host': 'localhost', 'port': 5432}}


# 6. Trouver les clés ayant une valeur spécifique
def find_keys_by_value(obj, target_value):
    return [k for k, v in obj.items() if v == target_value]

product_stock = {
    "laptop": 0,
    "mouse": 5,
    "keyboard": 0,
    "monitor": 3
}
print(find_keys_by_value(product_stock, 0))
# ["laptop", "keyboard"]


# 7. Écrivez une fonction qui crée un objet à partir de deux tableaux

def create_object_from_arrays(player_names: list , scores):
    player_scores = dict(zip(player_names, scores))
    return player_scores

player_names = ["Alice", "Bob", "Charlie"]
scores = [100, 85, 90]
print(create_object_from_arrays(player_names, scores))
# { "Alice": 100, "Bob": 85, "Charlie": 90 }

# 8. Écrivez une fonction qui compte les occurrences de valeurs dans un objet

def count_values(order: dict[str, str]):
    # On crée un dictionnaire vide pour stocker les comptages
    status_appearance = {}
    
    for status in order.values():
        if status in status_appearance:
            # Si le statut existe déjà, on ajoute 1
            status_appearance[status] += 1
        else:
            # Sinon, on l'initialise à 1
            status_appearance[status] = 1
            
    return status_appearance

# Cas d'usage : Analyse des statuts de commandes
order_statuses = {
    "order1": "pending",
    "order2": "delivered",
    "order3": "pending",
    "order4": "cancelled",
    "order5": "pending"
}

print(count_values(order_statuses))
# Sortie : { "pending": 3, "delivered": 1, "cancelled": 1 }


def extract_properties(user_profile: dict, info: list):
    return {i: user_profile[i] for i in info if i in user_profile}


user_profile = {
    "name": "Jean Martin",
    "email": "jean@email.com",
    "password": "secret123",
    "age": 35,
    "address": "123 rue Principal"
}

public_info = ["name", "age"]
print(extract_properties(user_profile, public_info))
# Sortie : { "name": "Jean Martin", "age": 35 }

# Écrivez une fonction qui trie les propriétés d'un objet par valeur
def sort_object_by_value(player_scores:dict):
    player_scores = dict(sorted(player_scores.items(), key=lambda item: item[1]))
    return player_scores
# Cas d'usage : Tri des scores de joueurs
player_scores = {
    "Alice": 85,
    "Bob": 92,
    "Charlie": 78,
    "David": 95
}
print(sort_object_by_value(player_scores))
# { "Charlie": 78, "Alice": 85, "Bob": 92, "David": 95 }

# Écrivez une fonction qui trouve la valeur maximale dans un objet de nombres
def find_max_value(game_score:dict):
    maximum = max(game_score,key=game_score.get)
    return game_score.get(maximum)
# Cas d'usage : Recherche du meilleur score dans un jeu
game_scores = {
    "level1": 850,
    "level2": 920,
    "level3": 880,
    "level4": 1020
}
print(find_max_value(game_scores))  # 1020


def create_object_from_pairs(product:list[list[str,float]]):
    toto = {}
    for i in product:
        toto.update({i[0] : i[1],})
    return toto
# Cas d'usage : Création d'un catalogue de produits
product_pairs = [
    ["pommes", 2.5],
    ["bananes", 1.8],
    ["oranges", 2.2]
]
print(create_object_from_pairs(product_pairs))
# { "pommes": 2.5, "bananes": 1.8, "oranges": 2.2 }

def find_value_in_object(obj, target, path=None):
    # Initialisation du chemin au premier appel
    if path is None:
        path = []

    # On parcourt les clés et valeurs de l'objet actuel
    for key, value in obj.items():
        # Nouveau chemin incluant la clé actuelle
        current_path = path + [key]
        
        # Cas 1 : On a trouvé la valeur
        if value == target:
            return current_path
        
        # Cas 2 : La valeur est elle-même un dictionnaire (objet imbriqué)
        # On relance la fonction pour fouiller à l'intérieur
        if isinstance(value, dict):
            result = find_value_in_object(value, target, current_path)
            # Si le résultat n'est pas None, c'est qu'on a trouvé la cible plus bas
            if result is not None:
                return result

    # Si on arrive ici, c'est que la valeur n'a pas été trouvée dans cette branche
    return None

# Cas d'usage : Recherche dans une structure de données de configuration
config = {
    "app": {
        "name": "MonApp",
        "settings": {
            "theme": "dark",
            "notifications": {
                "email": True,
                "push": False
            }
        }
    }
}

print(find_value_in_object(config, "dark"))  # ["app", "settings", "theme"]