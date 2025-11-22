from datetime import datetime

class Banque:
    """
    Classe représentant une banque qui gère plusieurs comptes.
    """
    def __init__(self, numero: str, intitule: str):
        self.numero = numero
        self.intitule = intitule
        self.comptes = {}  # Dictionnaire : {numero_compte: Compte}

    def ajouter_compte(self, compte):
        """Ajoute un compte à la banque."""
        if compte.numero in self.comptes:
            raise ValueError(f"Le compte {compte.numero} existe déjà.")
        self.comptes[compte.numero] = compte

    def get_compte(self, numero):
        """Recherche un compte par son numéro."""
        return self.comptes.get(numero)

    def afficher_comptes(self):
        """Affiche la liste des comptes."""
        print(f"--- Banque {self.intitule} ---")
        for compte in self.comptes.values():
            print(f"{compte.numero} | {compte.proprietaire} | Solde : {compte.solde:.2f} €")
        print("------------------------------\n")


class Compte:
    """
    Classe représentant un compte bancaire appartenant à un client.
    """
    def __init__(self, numero: str, proprietaire: str, solde: float = 0.0):
        self.numero = numero
        self.proprietaire = proprietaire
        self.solde = solde
        self.transactions = []  # Historique des transactions

    def ajouter_transaction(self, transaction):
        """Ajoute une transaction à l'historique."""
        self.transactions.append(transaction)

    def afficher_historique(self):
        """Affiche toutes les transactions du compte."""
        print(f"Historique du compte {self.numero} ({self.proprietaire}) :")
        for t in self.transactions:
            print("  ", t)
        print(f"Solde actuel : {self.solde:.2f} €\n")


class Transaction:
    """
    Classe représentant une transaction bancaire (dépôt ou retrait).
    """
    def __init__(self, numero: str, type_op: str, montant: float, numero_compte: str):
        if type_op not in ("depot", "retrait"):
            raise ValueError("Le type d'opération doit être 'depot' ou 'retrait'.")
        if montant <= 0:
            raise ValueError("Le montant doit être positif.")

        self.numero = numero
        self.type_op = type_op
        self.montant = montant
        self.date = datetime.now()
        self.numero_compte = numero_compte

    def executer(self, compte: Compte):
        """
        Exécute la transaction sur le compte associé :
        - dépôt → augmente le solde
        - retrait → diminue le solde
        """
        if self.type_op == "depot":
            compte.solde += self.montant
        elif self.type_op == "retrait":
            if compte.solde < self.montant:
                raise ValueError("Solde insuffisant pour le retrait.")
            compte.solde -= self.montant

        # Ajout de la transaction à l’historique du compte
        compte.ajouter_transaction(self)

    def __str__(self):
        return f"[{self.date.strftime('%Y-%m-%d %H:%M:%S')}] {self.type_op.upper()} : {self.montant:.2f} €"


# ========================================================
# 🧪 Exemple d'utilisation
# ========================================================
if __name__ == "__main__":
    # Création de la banque
    b1 = Banque("B001", "Banque Centrale")

    # Création de comptes
    c1 = Compte("C001", "Alice", 500)
    c2 = Compte("C002", "Bob", 1000)

    # Ajout à la banque
    b1.ajouter_compte(c1)
    b1.ajouter_compte(c2)

    # Transactions
    t1 = Transaction("T001", "depot", 200, "C001")
    t2 = Transaction("T002", "retrait", 100, "C001")
    t3 = Transaction("T003", "retrait", 300, "C002")

    # Exécution
    t1.executer(c1)
    t2.executer(c1)
    t3.executer(c2)

    # Affichage des résultats
    b1.afficher_comptes()
    c1.afficher_historique()
    c2.afficher_historique()
