# BFD API

API REST simple avec Express, MySQL et Swagger.

## Prérequis

- Node.js
- Python 3
- MySQL

## Installation

### Application

```bash
npm install
```

### Base de données

Exécuter le script SQL pour créer la base et la table :

```bash
# Linux / macOS
mysql -u root -p < database.sql

# Windows PowerShell
Get-Content database.sql | mysql -u root -p
```

### Configuration

Modifier le fichier `.env` avec vos identifiants MySQL :

```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=votre_mot_de_passe
DB_NAME=bfd_db
PORT=3000
```

### Lancement du serveur

```bash
npm start
```

La documentation Swagger est accessible sur : [http://localhost:3000/api-docs](http://localhost:3000/api-docs)

## Endpoints

| Méthode | URL              | Description                     |
| ------- | ---------------- | ------------------------------- |
| GET     | /                | Page d'accueil                  |
| GET     | /api-docs        | Documentation Swagger           |
| GET     | /api/users       | Récupérer tous les utilisateurs |
| GET     | /api/users/:id   | Récupérer un utilisateur        |
| POST    | /api/users       | Créer un utilisateur            |
| PUT     | /api/users/:id   | Mettre à jour un utilisateur    |
| DELETE  | /api/users/:id   | Supprimer un utilisateur        |

## Tests de charge

### Installation

Créer le répertoire `test/load/` s'il n'existe pas, puis y créer un environnement virtuel Python et installer Locust :

```bash
mkdir -p test/load
cd test/load
python -m venv venv
```

Activer l'environnement virtuel :

```bash
# Windows PowerShell
.\venv\Scripts\activate

# Linux / macOS
source venv/bin/activate
```

Installer les dépendances :

```bash
pip install -r requirements.txt
```

### Lancer les tests de charge

1. S'assurer que le serveur Express tourne (`npm start` dans un autre terminal).

2. Activer l'environnement virtuel et lancer Locust :

```bash
cd test/load
.\venv\Scripts\activate      # Windows
source venv/bin/activate      # Linux / macOS
locust
```

3. Ouvrir [http://localhost:8089](http://localhost:8089) dans le navigateur.

4. Configurer le nombre d'utilisateurs et le spawn rate, puis lancer le test.

### Couverture des tests

Le fichier `test/load/locustfile.py` couvre les scénarios suivants :

| Test                          | Méthode | Endpoint           | Poids |
| ----------------------------- | ------- | ------------------ | ----- |
| Page d'accueil                | GET     | /                  | 3     |
| Documentation Swagger         | GET     | /api-docs          | 1     |
| Liste des utilisateurs        | GET     | /api/users         | 5     |
| Détail d'un utilisateur       | GET     | /api/users/:id     | 3     |
| Utilisateur inexistant (404)  | GET     | /api/users/999999  | 1     |
| Création d'un utilisateur     | POST    | /api/users         | 2     |
| Création invalide (400)       | POST    | /api/users         | 1     |
| Mise à jour d'un utilisateur  | PUT     | /api/users/:id     | 1     |
| Suppression d'un utilisateur  | DELETE  | /api/users/:id     | 1     |

L'envoi de formulaires est testé via `self.client.post('/api/users', json={'first_name': '...', 'last_name': '...', 'email': '...'})`.

## Known issues

- **POST /api/users** : sous forte charge (>100 utilisateurs simultanés), le temps de réponse augmente significativement à cause des insertions séquentielles en base. Un pool de connexions plus large ou un système de batch insert améliorerait les performances.
- **GET /api/users** : sans pagination, cette route retourne l'intégralité de la table. Plus la base grossit (notamment à cause des créations du test de charge), plus la réponse est lente. L'ajout d'une pagination (`?page=1&limit=20`) est recommandé.
- **PUT /api/users/:id** : effectue deux requêtes SQL (UPDATE puis SELECT) pour renvoyer l'objet mis à jour. Un `RETURNING` ou un cache réduirait la latence.
- **GET /api-docs** : le chargement initial de Swagger UI est plus lent que les endpoints API car il sert des assets statiques (HTML, CSS, JS). Ce n'est pas critique car cette page n'est pas destinée à être appelée en production sous charge.
