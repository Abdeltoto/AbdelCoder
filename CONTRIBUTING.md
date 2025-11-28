# Guide de contribution - FormPDF

Merci de votre intérêt pour contribuer à FormPDF ! 🎉

## Comment contribuer

### Signaler un bug

1. Vérifiez que le bug n'a pas déjà été signalé dans les [Issues](https://github.com/votre-repo/issues)
2. Ouvrez une nouvelle issue avec :
   - Titre clair et descriptif
   - Description détaillée du problème
   - Étapes pour reproduire
   - Comportement attendu vs actuel
   - Version de Python et système d'exploitation
   - Logs d'erreur si disponibles

### Proposer une fonctionnalité

1. Ouvrez une issue avec le tag `enhancement`
2. Décrivez la fonctionnalité et son utilité
3. Attendez les retours avant de commencer le développement

### Contribuer du code

1. **Fork** le projet
2. **Créer une branche** pour votre fonctionnalité :
   ```bash
   git checkout -b feature/ma-super-fonctionnalite
   ```
3. **Développer** en suivant les bonnes pratiques ci-dessous
4. **Tester** votre code (voir section Tests)
5. **Commit** avec des messages clairs :
   ```bash
   git commit -m "Add: Nouvelle fonctionnalité X"
   ```
6. **Push** vers votre fork :
   ```bash
   git push origin feature/ma-super-fonctionnalite
   ```
7. **Ouvrir une Pull Request** avec :
   - Description claire des changements
   - Référence aux issues liées
   - Screenshots si pertinent

## Standards de code

### Style Python

- Suivre [PEP 8](https://pep8.org/)
- Utiliser des noms de variables explicites
- Maximum 100 caractères par ligne
- Docstrings pour toutes les fonctions/classes

```python
def ma_fonction(param1, param2):
    """
    Description de la fonction.
    
    Args:
        param1 (str): Description du paramètre 1
        param2 (int): Description du paramètre 2
    
    Returns:
        bool: Description du retour
    """
    # Code ici
    return True
```

### Structure des commits

Format recommandé :
```
Type: Description courte (max 50 caractères)

Description détaillée si nécessaire (max 72 caractères par ligne)

Fixes #123
```

Types :
- `Add:` Nouvelle fonctionnalité
- `Fix:` Correction de bug
- `Refactor:` Refactorisation sans changement de fonctionnalité
- `Doc:` Documentation
- `Test:` Ajout/modification de tests
- `Style:` Formatage, typos
- `Perf:` Amélioration de performance

### Tests

Toute nouvelle fonctionnalité doit inclure des tests :

```python
def test_ma_nouvelle_fonctionnalite():
    """Test de ma nouvelle fonctionnalité"""
    # Arrange
    data = setup_test_data()
    
    # Act
    result = ma_fonction(data)
    
    # Assert
    assert result == expected_value
```

Lancer les tests :
```bash
pytest tests/ -v
pytest --cov=app --cov-report=html
```

Objectif : couverture > 80%

## Structure du projet

```
app/
├── __init__.py          # Factory Flask
├── models.py            # Modèles de données
├── forms.py             # Formulaires WTForms
├── admin/               # Blueprint admin
│   └── routes.py
├── public/              # Blueprint public
│   └── routes.py
├── services/            # Logique métier
│   ├── pdf_service.py
│   ├── ai_service.py
│   ├── validator.py
│   └── export_service.py
└── templates/           # Templates Jinja2
```

### Où ajouter du code

- **Nouvelle route admin** → `app/admin/routes.py`
- **Nouvelle route publique** → `app/public/routes.py`
- **Nouveau modèle DB** → `app/models.py`
- **Nouvelle logique métier** → `app/services/`
- **Nouveau template** → `app/templates/`

## Bonnes pratiques

### Sécurité

- ✅ Toujours valider les entrées utilisateur
- ✅ Utiliser des requêtes paramétrées (SQLAlchemy ORM)
- ✅ Ne jamais logger de données sensibles
- ✅ Vérifier les permissions avant toute action admin
- ❌ Ne jamais hardcoder de secrets dans le code

### Performance

- Limiter les requêtes N+1 avec `joinedload()`
- Paginer les résultats si > 100 éléments
- Utiliser des index sur les colonnes fréquemment requêtées
- Optimiser les requêtes PDF (ne parser qu'une fois)

### Base de données

Migrations avec Flask-Migrate (si implémenté) :
```bash
flask db migrate -m "Description du changement"
flask db upgrade
```

### Documentation

- README.md pour vue d'ensemble
- Docstrings pour toutes les fonctions publiques
- Commentaires pour logique complexe uniquement
- Mettre à jour CHANGELOG.md

## Checklist avant Pull Request

- [ ] Le code suit PEP 8
- [ ] Tous les tests passent (`pytest`)
- [ ] Nouveaux tests ajoutés pour nouvelle fonctionnalité
- [ ] Documentation mise à jour si nécessaire
- [ ] Pas de print() ou console.log() oubliés
- [ ] Pas de TODO laissés dans le code
- [ ] Messages de commit clairs
- [ ] Branch à jour avec `main`

```bash
# Synchroniser avec main
git checkout main
git pull upstream main
git checkout ma-branche
git rebase main
```

## Questions ?

N'hésitez pas à :
- Ouvrir une issue de discussion
- Contacter les mainteneurs
- Consulter la documentation

Merci pour votre contribution ! 🙏

