class TestChiffrement:
    def __init__(self, app_ui):

        self.ui = app_ui

    def executer(self): # Exécute les tests unitaires pour vérifier le bon fonctionnement du chiffrement et déchiffrement
        # Test de chiffrement et déchiffrement de César
        texte_original = "abc"
        decalage = 1
        texte_chiffre = self._chiffrer_cesar(texte_original, decalage)
        texte_dechiffre = self._dechiffrer_cesar(texte_chiffre, decalage)

        # Nettoyage des champs de l'interface
        self.ui.lineEdit.clear()
        self.ui.lineEdit_2.clear()
        self.ui.lineEdit_3.clear()

        # Vérification des résultats
        return texte_chiffre == "bcd" and texte_dechiffre == texte_original

    def _chiffrer_cesar(self, text, decalage): # Chiffrement de César
        resultat = ""
        for c in text:
            if c.isalpha():
                base = ord('A') if c.isupper() else ord('a') # Détermine la base selon la casse
                # Applique le décalage
                resultat += chr((ord(c) - base + decalage) % 26 + base) 
            else:
                resultat += c
        return resultat

    def _dechiffrer_cesar(self, text, decalage): # Déchiffrement de César
        return self._chiffrer_cesar(text, -decalage)
