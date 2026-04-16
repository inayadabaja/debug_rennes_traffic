"""
Configuration du système de journalisation (logging)
Application de surveillance du trafic de Rennes Métropole
"""

import logging
from logging.handlers import RotatingFileHandler
import os
from datetime import datetime

# Créer le répertoire pour les logs s'il n'existe pas
LOG_DIR = "logs"
if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)

# Nom du fichier de log avec horodatage
LOG_FILE = os.path.join(LOG_DIR, f"rennes_traffic_{datetime.now().strftime('%Y%m%d')}.log")

def setup_logging():
    """
    Configure le système de logging pour l'application.
    
    Caractéristiques:
    - Niveau: ERROR uniquement (ne log que les erreurs)
    - Format: [TIMESTAMP] [NIVEAU] [MODULE] - MESSAGE
    - Sortie: Fichier avec rotation (10 MB max, 5 fichiers de backup)
    - Horodatage: Format ISO 8601
    """
    
    # Configuration du logger principal
    logger = logging.getLogger('rennes_traffic')
    logger.setLevel(logging.ERROR)  # Uniquement les erreurs
    
    # Éviter la duplication des handlers
    if logger.handlers:
        logger.handlers.clear()
    
    # Format avec horodatage ISO 8601
    formatter = logging.Formatter(
        fmt='[%(asctime)s] [%(levelname)s] [%(name)s.%(funcName)s] - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Handler pour fichier avec rotation
    file_handler = RotatingFileHandler(
        LOG_FILE,
        maxBytes=10*1024*1024,  # 10 MB
        backupCount=5,           # Garde 5 fichiers de backup
        encoding='utf-8'
    )
    file_handler.setLevel(logging.ERROR)
    file_handler.setFormatter(formatter)
    
    # Handler pour la console (optionnel, pour debug)
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.ERROR)
    console_handler.setFormatter(formatter)
    
    # Ajouter les handlers au logger
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger

def get_logger(name=None):
    """
    Récupère une instance du logger configuré.
    
    Args:
        name (str, optional): Nom du sous-module. Si None, utilise le logger principal.
    
    Returns:
        logging.Logger: Instance du logger
    """
    if name:
        return logging.getLogger(f'rennes_traffic.{name}')
    return logging.getLogger('rennes_traffic')

# Initialisation automatique
logger = setup_logging()
