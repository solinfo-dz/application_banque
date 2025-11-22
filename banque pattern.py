# ============================================================
# 📘 APPLICATION BANCAIRE AVEC PATRONS DE CONCEPTION
# ============================================================
# Design Patterns utilisés :
#   1️⃣ Singleton  → Banque (une seule instance)
#   2️⃣ Strategy   → Calcul des frais de retrait
#   3️⃣ Observer   → Notification du manager sur les opérations
# ============================================================

from datetime import datetime

# ============================================================
# 🧱 CLASSE OPERATION
# ============================================================
# Rôle : représente une transaction (dépôt ou retrait)
# Type : Classe "métier"
# ============================================================
class Operation:
    def __init__(self, type_op: str, montant: float):
        self.date = datetime.now()
        self.type = type_op
        self.montant = montant

    def afficher_details(self):
        return f"[{self.date.strftime('%Y-%m-%d %H:%M:%S')}] {self.type} : {self.montant:.2f} €"


# ============================================================
# ⚙️ STRATEGY : CALCUL DES FRAIS
# ============================================================
# Interface de stratégie
class FraisStrategy:
    def calculer_frais(self, montant: float) -> float:
        raise NotImplementedError("Cette méthode doit être implémentée dans une sous-classe.")

# Stratégie 1 : frais fixes
class FraisFixeStrategy(FraisStrategy):
    def calculer_frais(self, montant: float) -> float:
        return 2.0  # frais constants

# Stratégie 2 : frais proportionnels (ex: 2%)
class FraisPourcentageStrategy(FraisStrategy):
    def calculer_frais(self, montant: float) -> float:
        return montant * 0.02  # 2% de frais

# Stratégie 3 : aucun frais (ex: comptes premium)
class PasDeFraisStrategy(FraisStrategy):
    def calculer_frais(self, montant: float) -> float:
        return 0.0


# ============================================================
# 🔔 OBSERVER : MANAGER / OBSERVATEUR
# ============================================================
class Observateur:
    """Interface pour les observateurs."""
    def mettre_a_jour(self, message: str):
        raise NotImplementedError

class Manager(Observateur):
    """Manager qui reçoit les notifications."""
    def mettre_a_jour(self, message: str):
        print(f"[📢 Manager] Notification reçue : {message}")


# ============================================================
# 💳 CLASSE COMPTE (Observable)
# ============================================================
# Rôle : représente un compte individuel.
# Type : Classe "métier" + "sujet observable"
# ============================================================
class Compte:
    def __init__(self, numero: str, titulaire: str, solde_initial: float = 0.0, strategie_frais: FraisStrategy = None):
        self.numero = numero
        self.titulaire = titulaire
        self.solde = solde_initial
        self.operations = []
        self.strategie_frais = strategie_frais or FraisFixeStrategy()
        self.observateurs = []

    # --- Méthodes d'observation ---
    def ajouter_observateur(self, obs: Observateur):
        self.observateurs.append(obs)

    def notifier(self, message: str):
        for obs in self.observateurs:
            obs.mettre_a_jour(message)

    # --- Méthodes de gestion ---
    def deposer(self, montant: float):
        if montant <= 0:
            raise ValueError("Le montant du dépôt doit être positif.")
        self.solde += montant
        operation = Operation("Dépôt", montant)
        self.operations.append(operation)
        self.notifier(f"{self.titulaire} a déposé {montant:.2f} € sur le compte {self.numero}.")

    def retirer(self, montant: float):
        if montant <= 0:
            raise ValueError("Le montant du retrait doit être positif.")
        frais = self.strategie_frais.calculer_frais(montant)
        total = montant + frais
        if total > self.solde:
            raise ValueError("Solde insuffisant.")
        self.solde -= total
        operation = Operation(f"Retrait (frais={frais:.2f})", montant)
        self.operations.append(operation)
        self.notifier(f"{self.titulaire} a retiré {montant:.2f} € (frais {frais:.2f} €).")

    def afficher_historique(self):
        print(f"\nHistorique du compte {self.numero} ({self.titulaire}) :")
        for op in self.operations:
            print("  ", op.afficher_details())
        print(f"➡️ Solde actuel : {self.solde:.2f} €\n")


# ============================================================
# 🏦 SINGLETON : CLASSE BANQUE
# ============================================================
# Rôle : Gère l’ensemble des comptes.
# Type : Classe "contrôleur" + Singleton
# ============================================================
class Banque:
    _instance = None  # variable de classe pour stocker l’unique instance

    def __new__(cls, nom: str):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.nom = nom
            cls._instance.comptes = {}
        return cls._instance

    def ajouter_compte(self, compte: Compte):
        if compte.numero in self.comptes:
            raise ValueError("Un compte avec ce numéro existe déjà.")
        self.comptes[compte.numero] = compte

    def afficher_tous_comptes(self):
        print(f"\n🏦 Banque : {self.nom}")
        for compte in self.comptes.values():
            print(f" - {compte.numero} : {compte.titulaire}, solde = {compte.solde:.2f} €")
        print("-----------------------------")


# ============================================================
# 🎯 PROGRAMME PRINCIPAL (Démo)
# ============================================================
if __name__ == "__main__":
    # --- Création du manager (observateur) ---
    manager = Manager()

    # --- Création de la banque (Singleton) ---
    banque1 = Banque("Banque Centrale")
    banque2 = Banque("Autre Banque")
    print("Banque1 et Banque2 sont-elles identiques ?", banque1 is banque2)  # True ✅

    # --- Création des comptes avec stratégies différentes ---
    c1 = Compte("C001", "Alice", 500, FraisFixeStrategy())
    c2 = Compte("C002", "Bob", 800, FraisPourcentageStrategy())
    c3 = Compte("C003", "Charlie", 1000, PasDeFraisStrategy())

    # --- Ajout des observateurs ---
    c1.ajouter_observateur(manager)
    c2.ajouter_observateur(manager)
    c3.ajouter_observateur(manager)

    # --- Ajout des comptes à la banque ---
    banque1.ajouter_compte(c1)
    banque1.ajouter_compte(c2)
    banque1.ajouter_compte(c3)

    # --- Exécution de quelques opérations ---
    c1.deposer(100)
    c1.retirer(50)
    c2.retirer(100)
    c3.deposer(200)

    # --- Affichage final ---
    banque1.afficher_tous_comptes()
    c1.afficher_historique()
    c2.afficher_historique()
    c3.afficher_historique()
