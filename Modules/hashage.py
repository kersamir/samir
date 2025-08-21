from PyQt5.QtWidgets import QMainWindow, QMessageBox
from Generateur_Hash import Ui_hash
import hashlib
from Tests.test_hashage import TestHashage  # Import de la classe de test

class MonApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_hash()
        self.ui.setupUi(self)

        self.ui.pushButton.clicked.connect(self.generer_hash) # Connecte le bouton de génération de hash    
        self.ui.pushButton_3.clicked.connect(self.effacer) # Efface les champs de saisie
        self.ui.pushButton_4.clicked.connect(self.fermer_fenetre)
        self.ui.pushButton_5.clicked.connect(self.lancer_test_unitaire)

    def generer_hash(self):     # Génère le hash en fonction de l'algorithme sélectionné
        texte = self.ui.lineEdit.text() 
        if self.ui.radioButton.isChecked():
            h = hashlib.sha256(texte.encode('utf-8')).hexdigest() # Utilisation de SHA256
        elif self.ui.radioButton_2.isChecked():
            h = hashlib.md5(texte.encode('utf-8')).hexdigest()   # Utilisation de MD5
        else:
            QMessageBox.warning(self, "Erreur", "Veuillez sélectionner un algorithme.")
            return
        self.ui.lineEdit_3.setText(h)
        self.ui.lineEdit_3.setReadOnly(True) # Affiche le hash généré dans le champ de texte
        return h

    def effacer(self): # Efface les champs de saisie
        self.ui.lineEdit.clear()
        self.ui.lineEdit_3.clear()
        self.ui.radioButton.setAutoExclusive(False)
        self.ui.radioButton.setChecked(False)
        self.ui.radioButton_2.setChecked(False)
        self.ui.radioButton.setAutoExclusive(True)

    def fermer_fenetre(self): # Ferme la fenêtre de l'application
        reply = QMessageBox.question(
            self, "Confirmation", "Voulez-vous vraiment quitter ?",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            self.close()

    def lancer_test_unitaire(self): # Lance les tests unitaires pour vérifier le bon fonctionnement des algorithmes de hashage
        test = TestHashage(self.ui)
        if test.executer():
            QMessageBox.information(self, "Test Unitaire", "✅ Tests SHA256 et MD5 réussis !")
        else:
            QMessageBox.critical(self, "Test Unitaire", "❌ Échec du test unitaire.")
