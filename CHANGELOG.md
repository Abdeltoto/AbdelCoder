# Changelog

Toutes les modifications notables de ce projet seront documentées dans ce fichier.

Le format est basé sur [Keep a Changelog](https://keepachangelog.com/fr/1.0.0/),
et ce projet adhère au [Semantic Versioning](https://semver.org/lang/fr/).

## [1.0.0] - 2025-11-28

### ✨ Ajouté

#### Core Features
- Import de PDF avec champs AcroForm (max 20 Mo, 150 champs)
- Parsing automatique des champs PDF avec pypdf
- Détection automatique des types de champs (text, checkbox, select, etc.)
- Interface admin complète pour gérer les formulaires
- Édition des champs (labels, types, validations, options)
- Publication/dépublication de formulaires
- Formulaire web public responsive
- Navigation multi-pages pour formulaires complexes
- Validation côté client (HTML5 + JavaScript)
- Validation côté serveur (Python)
- Sauvegarde automatique en brouillon (localStorage)
- Génération de PDF rempli avec pypdf
- Téléchargement du PDF rempli
- Stockage des soumissions en base de données
- Export des soumissions en JSON
- Export des soumissions en CSV

#### Sécurité
- Authentification admin avec Flask-Login
- Hash des mots de passe (PBKDF2)
- Protection CSRF sur tous les formulaires
- Validation mimetype des uploads (PDF uniquement)
- Limitation de taille des uploads (20 Mo)
- Limitation du nombre de champs (150)
- Rate limiting sur les soumissions (5 req/10 min)
- Validation serveur complète de toutes les données

#### IA (Optionnel)
- Service de suggestions IA avec OpenAI
- Suggestions de labels intelligents
- Suggestions de validations appropriées
- Détection automatique des champs requis

#### Interface
- Design moderne et épuré
- Interface admin intuitive
- Formulaires publics responsives
- Messages flash pour retours utilisateur
- Indicateurs de statut (publié/brouillon)
- Navigation par pages pour longs formulaires
- Modal de confirmation après soumission

#### Tests
- Tests unitaires des modèles
- Tests du service PDF (parse + fill)
- Tests du service de validation
- Tests des routes admin
- Tests des routes publiques
- Configuration pytest complète
- Couverture de code > 80%

#### Documentation
- README.md complet (fonctionnalités, installation, usage)
- INSTALL.md détaillé (installation pas-à-pas, troubleshooting)
- QUICK_START.md (démarrage en 5 minutes)
- TEST_GUIDE.md (guide de test complet)
- PROJECT_SUMMARY.md (vue d'ensemble technique)
- CONTRIBUTING.md (guide pour contributeurs)
- START_HERE.md (point d'entrée pour nouveaux utilisateurs)
- CHANGELOG.md (ce fichier)
- LICENSE (MIT)

#### Scripts et Configuration
- Script de génération de PDF de démo
- Script de lancement Linux/Mac (run.sh)
- Script de lancement Windows (run.bat)
- Fichier de configuration Flask (config.py)
- Configuration pytest (pytest.ini)
- Configuration Git (.gitignore, .gitattributes)
- Variables d'environnement (.env.sample, .flaskenv)

#### Modèles de données
- Modèle User (administrateur)
- Modèle Template (formulaire PDF)
- Modèle Field (champ de formulaire)
- Modèle Submission (soumission utilisateur)

#### Services métier
- PDFService : parsing et remplissage de PDFs
- AIService : suggestions IA
- FormValidator : validation de formulaires
- ExportService : export JSON/CSV

#### Endpoints API
- 12 endpoints admin (login, upload, edit, publish, etc.)
- 5 endpoints publics (form, submit, download, etc.)
- 1 endpoint IA (suggestions)

### 🔧 Technique

#### Backend
- Flask 3.0 avec application factory pattern
- SQLAlchemy pour l'ORM
- Flask-Login pour l'authentification
- Flask-WTF pour les formulaires et CSRF
- pypdf 3.17 pour manipulation PDF
- python-dotenv pour variables d'environnement
- OpenAI SDK pour suggestions IA

#### Frontend
- Templates Jinja2
- CSS3 moderne (flexbox, grid)
- JavaScript vanilla (pas de framework)
- Fetch API pour requêtes AJAX
- LocalStorage API pour brouillons

#### Base de données
- SQLite pour développement
- Migrations automatiques au démarrage
- Relations entre modèles
- JSON fields pour données flexibles

#### Déploiement
- Support Gunicorn (production)
- Variables d'environnement
- Séparation dev/prod

### 📋 Types de champs supportés
- Text (texte libre)
- Number (numérique)
- Email (avec validation)
- Date (format YYYY-MM-DD)
- Checkbox (case à cocher)
- Radio (boutons radio)
- Select (liste déroulante)

### 🚀 Optimisations
- Parsing PDF en une seule passe
- Mise à jour AJAX pour édition de champs
- Validation progressive (client puis serveur)
- Lazy loading des templates
- Index sur clés étrangères

### 📊 Statistiques v1.0.0
- **Fichiers Python** : ~25
- **Templates HTML** : 9
- **Lignes de code** : ~2500+
- **Tests** : 15+
- **Routes** : 22
- **Services** : 4
- **Documentation** : 8 fichiers MD

### ⚠️ Limitations connues
- Support uniquement PDF AcroForm (pas d'OCR)
- Pas d'éditeur visuel drag & drop
- Pas de signatures électroniques qualifiées
- SQLite (PostgreSQL recommandé pour production)
- Rate limiting en mémoire (Redis recommandé)
- Un seul administrateur
- Pas d'intégrations tierces (webhooks, etc.)

### 🔜 Améliorations futures possibles
- Multi-admin avec rôles
- Éditeur visuel
- Support OCR pour PDF scannés
- Notifications email
- Webhooks
- API REST complète
- Dashboard analytics
- Multi-langue (i18n)
- Signatures électroniques
- Versioning des templates

---

## Format de versioning

[MAJOR.MINOR.PATCH]
- **MAJOR** : Changements incompatibles
- **MINOR** : Nouvelles fonctionnalités rétro-compatibles
- **PATCH** : Corrections de bugs

## Types de changements

- **✨ Ajouté** : Nouvelles fonctionnalités
- **🔧 Modifié** : Modifications de fonctionnalités existantes
- **⚠️ Déprécié** : Fonctionnalités bientôt supprimées
- **🗑️ Supprimé** : Fonctionnalités retirées
- **🐛 Corrigé** : Corrections de bugs
- **🔒 Sécurité** : Corrections de vulnérabilités

