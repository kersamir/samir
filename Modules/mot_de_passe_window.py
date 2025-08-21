import re
from PyQt5.QtWidgets import QMainWindow, QMessageBox
from Verification_mot_de_passe import Ui_verif_pass
from Tests.test_motdepasse import TestMotDePasse  # adapte selon chemin

class MotDePasseWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_verif_pass()
        self.ui.setupUi(self)

        self.ui.pushButton.clicked.connect(self.verifier_mdp)
        self.ui.pushButton_3.clicked.connect(self.effacer)
        self.ui.pushButton_4.clicked.connect(self.close_window)
        self.ui.pushButton_5.clicked.connect(self.lancer_test_unitaire)

    def verifier_mdp(self): # Vérifie la force du mot de passe saisi
        mdp = self.ui.lineEdit.text()
        force = 0
        if len(mdp) == 0:
            QMessageBox.warning(self, "Erreur", "Veuillez saisir un mot de passe")
            return

        if len(mdp) >= 8:
            force += 1
        if re.search(r'[A-Z]', mdp):
            force += 1
        if re.search(r'[a-z]', mdp):
            force += 1
        if re.search(r'[0-9]', mdp):
            force += 1
        if re.search(r'[!@#$%^&*(),.?":{}|<>]', mdp): #  Vérifie la présence de caractères spéciaux
            force += 1

        if force <= 2:
            h = "Mot de passe faible"
            self.ui.label_3.setStyleSheet("color: red;")
        elif force in [3, 4]:
            h = "Mot de passe moyen"
            self.ui.label_3.setStyleSheet("color: orange;")
        else:
            h = "Mot de passe fort"
            self.ui.label_3.setStyleSheet("color: green;")

        self.ui.label_3.setText(h)

    def effacer(self): # Efface le champ de saisie et le label de force du mot de passe
        self.ui.lineEdit.clear()
        self.ui.label_3.setText("")

    def close_window(self): # Ferme la fenêtre de l'application
        reply = QMessageBox.question(self, "Confirmation", "Voulez-vous vraiment quitter ?",
                                     QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if reply == QMessageBox.Yes:
            self.close()

    def lancer_test_unitaire(self): # Lance les tests unitaires pour vérifier la force du mot de passe
        test = TestMotDePasse(self.ui)
        succes, message = test.executer()
        if succes:
            QMessageBox.information(self, "Test Unitaire", message)
        else:
            QMessageBox.critical(self, "Test Unitaire", message)
