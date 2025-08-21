import ipaddress
import os
import json
from PyQt5 import QtWidgets, QtCore
from PyQt5.QtWidgets import QMessageBox

from Modules.chiffrement import MonApp1
from Modules.hashage import MonApp
from Modules.mot_de_passe_window import MotDePasseWindow
from Fenetre_principale_FINALE import Ui_MainWindow
from Fenetre_ajouter_FINALE import Ui_Dialog as Ui_FenetreAjouter
from Fenetre_Modifier_FINALE import Ui_FenetreModifier
from Liste_FINALE import Ui_FenetreListe

class MainApp(QtWidgets.QMainWindow):
    JSON_FILE = "regles.json" # Chemin du fichier JSON pour les règles

    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        # Ouverture des fenêtres via le menu    
        self.ui.actionAjouter_une_R_gle.triggered.connect(self.ouvrir_fenetre_ajouter)
        self.ui.actionModifier_une_R_gle.triggered.connect(self.ouvrir_fenetre_modifier)
        self.ui.actionAfficher_les_r_gles_du_Parfeu.triggered.connect(self.ouvrir_fenetre_liste)
        self.ui.actionFermer.triggered.connect(self.close)
        self.ui.actionchiffrement_d_chiffrement_de_texte.triggered.connect(self.ouvrir_fenetre_chiffrement)
        self.ui.actionHashage.triggered.connect(self.ouvrir_fenetre_Hash)
        self.ui.actionG_n_rateur_de_mots_de_passe.triggered.connect(self.ouvrir_fenetre_mot_de_passe)
        self.ui.action_propos_de.triggered.connect(self.afficher_a_propos)

    #  Affiche une boîte de dialogue avec un message
    
    def afficher_message(self, titre, message, icone=QMessageBox.Information):
        msg = QMessageBox(self)
        msg.setWindowTitle(titre)
        msg.setText(message)
        msg.setIcon(icone) # Définit l'icône de la boîte de dialogue
        msg.exec()

   #  Affiche une boîte de dialogue avec un message de confirmation (Oui/Non)    
    def question_confirmation(self, titre, question):
        reponse = QMessageBox.question(self, titre, question,
                                       QMessageBox.Yes | QMessageBox.No,
                                       QMessageBox.No)
        return reponse == QMessageBox.Yes
    
    # Vérifie si une adresse IP est valide (IPv4 et IPv6)
    
    def valider_ip(self, ip_str):
        try:
            ipaddress.ip_address(ip_str) # Utilise ipaddress pour valider l'IP
            return True
        except ValueError:
            return False
        
    # Vérifie si un port est valide (nombre entre 1 et 65535)
    
    def valider_port(self, port_str):
        if port_str.isdigit():
            port_num = int(port_str)
            return 1 <= port_num <= 65535
        return False

# Charge les règles depuis un fichier JSON (retourne [] si vide ou invalide)

    def charger_regles(self):
        if os.path.exists(self.JSON_FILE):
            try:
                with open(self.JSON_FILE, "r") as f:
                    return json.load(f)
            except json.JSONDecodeError:
                return []
        return []

    # Sauvegarde les règles dans un fichier JSON
    
    def sauvegarder_regles(self, regles):
        with open(self.JSON_FILE, "w") as f:
            json.dump(regles, f, indent=4) # Indentation pour une meilleure lisibilité

    # --- Fenêtre ajout --- 
    def ouvrir_fenetre_ajouter(self):
        self.dialog_ajout = QtWidgets.QDialog(self)
        self.ui_ajout = Ui_FenetreAjouter()
        self.ui_ajout.setupUi(self.dialog_ajout)

        self.ui_ajout.pushButton_6.clicked.connect(lambda: self.verifier_ip(self.ui_ajout.lineEdit, "Source"))
        self.ui_ajout.pushButton_5.clicked.connect(lambda: self.verifier_ip(self.ui_ajout.lineEdit_2, "Destination"))
        self.ui_ajout.pushButton_7.clicked.connect(lambda: self.verifier_port(self.ui_ajout.lineEdit_3))
        self.ui_ajout.pushButton.clicked.connect(self.ajouter_regle_json)
        self.ui_ajout.pushButton_3.clicked.connect(self.confirmer_fermeture_dialog_ajout)
        self.ui_ajout.pushButton_4.clicked.connect(self.effacer_donnees_dialog_ajout)

        self.dialog_ajout.exec()
        
    # Vérifie si l'IP saisie est valide et affiche un message correspondant

    def verifier_ip(self, line_edit, type_ip):
        ip = line_edit.text().strip()
        if self.valider_ip(ip):
            self.afficher_message("Adresse IP", f"L'adresse IP {type_ip} '{ip}' est valide.")
        else:
            self.afficher_message("Erreur", f"L'adresse IP {type_ip} '{ip}' est invalide.", QMessageBox.Warning)

    # Vérifie si le port saisi est valide et affiche un message d’information ou d’erreur

    def verifier_port(self, line_edit):
        port = line_edit.text().strip()
        if self.valider_port(port):
            self.afficher_message("Numéro de port", f"Le numéro de port '{port}' est valide.")
        else:
            self.afficher_message("Erreur", f"Le numéro de port '{port}' est invalide. Il doit être un nombre entre 1 et 65535.", QMessageBox.Warning)

    # Ajoute une nouvelle règle dans le fichier JSON après validation des champs, IP, port et protocole

    def ajouter_regle_json(self):
        ip_source = self.ui_ajout.lineEdit.text().strip()
        ip_destination = self.ui_ajout.lineEdit_2.text().strip()
        port_str = self.ui_ajout.lineEdit_3.text().strip()
        protocole = None
        
        # Vérifie que tous les champs obligatoires sont remplis
        
        
        if not ip_source or not ip_destination or not port_str:
            self.afficher_message("Champs manquants", "Veuillez remplir tous les champs.", QMessageBox.Warning)
            return

        if not self.valider_ip(ip_source):
            self.afficher_message("Erreur", f"L'adresse IP source '{ip_source}' est invalide.", QMessageBox.Warning)
            return

        if not self.valider_ip(ip_destination):
            self.afficher_message("Erreur", f"L'adresse IP destination '{ip_destination}' est invalide.", QMessageBox.Warning)
            return

        if not self.valider_port(port_str):
            self.afficher_message("Erreur", f"Le numéro de port '{port_str}' est invalide.", QMessageBox.Warning)
            return

        if self.ui_ajout.radioButton.isChecked():
            protocole = "TCP"
        elif self.ui_ajout.radioButton_2.isChecked():
            protocole = "UDP"
        elif self.ui_ajout.radioButton_3.isChecked():
            protocole = "ICMP"
        else:
            self.afficher_message("Choix requis", "Veuillez sélectionner un protocole.", QMessageBox.Warning)
            return

        action = self.ui_ajout.comboBox.currentText().strip()
        if action == "Veuillez choisir une Action":
            self.afficher_message("Action manquante", "Veuillez choisir une action dans la liste déroulante.", QMessageBox.Warning)
            return
        
        # Crée la nouvelle règle et charge les règles existantes depuis le fichier JSON
        
        nouvelle_regle = {
            "ip_source": ip_source,
            "ip_destination": ip_destination,
            "port": int(port_str),
            "protocole": protocole,
            "action": action
        }

        regles = self.charger_regles()

        # Vérifie si la règle existe déjà pour éviter les doublons
     
        if nouvelle_regle in regles:
            self.afficher_message("Doublon", "Cette règle existe déjà dans le fichier.", QMessageBox.Warning)
            return

        regles.append(nouvelle_regle)
        self.sauvegarder_regles(regles)

        reponse = QMessageBox.question(
            self.dialog_ajout,
            "Succès",
            "La règle a été ajoutée avec succès.\nVoulez-vous ajouter une autre règle ?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.Yes
        )
        if reponse == QMessageBox.Yes:
            self.effacer_donnees_dialog_ajout()
        else:
            self.dialog_ajout.close()

    # Demande confirmation avant de fermer la fenêtre d'ajout de règle
    
    def confirmer_fermeture_dialog_ajout(self):
        if self.question_confirmation("Confirmation", "Voulez-vous vraiment fermer la fenêtre ?"):
            self.dialog_ajout.close()
            
    # Efface les champs de saisie et réinitialise les sélections du dialogue d'ajout après confirmation

    def effacer_donnees_dialog_ajout(self):
        if self.question_confirmation("Confirmation", "Voulez-vous vraiment effacer les données ?"):
            self.ui_ajout.lineEdit.clear()
            self.ui_ajout.lineEdit_2.clear()
            self.ui_ajout.lineEdit_3.clear()
            for rb in (self.ui_ajout.radioButton, self.ui_ajout.radioButton_2, self.ui_ajout.radioButton_3):
                rb.setAutoExclusive(False)
                rb.setChecked(False)
                rb.setAutoExclusive(True)
            self.ui_ajout.comboBox.setCurrentIndex(0)

    # --- Fenêtre liste ---
    def ouvrir_fenetre_liste(self):
        self.dialog_liste = QtWidgets.QDialog(self)
        self.ui_liste = Ui_FenetreListe()
        self.ui_liste.setupUi(self.dialog_liste)

        self.ui_liste.pushButton_3.clicked.connect(self.dialog_liste.close)
        self.ui_liste.pushButton_modifier.clicked.connect(self.ouvrir_fenetre_modifier_depuis_liste)
        self.ui_liste.pushButton_supprimer.clicked.connect(self.supprimer_regle_depuis_liste)

        self.charger_regles_table()

        self.dialog_liste.exec()
        
    # Charge les règles depuis le fichier JSON et les affiche dans le QTableWidget

    def charger_regles_table(self):
        regles = self.charger_regles()
        headers = list(regles[0].keys()) if regles else []
        
        # Configure le tableau
        
        self.ui_liste.tableWidget.setColumnCount(len(headers))
        self.ui_liste.tableWidget.setRowCount(len(regles))
        self.ui_liste.tableWidget.setHorizontalHeaderLabels([h.upper() for h in headers])
        self.ui_liste.tableWidget.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        
        # Remplit le tableau avec les règles
        
        for row_idx, regle in enumerate(regles):
            for col_idx, key in enumerate(headers):
                item = QtWidgets.QTableWidgetItem(str(regle.get(key, "")))
                item.setFlags(item.flags() & ~QtCore.Qt.ItemIsEditable)
                self.ui_liste.tableWidget.setItem(row_idx, col_idx, item)
                
        # Ajuste la taille des colonnes et des lignes
        self.ui_liste.tableWidget.resizeColumnsToContents()
        
        for col in range(self.ui_liste.tableWidget.columnCount()):
            current_width = self.ui_liste.tableWidget.columnWidth(col)
            self.ui_liste.tableWidget.setColumnWidth(col, int(current_width * 1.3))

        self.ui_liste.tableWidget.resizeRowsToContents()
        
        # Active le tri et ajuste la dernière colonne
        
        self.ui_liste.tableWidget.setSortingEnabled(True)
        self.ui_liste.tableWidget.horizontalHeader().setStretchLastSection(True)

    # Ouvre la fenêtre de modification d'une règle sélectionnée dans le tableau

    def ouvrir_fenetre_modifier_depuis_liste(self):
        selection = self.ui_liste.tableWidget.selectedItems()
        if not selection:
            self.afficher_message("Erreur", "Veuillez sélectionner une règle à modifier.", QMessageBox.Warning)
            return

        row = selection[0].row()
        regles = self.charger_regles()

        if row >= len(regles):
            self.afficher_message("Erreur", "Règle introuvable dans le fichier.", QMessageBox.Warning)
            return

        regle = regles[row]

        dialog_modifier = QtWidgets.QDialog(self)
        ui_modifier = Ui_FenetreModifier()
        ui_modifier.setupUi(dialog_modifier)

        # Remplit les champs avec les données de la règle
        ui_modifier.lineEdit.setText(regle.get("ip_source", ""))
        ui_modifier.lineEdit_2.setText(regle.get("ip_destination", ""))
        ui_modifier.lineEdit_3.setText(str(regle.get("port", "")))

        protocole = regle.get("protocole", "").upper()
        if protocole == "TCP":
            ui_modifier.radioButton.setChecked(True)
        elif protocole == "UDP":
            ui_modifier.radioButton_2.setChecked(True)
        elif protocole == "ICMP":
            ui_modifier.radioButton_3.setChecked(True)

        index_action = ui_modifier.comboBox.findText(regle.get("action", ""), QtCore.Qt.MatchFixedString)
        if index_action >= 0:
            ui_modifier.comboBox.setCurrentIndex(index_action)

        # Fonction interne pour sauvegarder les modifications
        
        def sauvegarder_modification():
            ip_source = ui_modifier.lineEdit.text().strip()
            ip_destination = ui_modifier.lineEdit_2.text().strip()
            port_str = ui_modifier.lineEdit_3.text().strip()
            
            # Validation des champs
            
            if not ip_source or not ip_destination or not port_str.isdigit():
                self.afficher_message("Erreur", "Veuillez remplir correctement tous les champs.", QMessageBox.Warning)
                return

            if not self.valider_ip(ip_source):
                self.afficher_message("Erreur", f"L'adresse IP source '{ip_source}' est invalide.", QMessageBox.Warning)
                return

            if not self.valider_ip(ip_destination):
                self.afficher_message("Erreur", f"L'adresse IP destination '{ip_destination}' est invalide.", QMessageBox.Warning)
                return

            if not self.valider_port(port_str):
                self.afficher_message("Erreur", f"Le numéro de port '{port_str}' est invalide.", QMessageBox.Warning)
                return
            
            # Détermination du protocole
            
            protocole = None
            if ui_modifier.radioButton.isChecked():
                protocole = "TCP"
            elif ui_modifier.radioButton_2.isChecked():
                protocole = "UDP"
            elif ui_modifier.radioButton_3.isChecked():
                protocole = "ICMP"
            else:
                self.afficher_message("Erreur", "Veuillez sélectionner un protocole.", QMessageBox.Warning)
                return

            # Mise à jour de la règle
            
            nouvelle_regle = {
                "ip_source": ip_source,
                "ip_destination": ip_destination,
                "port": int(port_str),
                "protocole": protocole,
                "action": ui_modifier.comboBox.currentText()
            }

            regles[row] = nouvelle_regle # Met à jour la règle sélectionnée
            self.sauvegarder_regles(regles) # Sauvegarde les modifications

            self.afficher_message("Succès", "Règle modifiée avec succès.")
            dialog_modifier.accept() # Ferme la fenêtre de modification
            self.charger_regles_table()  # Actualise la liste

        # Connexion du bouton Sauvegarder
        
        ui_modifier.pushButton_2.clicked.connect(sauvegarder_modification)

        dialog_modifier.exec()

    # Supprime la règle sélectionnée dans le tableau après confirmation
    
    def supprimer_regle_depuis_liste(self):
        selected_items = self.ui_liste.tableWidget.selectedItems()
        if not selected_items:
            self.afficher_message("Erreur", "Veuillez sélectionner une règle à supprimer.", QMessageBox.Warning)
            return

        row = selected_items[0].row() # Vérifie la ligne sélectionnée
        if not self.question_confirmation("Confirmation", "Voulez-vous vraiment supprimer cette règle ?"):
            return

        regles = self.charger_regles()
        if row < len(regles):
            regles.pop(row) # Supprime la règle sélectionnée
            self.sauvegarder_regles(regles) 
            self.charger_regles_table()   # Actualise la liste
            self.afficher_message("Suppression", "La règle a été supprimée avec succès.")

    # Ouvre la fenêtre de chiffrement/déchiffrement
     
    def ouvrir_fenetre_modifier(self):
        dialog = QtWidgets.QDialog(self) # Crée une instance de QDialog
        ui_modifier = Ui_FenetreModifier() # Crée une instance de l'interface de modification
        ui_modifier.setupUi(dialog)
        dialog.exec()
    
    # Ouvre la fenêtre de modification d'une règle
    
    def ouvrir_fenetre_chiffrement(self):
        self.fenetre_chiffrement = MonApp1()
        self.fenetre_chiffrement.show()
        
    # Ouvre la fenêtre de hashage
    
    def ouvrir_fenetre_Hash(self):
        self.fenetre_hash = MonApp()  # Instancie la fenêtre hash
        self.fenetre_hash.show()      # Affiche la fenêtre hash

    # Ouvre la fenêtre générateur de mots de passe
    
    def ouvrir_fenetre_mot_de_passe(self):
        self.fenetre_mdp = MotDePasseWindow()
        self.fenetre_mdp.show()
    
    # Affiche la fenêtre "À propos" avec les informations sur l'application
    
    def afficher_a_propos(self):
        texte = (
            "<b>À propos</b><br><br>"
            "Application <b>CyberWall-Team - Python/PyQt5</b> pour gérer facilement les règles de pare-feu :<br>"
            "- Ajout, modification, suppression et validation des données.<br>"
            "Simple, rapide et pédagogique, elle s’adresse aux administrateurs réseau,<br>"
            "aux étudiants et aux passionnés de cybersécurité.<br><br>"
            "<b>Version :</b> 1.0<br>"
            "<b>Développée par :</b> Walid BOUTICHE et Samir KERKOUR <br>"
        )
        msg = QMessageBox()
        msg.setWindowTitle("À propos")
        msg.setText(texte)
        msg.setIcon(QMessageBox.Information)
        msg.exec_()


