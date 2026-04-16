#!/usr/bin/env python3
"""
Script de test pour valider l'application Rennes Traffic
Vérifie que tous les composants fonctionnent correctement
"""

import sys
import os

def test_imports():
    """Test que tous les modules peuvent être importés"""
    print("🧪 Test 1: Vérification des imports...")
    try:
        from src.get_data import GetData
        from src.utils import create_figure, prediction_from_model
        from src.monitoring import monitor, AppMonitor
        from src.logging_config import get_logger, setup_logging
        print("   ✅ Tous les modules s'importent correctement")
        return True
    except Exception as e:
        print(f"   ❌ Erreur d'import: {e}")
        return False

def test_dependencies():
    """Test que toutes les dépendances sont installées"""
    print("\n🧪 Test 2: Vérification des dépendances...")
    dependencies = [
        'flask',
        'plotly',
        'numpy',
        'pandas',
        'requests',
        'tensorflow',
        'keras',
        'mlflow'
    ]
    
    all_ok = True
    for dep in dependencies:
        try:
            __import__(dep)
            print(f"   ✅ {dep}")
        except ImportError:
            print(f"   ❌ {dep} manquant")
            all_ok = False
    
    return all_ok

def test_model_file():
    """Test que le fichier modèle existe"""
    print("\n🧪 Test 3: Vérification du fichier modèle...")
    if os.path.exists('model.h5'):
        size = os.path.getsize('model.h5')
        print(f"   ✅ model.h5 trouvé ({size} bytes)")
        return True
    else:
        print("   ❌ model.h5 non trouvé")
        return False

def test_template():
    """Test que le template existe"""
    print("\n🧪 Test 4: Vérification du template HTML...")
    if os.path.exists('templates/index.html'):
        print("   ✅ templates/index.html trouvé")
        return True
    else:
        print("   ❌ templates/index.html non trouvé")
        return False

def test_logging_setup():
    """Test que le système de logging fonctionne"""
    print("\n🧪 Test 5: Vérification du système de logging...")
    try:
        from src.logging_config import setup_logging, get_logger
        logger = setup_logging()
        test_logger = get_logger('test')
        
        # Créer un répertoire logs si nécessaire
        if not os.path.exists('logs'):
            os.makedirs('logs')
        
        # Test d'écriture d'un log
        test_logger.error("Test d'écriture de log")
        print("   ✅ Système de logging opérationnel")
        return True
    except Exception as e:
        print(f"   ❌ Erreur logging: {e}")
        return False

def test_monitoring_setup():
    """Test que le système de monitoring fonctionne"""
    print("\n🧪 Test 6: Vérification du système de monitoring...")
    try:
        from src.monitoring import AppMonitor, setup_mlflow
        
        # Setup MLFlow
        exp_id = setup_mlflow()
        
        # Créer une instance de moniteur
        monitor = AppMonitor()
        
        print(f"   ✅ MLFlow configuré (experiment_id: {exp_id})")
        print("   ✅ AppMonitor initialisé")
        return True
    except Exception as e:
        print(f"   ❌ Erreur monitoring: {e}")
        return False

def test_syntax():
    """Test qu'il n'y a pas d'erreurs de syntaxe dans les fichiers Python"""
    print("\n🧪 Test 7: Vérification de la syntaxe Python...")
    files_to_check = [
        'app.py',
        'src/get_data.py',
        'src/utils.py',
        'src/monitoring.py',
        'src/logging_config.py'
    ]
    
    all_ok = True
    for file_path in files_to_check:
        try:
            with open(file_path, 'r') as f:
                compile(f.read(), file_path, 'exec')
            print(f"   ✅ {file_path}")
        except SyntaxError as e:
            print(f"   ❌ {file_path}: {e}")
            all_ok = False
    
    return all_ok

def main():
    """Fonction principale de test"""
    print("=" * 60)
    print("🚀 TESTS DE VALIDATION - APPLICATION RENNES TRAFFIC")
    print("=" * 60)
    
    results = {
        "Imports": test_imports(),
        "Dépendances": test_dependencies(),
        "Fichier modèle": test_model_file(),
        "Template HTML": test_template(),
        "Logging": test_logging_setup(),
        "Monitoring": test_monitoring_setup(),
        "Syntaxe Python": test_syntax()
    }
    
    print("\n" + "=" * 60)
    print("📊 RÉSULTATS DES TESTS")
    print("=" * 60)
    
    for test_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name:.<40} {status}")
    
    print("=" * 60)
    
    success_count = sum(results.values())
    total_count = len(results)
    
    print(f"\n🎯 Score: {success_count}/{total_count} tests réussis")
    
    if success_count == total_count:
        print("\n🎉 Tous les tests sont passés ! L'application est prête.")
        return 0
    else:
        print("\n⚠️  Certains tests ont échoué. Vérifiez les erreurs ci-dessus.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
