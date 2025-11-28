# Guide d'installation détaillé - FormPDF

## Installation rapide (résumé)

```bash
# 1. Cloner le projet
git clone <votre-repo>
cd Abdelcoder

# 2. Créer environnement virtuel
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows

# 3. Installer dépendances
pip install -r requirements.txt

# 4. Créer fichier .env (voir exemple ci-dessous)

# 5. Lancer
python run.py
```

## Installation pas à pas

### 1. Prérequis

- **Python 3.8 ou supérieur**
  - Vérifier : `python --version` ou `python3 --version`
  - [Télécharger Python](https://www.python.org/downloads/)

- **pip** (normalement inclus avec Python)
  - Vérifier : `pip --version`

- **Git** (optionnel, pour cloner le projet)
  - [Télécharger Git](https://git-scm.com/downloads)

### 2. Récupérer le code

**Option A : Avec Git**
```bash
git clone https://github.com/votre-compte/FormPDF.git
cd FormPDF
```

**Option B : Sans Git**
- Télécharger le ZIP depuis GitHub
- Extraire l'archive
- Ouvrir un terminal dans le dossier extrait

### 3. Créer un environnement virtuel

**Linux / macOS :**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows (PowerShell) :**
```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

**Windows (CMD) :**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

Vous devriez voir `(venv)` apparaître au début de votre ligne de commande.

### 4. Installer les dépendances

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Note :** Sur certains systèmes, vous devrez peut-être installer `python3-dev` :
```bash
# Ubuntu/Debian
sudo apt-get install python3-dev

# Fedora
sudo dnf install python3-devel

# macOS (avec Homebrew)
brew install python
```

### 5. Configuration

Créer un fichier `.env` à la racine du projet :

```bash
# Linux/Mac
cp .env.example .env
nano .env

# Windows
copy .env.example .env
notepad .env
```

**Contenu minimal du fichier `.env` :**

```env
# IMPORTANT : Changez ces valeurs !
SECRET_KEY=votre-cle-secrete-aleatoire-minimum-32-caracteres
ADMIN_USER=admin
ADMIN_PASS=MotDePasseSecurise123!

# Flask
FLASK_ENV=development

# OpenAI (optionnel)
OPENAI_API_KEY=

# Limites
MAX_CONTENT_LENGTH=20971520
MAX_FIELDS=150
RATELIMIT_ENABLED=true
```

**Générer une SECRET_KEY sécurisée :**

```python
# Dans un terminal Python
python -c "import secrets; print(secrets.token_hex(32))"
```

### 6. Créer les dossiers nécessaires

Les dossiers seront créés automatiquement au lancement, mais vous pouvez les créer manuellement :

```bash
# Linux/Mac
mkdir -p instance uploads outputs

# Windows
mkdir instance
mkdir uploads
mkdir outputs
```

### 7. Lancer l'application

**Linux / macOS :**
```bash
chmod +x run.sh
./run.sh
```

**Windows :**
```cmd
python run.py
```
ou
```cmd
run.bat
```

**Avec Flask directement :**
```bash
flask run
```

L'application sera accessible sur : **http://localhost:5000**

### 8. Accès admin

1. Ouvrir **http://localhost:5000/admin**
2. Se connecter avec les identifiants du fichier `.env`
   - Username : `admin` (ou celui que vous avez défini)
   - Password : celui que vous avez défini dans `ADMIN_PASS`

## Tests

### Installation des dépendances de test

```bash
pip install pytest pytest-cov
```

### Lancer les tests

```bash
# Tous les tests
pytest

# Avec détails
pytest -v

# Avec couverture
pytest --cov=app --cov-report=html

# Tests spécifiques
pytest tests/test_pdf_service.py
```

### Voir le rapport de couverture

```bash
# Générer le rapport HTML
pytest --cov=app --cov-report=html

# Ouvrir le rapport
# Linux
xdg-open htmlcov/index.html

# macOS
open htmlcov/index.html

# Windows
start htmlcov/index.html
```

## Génération d'un PDF de démo

Pour tester rapidement l'application :

```bash
python generate_demo_pdf.py
```

Cela créera `demo_form.pdf` avec 5 champs de test.

Ensuite :
1. Connectez-vous à l'admin
2. Importez `demo_form.pdf`
3. Éditez les champs si besoin
4. Publiez le formulaire
5. Testez-le

## Dépannage

### `ModuleNotFoundError: No module named 'flask'`

→ Vous n'avez pas activé l'environnement virtuel ou n'avez pas installé les dépendances.

```bash
source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
```

### `Permission denied` (Linux/Mac)

→ Rendez le script exécutable :

```bash
chmod +x run.sh
```

### `python: command not found`

→ Essayez `python3` à la place de `python`

### L'application ne démarre pas

1. Vérifiez que le port 5000 est libre :
   ```bash
   # Linux/Mac
   lsof -i :5000
   
   # Windows
   netstat -ano | findstr :5000
   ```

2. Changez le port dans `.env` :
   ```env
   FLASK_PORT=8000
   ```

### Base de données verrouillée (SQLite)

→ Supprimez le fichier de base de données et redémarrez :

```bash
rm instance/app.db
python run.py
```

### Erreur d'import de PDF

→ Vérifiez que votre PDF contient bien des champs AcroForm :
- Ouvrir le PDF dans Adobe Acrobat
- Outils → Préparer le formulaire
- Vous devriez voir des champs surlignés

## Production

Pour déployer en production, voir la documentation séparée `DEPLOYMENT.md` (à créer).

Points importants :
- Utiliser PostgreSQL au lieu de SQLite
- Configurer Gunicorn + Nginx
- Activer HTTPS
- Utiliser des variables d'environnement sécurisées
- Implémenter rate limiting avec Redis
- Configurer les logs
- Backups réguliers de la base de données

## Support

Pour tout problème :
1. Vérifiez cette documentation
2. Consultez les logs dans le terminal
3. Ouvrez une issue sur GitHub avec :
   - Version de Python
   - Système d'exploitation
   - Message d'erreur complet
   - Étapes pour reproduire

