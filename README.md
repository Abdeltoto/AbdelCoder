<div align="center">

```
███████╗ ██████╗ ██████╗ ███╗   ███╗██████╗ ██████╗ ███████╗
██╔════╝██╔═══██╗██╔══██╗████╗ ████║██╔══██╗██╔══██╗██╔════╝
█████╗  ██║   ██║██████╔╝██╔████╔██║██████╔╝██║  ██║█████╗  
██╔══╝  ██║   ██║██╔══██╗██║╚██╔╝██║██╔═══╝ ██║  ██║██╔══╝  
██║     ╚██████╔╝██║  ██║██║ ╚═╝ ██║██║     ██████╔╝██║     
╚═╝      ╚═════╝ ╚═╝  ╚═╝╚═╝     ╚═╝╚═╝     ╚═════╝ ╚═╝     
```

### 🪄 Transformez vos PDF ennuyeux en formulaires web magiques ✨

<br>

[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.0-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen?style=for-the-badge)](CONTRIBUTING.md)

<br>

[🚀 Démarrage rapide](#-démarrage-express) • 
[✨ Fonctionnalités](#-fonctionnalités-qui-déchirent) • 
[📖 Documentation](#-documentation) • 
[🧪 Tests](#-tests)

<br>

<img src="https://user-images.githubusercontent.com/placeholder/demo.gif" alt="Demo" width="600">

*☝️ En 3 clics, votre PDF devient un formulaire web sexy*

</div>

---

## 🤔 C'est quoi FormPDF ?

> **TL;DR** : Vous avez un PDF avec des champs à remplir ? FormPDF le transforme en formulaire web moderne, récupère les réponses, et génère un PDF rempli. Boom. 💥

<table>
<tr>
<td width="50%">

### 😤 Avant (la galère)

- PDF moche à ouvrir dans Adobe
- Envoi par email 📧 
- Re-saisie manuelle des données
- Fichiers perdus partout
- Zéro validation
- *"C'est quoi ce champ?"*

</td>
<td width="50%">

### 😎 Après (le bonheur)

- Formulaire web stylé ✨
- Lien à partager 🔗
- Données en base + export CSV/JSON
- PDF rempli auto-généré
- Validation en temps réel
- Labels clairs (suggérés par l'IA!)

</td>
</tr>
</table>

---

## ✨ Fonctionnalités qui déchirent

<table>
<tr>
<td align="center" width="33%">
<h3>📤 Import magique</h3>
<p>Glissez votre PDF, on détecte les champs automatiquement. <br><b>Fini le copier-coller !</b></p>
</td>
<td align="center" width="33%">
<h3>🤖 IA intégrée</h3>
<p>GPT suggère des labels intelligents. <br><b>"field_23" → "Numéro de téléphone"</b></p>
</td>
<td align="center" width="33%">
<h3>📱 100% responsive</h3>
<p>Fonctionne sur mobile, tablette, desktop. <br><b>Vos users vous remercieront.</b></p>
</td>
</tr>
<tr>
<td align="center">
<h3>✅ Validation smart</h3>
<p>Email, téléphone, dates... <br><b>Zéro données pourries.</b></p>
</td>
<td align="center">
<h3>💾 Brouillon auto</h3>
<p>L'utilisateur ferme par erreur ? <br><b>Ses données sont sauvées.</b></p>
</td>
<td align="center">
<h3>📊 Export facile</h3>
<p>JSON, CSV en 1 clic. <br><b>Hello Excel, hello intégrations !</b></p>
</td>
</tr>
</table>

---

## 🚀 Démarrage express

### ⚡ En 60 secondes chrono

```bash
# Clone le repo
git clone https://github.com/votre-repo/FormPDF.git && cd FormPDF

# Setup magique (créé l'env virtuel + installe tout)
python -m venv venv && source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Config express
python setup.py  # 🪄 Répond aux questions et c'est parti !

# 🚀 Launch !
python run.py
```

<div align="center">

**Ouvre [localhost:5000/admin](http://localhost:5000/admin)** 🎉

</div>

### 🔐 Première connexion

| Champ | Valeur |
|-------|--------|
| 👤 Username | `admin` |
| 🔑 Password | `admin123` |

> ⚠️ **Change ça en prod !** Modifie le fichier `.env`

---

## 🎮 Comment ça marche ?

```
┌──────────────────────────────────────────────────────────────────┐
│                                                                  │
│   📤 UPLOAD          ✏️ EDIT           🚀 PUBLISH                │
│                                                                  │
│   ┌─────────┐       ┌─────────┐       ┌─────────┐               │
│   │   PDF   │  ───► │ Config  │  ───► │  Link   │               │
│   │ AcroForm│       │ champs  │       │ public  │               │
│   └─────────┘       └─────────┘       └─────────┘               │
│                                             │                    │
│                                             ▼                    │
│   ┌─────────┐       ┌─────────┐       ┌─────────┐               │
│   │   📊    │  ◄─── │  PDF    │  ◄─── │  Form   │               │
│   │ Export  │       │ rempli  │       │  Web    │               │
│   └─────────┘       └─────────┘       └─────────┘               │
│                                                                  │
│                     🎯 PROFIT !                                  │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

### Les 4 étapes du bonheur

| Étape | Action | Temps |
|:-----:|--------|:-----:|
| 1️⃣ | **Upload** ton PDF AcroForm | 10 sec |
| 2️⃣ | **Édite** les labels (ou laisse l'IA faire 🤖) | 2 min |
| 3️⃣ | **Publie** et partage le lien | 5 sec |
| 4️⃣ | **Récolte** les réponses + PDFs remplis | ∞ |

---

## 📖 Documentation

<div align="center">

| 📚 Guide | ⏱️ Temps | 🎯 Pour qui ? |
|----------|----------|---------------|
| [**QUICK_START.md**](QUICK_START.md) | 5 min | Pressé ? Commence ici ! |
| [**INSTALL.md**](INSTALL.md) | 10 min | Problèmes d'install ? |
| [**TEST_GUIDE.md**](TEST_GUIDE.md) | 15 min | Tester toutes les features |
| [**PROJECT_SUMMARY.md**](PROJECT_SUMMARY.md) | 10 min | Devs curieux |
| [**CONTRIBUTING.md**](CONTRIBUTING.md) | 5 min | Envie de contribuer ? |

</div>

---

## 🎨 Types de champs supportés

<div align="center">

| Type | Icône | Validation | Exemple |
|------|:-----:|------------|---------|
| Texte | 📝 | Longueur | Nom, Prénom |
| Email | 📧 | Format email | contact@exemple.fr |
| Nombre | 🔢 | Numérique | Âge, Quantité |
| Date | 📅 | YYYY-MM-DD | Date de naissance |
| Checkbox | ☑️ | Boolean | J'accepte les CGU |
| Radio | 🔘 | Options | Sexe: H/F/Autre |
| Select | 📋 | Options | Pays, Catégorie |

</div>

---

## 🛠️ Stack technique

<div align="center">

```
    ╔═══════════════════════════════════════╗
    ║             🎨 FRONTEND               ║
    ║  HTML5 • CSS3 • Vanilla JS • Jinja2   ║
    ╠═══════════════════════════════════════╣
    ║             🔧 BACKEND                ║
    ║     Flask 3.0 • SQLAlchemy • pypdf    ║
    ╠═══════════════════════════════════════╣
    ║             💾 DATA                   ║
    ║     SQLite (dev) • PostgreSQL (prod)  ║
    ╠═══════════════════════════════════════╣
    ║             🤖 IA (optionnel)         ║
    ║           OpenAI GPT-3.5              ║
    ╚═══════════════════════════════════════╝
```

</div>

### Pourquoi ces choix ?

- **Flask** → Léger, flexible, parfait pour une app comme celle-ci
- **pypdf** → Parsing PDF natif Python, pas de dépendance externe
- **SQLite** → Zero config, parfait pour dev & petits déploiements
- **Vanilla JS** → Pas de bundle, pas de build, ça juste marche™

---

## 🔒 Sécurité

<table>
<tr>
<td>

### ✅ Implémenté

- 🔐 Auth admin (PBKDF2 hash)
- 🛡️ CSRF protection
- 📏 Limite taille fichiers (20 Mo)
- ⏱️ Rate limiting
- ✔️ Validation serveur

</td>
<td>

### ⚠️ Pour la prod, ajoute

- 🔒 HTTPS (obligatoire !)
- 🐘 PostgreSQL
- 🔴 Redis pour rate limit
- 📊 Monitoring
- 💾 Backups auto

</td>
</tr>
</table>

---

## 🧪 Tests

```bash
# Tous les tests
pytest

# Avec le style 😎
pytest -v --tb=short

# Avec couverture
pytest --cov=app --cov-report=html
# → Ouvre htmlcov/index.html
```

<details>
<summary>📊 Couverture actuelle</summary>

| Module | Couverture |
|--------|:----------:|
| models.py | 95% |
| services/pdf_service.py | 90% |
| services/validator.py | 100% |
| admin/routes.py | 85% |
| public/routes.py | 80% |
| **Total** | **~90%** |

</details>

---

## 🗂️ Structure du projet

```
FormPDF/
├── 📱 app/                    # L'app Flask
│   ├── admin/                 # 👑 Interface admin
│   ├── public/                # 🌍 Formulaires publics
│   ├── services/              # 🔧 Logique métier
│   │   ├── pdf_service.py     # 📄 Parse & fill PDF
│   │   ├── ai_service.py      # 🤖 Suggestions IA
│   │   ├── validator.py       # ✅ Validation
│   │   └── export_service.py  # 📊 Export JSON/CSV
│   ├── templates/             # 🎨 HTML Jinja2
│   └── models.py              # 💾 Modèles DB
├── 🧪 tests/                  # Tests pytest
├── 📁 uploads/                # PDFs uploadés
├── 📁 outputs/                # PDFs générés
├── 📁 instance/               # Base SQLite
└── 📚 docs (*.md)             # Documentation
```

---

## 🤝 Contribuer

Les contributions sont les bienvenues ! 🎉

```bash
# 1. Fork le repo

# 2. Crée ta branche
git checkout -b feature/truc-genial

# 3. Code ton truc génial
# ...

# 4. Tests !
pytest

# 5. Commit & Push
git commit -m "Add: Truc génial"
git push origin feature/truc-genial

# 6. Ouvre une PR 🚀
```

Voir [CONTRIBUTING.md](CONTRIBUTING.md) pour les détails.

---

## 📋 Roadmap

<details>
<summary>🔮 Futures fonctionnalités possibles</summary>

- [ ] 👥 Multi-admin avec rôles
- [ ] 🎨 Éditeur drag & drop
- [ ] 🔍 OCR pour PDF scannés
- [ ] 📧 Notifications email
- [ ] 🔗 Webhooks
- [ ] 📱 App mobile
- [ ] 🌍 Multi-langue (i18n)
- [ ] ✍️ Signatures électroniques
- [ ] 📈 Dashboard analytics
- [ ] 💳 Intégration paiement

</details>

---

## ❓ FAQ

<details>
<summary><b>🤔 Quel type de PDF est supporté ?</b></summary>

PDF avec champs **AcroForm** (formulaires interactifs). Pas les PDF scannés (pour l'instant!).

Pour créer un PDF AcroForm : Adobe Acrobat, LibreOffice, PDFtk.
</details>

<details>
<summary><b>🤖 L'IA est obligatoire ?</b></summary>

Non ! C'est 100% optionnel. L'app fonctionne parfaitement sans clé OpenAI.
</details>

<details>
<summary><b>📄 Le PDF rempli est vide ?</b></summary>

Certains lecteurs PDF sont capricieux. Essaie **Adobe Reader** ou ouvre directement dans **Chrome**.
</details>

<details>
<summary><b>🔒 C'est sécurisé pour la prod ?</b></summary>

La base est solide, mais pour la prod ajoute : HTTPS, PostgreSQL, Redis, monitoring. Voir la doc.
</details>

---

## 📜 Licence

```
MIT License - Fais ce que tu veux avec ! 🎉
```

Voir [LICENSE](LICENSE) pour les détails légaux.

---

<div align="center">

### 🌟 Si ce projet t'aide, laisse une ⭐ !

<br>

Made with ❤️ and ☕ 

<br>

**[⬆ Retour en haut](#)**

</div>
