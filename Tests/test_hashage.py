import hashlib

class TestHashage:
    def __init__(self, app_ui):
        """
        app_ui : instance de ton interface (self.ui) pour interagir avec les champs.
        """
        self.ui = app_ui

    def executer(self): # Exécute les tests unitaires pour vérifier le bon fonctionnement des algorithmes de hashage
        # Test de génération de hash pour SHA256 et MD5
        # Test SHA256
        self.ui.lineEdit.setText("Bonjour")
        self.ui.radioButton.setChecked(True)
        sha256_attendu = hashlib.sha256("Bonjour".encode('utf-8')).hexdigest() # Utilisation de SHA256
        sha256_obtenu = self._generer_hash()
        
        # Test MD5
        self.ui.radioButton.setChecked(False)
        self.ui.radioButton_2.setChecked(True)
        md5_attendu = hashlib.md5("Bonjour".encode('utf-8')).hexdigest() # Utilisation de MD5
        md5_obtenu = self._generer_hash()
        
        # Nettoyage
        self.ui.lineEdit.clear()
        self.ui.lineEdit_3.clear()
        self.ui.radioButton.setAutoExclusive(False)
        self.ui.radioButton.setChecked(False)
        self.ui.radioButton_2.setChecked(False)
        self.ui.radioButton.setAutoExclusive(True)

        # Vérification des résultats
        return sha256_obtenu == sha256_attendu and md5_obtenu == md5_attendu

    def _generer_hash(self): # Génère le hash en fonction de l'algorithme sélectionné
        texte = self.ui.lineEdit.text()
        if self.ui.radioButton.isChecked():
            return hashlib.sha256(texte.encode('utf-8')).hexdigest()
        elif self.ui.radioButton_2.isChecked():
            return hashlib.md5(texte.encode('utf-8')).hexdigest()
        return None
