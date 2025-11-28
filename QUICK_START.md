# Quick Start - FormPDF

Démarrage rapide pour tester l'application en 5 minutes.

## Installation express

```bash
# 1. Cloner et entrer dans le projet
git clone <votre-repo>
cd Abdelcoder

# 2. Créer environnement virtuel
python -m venv venv

# Linux/Mac
source venv/bin/activate

# Windows
venv\Scripts\activate

# 3. Installer dépendances
pip install -r requirements.txt

# 4. Créer fichier .env
cat > .env << EOF
SECRET_KEY=$(python -c "import secrets; print(secrets.token_hex(32))")
ADMIN_USER=admin
ADMIN_PASS=admin123
FLASK_ENV=development
EOF

# 5. Générer un PDF de démo
python generate_demo_pdf.py

# 6. Lancer l'app
python run.py
```

## Premier test

1. **Ouvrir** http://localhost:5000/admin
2. **Se connecter** avec `admin` / `admin123`
3. **Cliquer** sur "Nouveau formulaire"
4. **Nommer** le formulaire (ex: "Test")
5. **Uploader** le fichier `demo_form.pdf` généré
6. **Éditer** les champs si souhaité
7. **Publier** le formulaire
8. **Copier** l'URL du formulaire (ex: http://localhost:5000/f/1)
9. **Ouvrir** l'URL dans un nouvel onglet
10. **Remplir** et soumettre
11. **Télécharger** le PDF rempli

## Architecture en bref

```
┌─────────────────────────────────────────────┐
│           FLASK APPLICATION                 │
├─────────────────────────────────────────────┤
│                                             │
│  ┌──────────────┐      ┌─────────────────┐ │
│  │   ADMIN      │      │     PUBLIC      │ │
│  │   /admin     │      │      /f/<id>    │ │
│  │              │      │                 │ │
│  │ • Login      │      │ • Form display  │ │
│  │ • Upload PDF │      │ • Submission    │ │
│  │ • Edit fields│      │ • Download PDF  │ │
│  │ • Publish    │      │                 │ │
│  │ • View stats │      │                 │ │
│  └──────┬───────┘      └────────┬────────┘ │
│         │                       │          │
│         └───────────┬───────────┘          │
│                     │                      │
│              ┌──────▼──────┐               │
│              │  SERVICES   │               │
│              │             │               │
│              │ • PDF parse │               │
│              │ • PDF fill  │               │
│              │ • Validator │               │
│              │ • Export    │               │
│              │ • AI (opt)  │               │
│              └──────┬──────┘               │
│                     │                      │
│              ┌──────▼──────┐               │
│              │  DATABASE   │               │
│              │  (SQLite)   │               │
│              │             │               │
│              │ • Templates │               │
│              │ • Fields    │               │
│              │ • Submissions│              │
│              └─────────────┘               │
└─────────────────────────────────────────────┘
```

## Flux de travail

### 1. Créateur (Admin)

```
Upload PDF → Parse fields → Edit labels/types → Publish → Share URL
```

### 2. Utilisateur (Public)

```
Open URL → Fill form → Submit → Download filled PDF
```

## Commandes utiles

```bash
# Lancer l'app
python run.py

# Lancer les tests
pytest

# Générer PDF de démo
python generate_demo_pdf.py

# Nettoyer la base de données
rm instance/app.db
rm -rf uploads/* outputs/*

# Activer/désactiver le mode debug
# Dans .env
FLASK_ENV=development  # Debug ON
FLASK_ENV=production   # Debug OFF
```

## FAQ Express

**Q: Le PDF rempli est vide ?**
A: Certains lecteurs PDF ne montrent pas les valeurs. Essayez Adobe Reader ou Chrome.

**Q: "Aucun champ détecté" ?**
A: Votre PDF n'a pas de champs AcroForm. Utilisez Adobe Acrobat pour en ajouter.

**Q: L'IA ne fonctionne pas ?**
A: Ajoutez votre clé OpenAI dans `.env` : `OPENAI_API_KEY=sk-...`

**Q: Port 5000 déjà utilisé ?**
A: Changez le port : `export FLASK_PORT=8000` puis relancez.

**Q: Comment réinitialiser le mot de passe admin ?**
A: Changez `ADMIN_PASS` dans `.env` et supprimez `instance/app.db`.

## Prochaines étapes

- Lire le [README.md](README.md) complet
- Consulter [INSTALL.md](INSTALL.md) pour troubleshooting
- Voir [CONTRIBUTING.md](CONTRIBUTING.md) pour contribuer

## Support

- Documentation : README.md
- Issues : GitHub Issues
- Tests : `pytest tests/`

Bon formulaire ! 📋

