class TestMotDePasse:
    def __init__(self, app_ui):

        self.ui = app_ui

    def executer(self): # Exécute les tests unitaires pour vérifier la force du mot de passe
        # Test de force du mot de passe
        mots_de_passe = ["abc", "Abcd1234", "Abcd1234!"]
        resultats_attendus = ["faible", "moyen", "fort"]

        for mdp, attendu in zip(mots_de_passe, resultats_attendus):
            self.ui.lineEdit.setText(mdp)
            self.ui.pushButton.clicked.emit()  # Simule le clic sur le bouton "verifier_mdp"
            texte = self.ui.label_3.text().lower()
            if attendu not in texte:
                return False, f"Échec : '{mdp}' attendu '{attendu}', obtenu '{texte}'"

        #  Nettoyage des champs de l'interface
        self.ui.lineEdit.clear()
        self.ui.label_3.setText("")
        return True, "✅ Tous les tests unitaires ont réussi !"
