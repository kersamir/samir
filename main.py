import sys
import os

# Ajout du dossier courant au sys.path pour que Python trouve le dossier modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import ipaddress
import json
import re
from PyQt5 import QtWidgets, QtCore
from PyQt5.QtCore import QTranslator, QLocale, QLibraryInfo
from PyQt5.QtWidgets import QMessageBox

from Modules.chiffrement import MonApp1
from Modules.hashage import MonApp
from Modules.mot_de_passe_window import MotDePasseWindow
from Modules.main_app import MainApp

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)

    translator = QTranslator()
    locale = QLocale.system().name()
    path = QLibraryInfo.location(QLibraryInfo.TranslationsPath)
    if translator.load("qtbase_" + locale, path):
        app.installTranslator(translator)

    window = MainApp()
    window.show()
    sys.exit(app.exec())