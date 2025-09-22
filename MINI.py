#ex1
customer_order = [
    {'name': 'Latte', 'price': 4.25, 'quantity': 2},
    {'name': 'Muffin', 'price': 3.25, 'quantity': 1}
]
def generate_receipt(order_list, tax_rate, discount_code=None):
    subtotal = 0
    shipping_fee = 5.00
    discount_amount = 0
    discount_label = "None"

    print("\n========= Coffee Shop Receipt =========")
    print(f"{'Item':<15}{'Qty':<5}{'Price':<10}{'Total':<10}")
    print("-" * 40)
    #  Calculer et afficher chaque article
    for item in order_list:
        item_total = item['price'] * item['quantity']
        subtotal += item_total
        print(f"{item['name']:<15}{item['quantity']:<5}${item['price']:<10.2f}${item_total:<10.2f}")
    #  Appliquer les remises
    if discount_code == 'SAVE10':
        discount_amount = subtotal * 0.10
        discount_label = "10% Off"
    elif discount_code == '5OFF':
        shipping_fee = 0
        discount_label = "Free Shipping"
    #  Calculs finaux
    discounted_subtotal = subtotal - discount_amount
    tax_amount = discounted_subtotal * tax_rate
    grand_total = discounted_subtotal + tax_amount + shipping_fee
    loyalty_points = int(grand_total) // 5
    print("-" * 40)
    #  Résumé
    print(f"""
Subtotal:               ${subtotal:.2f}
Discount ({discount_label}):  -${discount_amount:.2f}
Tax ({int(tax_rate * 100)}%):           +${tax_amount:.2f}
Shipping:               +${shipping_fee:.2f}
Total:                  ${grand_total:.2f}
Loyalty Points Earned:  {loyalty_points}
========================================
""")
    return round(grand_total, 2)
# Tests
generate_receipt(customer_order, tax_rate=0.07)
generate_receipt(customer_order, tax_rate=0.07, discount_code='SAVE10')
generate_receipt(customer_order, tax_rate=0.07, discount_code='5OFF')
#ex2
# Starting Data:
customer_feedback = [
    "The service was excellent and the food was great!",
    "I love the design, but was disappointed with the battery life.",
    "The coffee is okay, nothing special.",
]
positive_keywords = ['excellent', 'great', 'love', 'amazing', 'satisfied']
negative_keywords = ['disappointed', 'bad', 'terrible', 'horrible', 'issue']
# Function
def analyze_feedback(feedback_data):
    analysis_results = []
    for comment in feedback_data:
        score = 0
        keywords_found = []
        # Check positive keywords
        for keyword in positive_keywords:
            if keyword.lower() in comment.lower():
                score += 1
                keywords_found.append(keyword)
        # Check negative keywords
        for keyword in negative_keywords:
            if keyword.lower() in comment.lower():
                score -= 1
                keywords_found.append(keyword)
        # final_sentimen
        if score > 0:
            final_sentiment = 'Positive'
        elif score < 0:
            final_sentiment = 'Negative'
        elif score == 0 and keywords_found:
            final_sentiment = 'Mixed'
        else:
            final_sentiment = 'Neutral'
        # Store result
        result = {
            'comment': comment,
            'score': score,
            'category': final_sentiment,
            'keywords_found': keywords_found
        }
        analysis_results.append(result)
    return analysis_results
# Call the function
results = analyze_feedback(customer_feedback)
# Print Report
print("===== Detailed Sentiment Analysis Report =====\n")
for item in results:
    print(f"Comment: \"{item['comment']}\"")
    print(f"- Sentiment: {item['category']} (Score: {item['score']})")
    if item['keywords_found']:
        print(f"- Keywords Found: {item['keywords_found']}")
    else:
        print("- Keywords Found: None")
    print("-" * 48)
print("===============================================")
#ex3
#Starting Code:
inventory = {
    'laptop': 10,
    'mouse': 50,
    'keyboard': 20
}
def display_menu():
    print("\n--- Inventory Menu ---")
    print("1. View All Items")
    print("2. Add New Item")
    print("3. Update Stock")
    print("4. Delete Item")
    print("5. Search Item")
    print("6. View Low Stock Items")
    print("7. Exit")
def view_inventory():
    print("\nCurrent Inventory:")
    print(f"{'Item':<25} | {'Stock':>5}")
    print("-" * 33)
    for item, qty in inventory.items():
        print(f"{item:<25} | {qty:>5}")
    print("-" * 33)
def add_item():
    item = input("Enter item name to add: ").strip().lower()
    if item in inventory:
        print(f"{item} already exists in inventory.")
        return
    while True:
        qty = input("Enter quantity: ").strip()
        if qty.isdigit():
            qty = int(qty)
            break
        else:
            print("Invalid quantity! Please enter a number.")
    inventory[item] = qty
    print(f"Added {item} with quantity {qty}.")

def update_stock():
    item = input("Enter item name to update: ").strip().lower()
    if item not in inventory:
        print(f"{item} not found in inventory.")
        return
    while True:
        qty = input("Enter new quantity: ").strip()
        if qty.isdigit():
            qty = int(qty)
            break
        else:
            print("Invalid quantity! Please enter a number.")
    inventory[item] = qty
    print(f"Updated {item} quantity to {qty}.")
def delete_item():
    item = input("Enter item name to delete: ").strip().lower()
    if item in inventory:
        del inventory[item]
        print(f"{item} has been deleted from inventory.")
    else:
        print(f"{item} not found in inventory.")
def search_item():
    item = input("Enter item name to search: ").strip().lower()
    if item in inventory:
        print(f"{item} - Stock: {inventory[item]}")
    else:
        print(f"{item} not found in inventory.")
def view_low_stock():
    threshold = 5
    print(f"\nItems with stock below {threshold}:")
    print(f"{'Item':<25} | {'Stock':>5}")
    print("-" * 33)
    found = False
    for item, qty in inventory.items():
        if qty < threshold:
            print(f"{item:<25} | {qty:>5}")
            found = True
    if not found:
        print("No items with low stock.")
    print("-" * 33)
def main():
    while True:
        display_menu()
        choice = input("Choose an option (1-7): ").strip()
        if choice == '1':
            view_inventory()
        elif choice == '2':
            add_item()
        elif choice == '3':
            update_stock()
        elif choice == '4':
            delete_item()
        elif choice == '5':
            search_item()
        elif choice == '6':
            view_low_stock()
        elif choice == '7':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid option, please choose a number between 1 and 7.")

if __name__ == "__main__":
    main()
#ex4
log_data = """
2025-09-18 09:15:23 [INFO] - L'utilisateur 'admin' s'est connecté.
2025-09-18 09:22:41 [ERROR] - Échec de la connexion à la base de données.
2025-09-18 09:45:41 [ERROR] - Échec de la connexion au serveur .
2025-09-18 09:23:15 [WARNING] - Le temps de réponse du disque est élevé.
2025-09-18 10:05:00 [INFO] - Sauvegarde nocturne terminée.
2025-09-18 10:11:34 [ERROR] - Expiration de l'authentification de l'utilisateur.
"""
# 2. Améliorer la fonction d'analyse
def analyser_fichier_log(log_data):
    lignes = log_data.strip().split("\n")
    comptes_par_niveau = {"INFO": 0,"WARNING":0, "ERROR": 0}
    comptes_horaires = {}
    erreurs_uniques = set()
# 3. Boucle d'analyse avancée
    for ligne in lignes :
        if not ligne.strip():
            continue
        #Découpage
        date_heure, reste = ligne.split('[',1 )
        heure = date_heure.split()[1][:2]
        niveau,message = reste.split(']',1 )
        niveau = niveau.strip()
# 4. Mettre à jour les structures de données
        # Compte niveau
        if niveau in comptes_par_niveau:
            comptes_par_niveau[niveau] += 1
         # Compte horaire
        comptes_horaires[heure] = comptes_horaires.get(heure, 0) + 1
        # Erreurs uniques
        if niveau == "ERROR":
            erreurs_uniques.add(message.strip())
# 5. Retourner le résultat complet
    return {
        "comptes_par_niveau": comptes_par_niveau,
        "comptes_horaires": comptes_horaires,
        "erreurs_uniques": erreurs_uniques
}
# 6. Générer le rapport complet
def generer_rapport(log_data):
    resultats = analyser_fichier_log(log_data)
    print("=======Rapport d'Analyse de Log Complet ===========\n")
    print("-----Comptes par Niveau de Log -----")
    for niveau, count in resultats["comptes_par_niveau"].items():
        print(f"{niveau}: {count}")
    print()
    print("--- Événements par Heure ---")
    for heure, count in sorted(resultats["comptes_horaires"].items()):
        print(f"Heure {heure}: {count} événements")
    print()
    print("--- Messages d'Erreur Uniques ---")
    for erreur in resultats["erreurs_uniques"]:
        print(f"- {erreur}")
    print("\n============================================")
# Appel
generer_rapport(log_data)
#ex5
# 1. Structure de départ
transactions = []
# 2. Affiner ajouter_transaction
def ajouter_transaction():
    while True:
        type_transaction = input("Type (revenu/dépense) : ").strip().lower()
        if type_transaction in ["revenu" , "dépense"]:
            break
        print("type invalide.")
    while True:
        try :
            montant = float(input("Montant (€) : "))
            break
        except ValueError :
            print("Montant invalide.")
    categorie = input("Catégorie : ").strip()
    transactions.append({"type" : type_transaction, "montant":montant, "categorie" :categorie})
    print("Transaction ajoutée !")
# 3. Créer de nouvelles fonctions de visualisation
def voir_toutes_transactions():
    for t in transactions :
        print(f"{t['type'].capitalize()} - {t['montant']}€ {t['categorie']}")
def voir_par_categorie():
    categorie ={}
    for t in transactions :
        cat = t['categorie']
        categorie[cat] = categorie.get(cat, 0) + t['montant'] * (-1 if t['type'] == 'dépense' else 1 )
        for cat , montant in categorie.items():
            print(f"{cat} : {montant:.2f}€")
# 4. Mettre à niveau calculer_resume()
def calculer_resume() :
    revenu = sum(t['montant'] for t in transactions if t['type'] == 'revenu')
    depenses = sum(t['montant'] for t in transactions if t['type'] == 'dépense')
    net = revenu - depenses
    depenses_par_cat = {}
    for t in transactions:
        if t['type'] == 'dépense':
            cat = t['categorie']
            depenses_par_cat[cat] = depenses_par_cat.get(cat, 0) + t['montant']
    resume = {
        "revenu": revenu,
        "depenses": depenses,
        "net": net,
        "depenses_par_cat": depenses_par_cat,
        "pourcentages": {cat: (m / depenses * 100) for cat, m in depenses_par_cat.items()} if depenses else {}
    }
    return resume
# 5. Mettre à niveau `imprimer_rapport()
def imprimer_rapport():
    resume = calculer_resume()
    print("\n===== Résumé Financier =====")
    print(f"Revenu Total:    {resume['revenu']:.2f}€")
    print(f"Dépenses Totales: -{resume['depenses']:.2f}€")
    print("-------------------------------")
    print(f"Épargne Nette:   {resume['net']:.2f}€")
    print("\n--- Dépenses par Catégorie ---")
    for cat, montant in resume["depenses_par_cat"].items():
        pourcent = resume["pourcentages"][cat]
        print(f"{cat.capitalize():<12} {montant:.2f}€ ({pourcent:.1f}%)")
    print("==============================\n")
# 6. Mettre à jour main()
def main():
    while True:
        print("\nMenu:")
        print("1. Ajouter une transaction")
        print("2. Voir toutes les transactions")
        print("3. Voir transactions par catégorie")
        print("4. Imprimer le rapport")
        print("5. Quitter")
        choix = input("Choisissez une option : ")
        if choix == '1':
            ajouter_transaction()
        elif choix == '2':
            voir_toutes_transactions()
        elif choix == '3':
            voir_par_categorie()
        elif choix == '4':
            imprimer_rapport()
        elif choix == '5':
            print("Au revoir !")
            break
        else:
            print("Option invalide.")
main()