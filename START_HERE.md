# 🚀 Bienvenue dans FormPDF !

Application Flask complète pour transformer des PDF AcroForm en formulaires web.

## ✅ Projet 100% terminé !

Tous les objectifs ont été implémentés :
- ✅ Import et parsing de PDF AcroForm
- ✅ Édition intelligente des champs
- ✅ Formulaires web avec validation
- ✅ Génération de PDF remplis
- ✅ Export JSON/CSV
- ✅ Suggestions IA (optionnel)
- ✅ Tests unitaires complets
- ✅ Documentation exhaustive

## 📚 Par où commencer ?

### Option 1 : Démarrage ultra-rapide (5 min)

```bash
# 1. Environnement virtuel
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows

# 2. Installer dépendances
pip install -r requirements.txt

# 3. Configurer (créer fichier .env)
cat > .env << EOF
SECRET_KEY=$(python -c "import secrets; print(secrets.token_hex(32))")
ADMIN_USER=admin
ADMIN_PASS=admin123
FLASK_ENV=development
EOF

# 4. Générer PDF de démo
python generate_demo_pdf.py

# 5. Lancer !
python run.py
```

Puis ouvrir http://localhost:5000/admin (admin / admin123)

👉 **Suivre ensuite [QUICK_START.md](QUICK_START.md)**

### Option 2 : Installation détaillée

👉 **Lire [INSTALL.md](INSTALL.md)**

## 📖 Documentation disponible

| Fichier | Contenu | Temps de lecture |
|---------|---------|------------------|
| **[QUICK_START.md](QUICK_START.md)** | Démarrage rapide | 5 min |
| **[README.md](README.md)** | Documentation complète | 15 min |
| **[INSTALL.md](INSTALL.md)** | Guide d'installation + troubleshooting | 10 min |
| **[TEST_GUIDE.md](TEST_GUIDE.md)** | Guide de test complet | 15 min |
| **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** | Vue d'ensemble technique | 10 min |
| **[CONTRIBUTING.md](CONTRIBUTING.md)** | Pour contribuer au projet | 5 min |

## 🎯 Première utilisation recommandée

1. **Installer** (voir ci-dessus) - 5 min
2. **Tester avec le PDF de démo** - 10 min
   - `python generate_demo_pdf.py`
   - Suivre [TEST_GUIDE.md](TEST_GUIDE.md)
3. **Uploader votre propre PDF** - Variable
   - Doit avoir des champs AcroForm
4. **Explorer la documentation** - Au besoin

## 📁 Structure du projet

```
Abdelcoder/
├── 📱 app/                     # Application Flask
│   ├── admin/                  # Interface admin
│   ├── public/                 # Interface publique
│   ├── services/               # Logique métier
│   ├── templates/              # HTML
│   └── models.py               # Base de données
├── 🧪 tests/                   # Tests unitaires
├── 📚 Documentation/
│   ├── README.md               # Doc principale
│   ├── QUICK_START.md          # Démarrage rapide
│   ├── INSTALL.md              # Installation
│   ├── TEST_GUIDE.md           # Guide de test
│   ├── PROJECT_SUMMARY.md      # Résumé technique
│   └── CONTRIBUTING.md         # Contribution
├── 🔧 Configuration/
│   ├── config.py               # Config Flask
│   ├── requirements.txt        # Dépendances
│   └── .env (à créer)          # Variables d'environnement
└── 🚀 Scripts/
    ├── run.py                  # Lancement Python
    ├── run.sh                  # Lancement Linux/Mac
    ├── run.bat                 # Lancement Windows
    └── generate_demo_pdf.py    # Générateur PDF test
```

## 🛠️ Stack technique

- **Backend** : Flask 3.0 + SQLAlchemy
- **Base de données** : SQLite (dev) / PostgreSQL (prod)
- **PDF** : pypdf 3.17
- **Authentification** : Flask-Login
- **Validation** : WTForms
- **IA** : OpenAI (optionnel)
- **Frontend** : HTML5 + CSS3 + Vanilla JS
- **Tests** : pytest

## 🎨 Fonctionnalités principales

### Pour l'administrateur
- 📤 Upload de PDF AcroForm
- ✏️ Édition des champs (labels, types, validations)
- 🤖 Suggestions IA automatiques (optionnel)
- 🚀 Publication en un clic
- 📊 Consultation des soumissions
- 💾 Export JSON/CSV

### Pour l'utilisateur
- 📝 Formulaire web moderne et responsive
- ✅ Validation en temps réel
- 💾 Sauvegarde brouillon automatique
- 📄 Téléchargement du PDF rempli
- 🔄 Navigation multi-pages

## 🔒 Sécurité

- 🔐 Authentification admin
- 🔒 Hash PBKDF2 des mots de passe
- 🛡️ Protection CSRF
- 📏 Validation taille/type fichiers
- ⏱️ Rate limiting
- ✅ Validation serveur complète

## 🧪 Tests

```bash
# Lancer tous les tests
pytest

# Avec détails
pytest -v

# Avec couverture
pytest --cov=app --cov-report=html
```

15+ tests couvrant :
- Modèles de données
- Services PDF
- Validation
- Routes admin/public

## ⚡ Commandes rapides

```bash
# Lancer l'application
python run.py

# Générer PDF de démo
python generate_demo_pdf.py

# Lancer tests
pytest

# Nettoyer base de données
rm instance/app.db
rm -rf uploads/* outputs/*
```

## 🌐 URLs importantes

- **Admin** : http://localhost:5000/admin
- **Formulaire public** : http://localhost:5000/f/`<id>`
- **Accueil** : http://localhost:5000

## 🔑 Configuration minimale (.env)

```env
SECRET_KEY=changez-moi-par-une-vraie-cle-secrete
ADMIN_USER=admin
ADMIN_PASS=VotreMotDePasseSecurise
FLASK_ENV=development
```

Pour générer une SECRET_KEY sécurisée :
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

## 🐛 Problèmes fréquents

### "ModuleNotFoundError"
→ `pip install -r requirements.txt`

### "Permission denied" (Linux/Mac)
→ `chmod +x run.sh`

### PDF rempli vide
→ Ouvrir avec Adobe Reader ou Chrome

### Base de données verrouillée
→ `rm instance/app.db` puis relancer

**Plus de détails** : [INSTALL.md](INSTALL.md) section Dépannage

## 📞 Support

1. ✅ Consulter la documentation appropriée ci-dessus
2. 🐛 Ouvrir une issue sur GitHub
3. 💬 Contacter les mainteneurs

## 🎯 Prochaines étapes suggérées

1. ✅ Installer et tester avec le PDF de démo
2. 📝 Uploader vos propres PDFs AcroForm
3. 🎨 Personnaliser les templates si besoin
4. 🚀 Déployer en production (voir README.md)
5. 🤝 Contribuer au projet (voir CONTRIBUTING.md)

## ❓ FAQ

**Q: Quel type de PDF est supporté ?**
A: PDF avec champs AcroForm (formulaires interactifs). Pas de PDF scannés/OCR en v1.

**Q: Comment créer un PDF AcroForm ?**
A: Avec Adobe Acrobat Pro, LibreOffice Writer, ou PDFtk.

**Q: L'IA est-elle obligatoire ?**
A: Non, c'est totalement optionnel. L'app fonctionne sans clé OpenAI.

**Q: Combien de formulaires puis-je créer ?**
A: Illimité en développement. En production, dépend de votre serveur.

**Q: Est-ce sécurisé pour la production ?**
A: La base est sécurisée, mais il faut configurer HTTPS, PostgreSQL, et plus (voir README).

## 📄 Licence

MIT License - Voir [LICENSE](LICENSE)

---

## 🚀 Commencer maintenant !

**Le plus simple** : Suivre [QUICK_START.md](QUICK_START.md)

**Si problème** : Consulter [INSTALL.md](INSTALL.md)

**Pour tout comprendre** : Lire [README.md](README.md)

**Bon formulaire ! 📋**

