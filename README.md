# IDS Log Analyzer – Simulateur IDS avec GUI temps réel

## 1. Présentation

Le projet **IDS Log Analyzer** est un simulateur de détection d’intrusions basé sur l’analyse de logs.  
- Objectif : détecter des comportements suspects (Bruteforce, Scan, DDoS) dans des logs réseau ou système.  
- Interface : **GUI avec Tkinter** pour visualiser les alertes en **temps réel**.  
- Approche : **règles simples et modulaires**, sans Machine Learning.

---

## 2. Structure du projet
ids_log_analyzer/
│
├── main.py      # Point d'entrée CLI + GUI
├── parser.py     # Lecture et parsing des logs
├── features.py # Extraction des features simples
├── detector.py # Détection des anomalies selon règles
├── utils.py # Fonctions utilitaires (sauvegarde alertes)
├── generate_logs.py # Génération de logs de test
├── rules.json # Seuils configurables pour chaque type d'attaque
└── sample_logs/ # Logs synthétiques pour tests
└── access.log


---

## 3. Fonctionnalités principales

- Lecture et parsing des logs : timestamp, IP, endpoint, status code  
- Extraction des features par IP :  
  - Total requests  
  - Tentatives de login échouées  
  - Endpoints uniques visités  
  - Horaires des requêtes  
- Détection des anomalies :  
  - **Bruteforce** (trop de logins échoués)  
  - **Scan** (accès à trop d’URLs uniques)  
  - **DDoS** (nombre de requêtes en très peu de temps)  
- **Alertes GUI en temps réel** : affichage dynamique dans la fenêtre Tkinter  
- Sauvegarde des alertes : `data/alerts.log`  

---

## 4. Installation

### Packages requis

Installe ces packages via PyCharm ou le terminal :

```bash
pip install colorama
pip install pandas
pip install pyotp
pip install cryptography
