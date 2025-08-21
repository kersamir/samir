from PyQt5 import QtCore
from PyQt5.QtWidgets import QMainWindow, QMessageBox
from Tests.test_chiffrement import TestChiffrement  # adapte selon ton chemin
from chiffrement_dechiffrement import Ui_Chiffrement

class MonApp1(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Chiffrement()
        self.ui.setupUi(self)

        self.ui.pushButton.clicked.connect(self.on_chiffrer)
        self.ui.pushButton_2.clicked.connect(self.on_dechiffrer)
        self.ui.pushButton_3.clicked.connect(self.effacer)
        self.ui.pushButton_4.clicked.connect(self.close)
        self.ui.pushButton_5.clicked.connect(self.lancer_test_unitaire)

    def chiffrer_cesar(self, text, decalage): # Chiffrement de César
        resultat = ""
        for c in text:
            if c.isalpha():
                base = ord('A') if c.isupper() else ord('a') # Détermine la base selon la casse
                resultat += chr((ord(c) - base + decalage) % 26 + base) # Applique le décalage
            else:
                resultat += c
        return resultat

    def dechiffrer_cesar(self, text, decalage): # Déchiffrement de César
        return self.chiffrer_cesar(text, -decalage)

    def on_chiffrer(self): # Chiffre le texte en utilisant le chiffrement de César
        texte = self.ui.lineEdit.text()
        if len(texte) != 0:
            try:
                decalage = int(self.ui.lineEdit_2.text()) # Récupère le décalage
            except ValueError:
                QMessageBox.warning(self, "Erreur", "La clé doit être un nombre entier.")
                return
            res = self.chiffrer_cesar(texte, decalage)
            self.ui.lineEdit_3.setText(res)
            self.ui.lineEdit_3.setReadOnly(True)
        else:
            QMessageBox.warning(self, "Erreur", "Le champ Texte doit contenir une chaîne de caractères.")

    def on_dechiffrer(self):  # Déchiffre le texte en utilisant le déchiffrement de César
        texte = self.ui.lineEdit.text()
        if len(texte) != 0:
            try:
                decalage = int(self.ui.lineEdit_2.text()) # Récupère le décalage
            except ValueError:
                QMessageBox.warning(self, "Erreur", "Clé invalide")
                return
            res = self.dechiffrer_cesar(texte, decalage) # 
            self.ui.lineEdit_3.setText(res)
            self.ui.lineEdit_3.setReadOnly(True)
        else:
            QMessageBox.warning(self, "Erreur", "Le champ Texte doit contenir une chaîne de caractères.")

    def effacer(self): # Efface les champs de saisie
        self.ui.lineEdit.clear()
        self.ui.lineEdit_2.clear()
        self.ui.lineEdit_3.clear()

    def close(self): # Ferme la fenêtre de l'application
        reply = QMessageBox.question(
            self,
            "Confirmation",
            "Voulez-vous vraiment quitter ?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            super().close()

    def lancer_test_unitaire(self): # Lance les tests unitaires pour vérifier le bon fonctionnement du chiffrement et déchiffrement
        test = TestChiffrement(self.ui)
        if test.executer():
            QMessageBox.information(self, "Test Unitaire", "✅ Tests Chiffrement / Déchiffrement réussis !")
        else:
            QMessageBox.critical(self, "Test Unitaire", "❌ Échec du test unitaire.")