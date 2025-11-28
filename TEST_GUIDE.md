# Guide de test - FormPDF

Ce guide vous permet de tester toutes les fonctionnalités de l'application en 15 minutes.

## Prérequis

Application lancée sur http://localhost:5000

```bash
python run.py
```

## Test 1 : Génération du PDF de démo (1 min)

```bash
python generate_demo_pdf.py
```

✅ Fichier `demo_form.pdf` créé avec 5 champs

## Test 2 : Connexion admin (1 min)

1. Ouvrir http://localhost:5000/admin
2. Se connecter avec :
   - Username : `admin` (ou celui de votre .env)
   - Password : `admin123` (ou celui de votre .env)

✅ Redirection vers le dashboard admin

## Test 3 : Import PDF (2 min)

1. Cliquer sur "**+ Nouveau formulaire**"
2. Nommer : `Formulaire de test`
3. Uploader `demo_form.pdf`
4. Cliquer "Importer"

✅ Redirection vers l'édition
✅ Message : "5 champs détectés"
✅ Tableau avec les champs : nom, prenom, email, telephone, accepte_conditions

## Test 4 : Édition des champs (3 min)

Pour chaque champ, tester :

| PDF Name | Label | Type | Requis |
|----------|-------|------|--------|
| nom | Nom de famille | text | ✓ |
| prenom | Prénom | text | ✓ |
| email | Adresse email | email | ✓ |
| telephone | Numéro de téléphone | number | ✗ |
| accepte_conditions | J'accepte les conditions | checkbox | ✓ |

1. Éditer les labels directement dans le tableau
2. Changer les types via les selects
3. Cocher/décocher "Requis"
4. Cliquer "**Enregistrer les modifications**"

✅ Message : "Modifications enregistrées"

## Test 5 : Suggestions IA (optionnel, 1 min)

Si vous avez configuré `OPENAI_API_KEY` :

1. Cliquer sur le bouton ✨ à côté d'un champ
2. Attendre la suggestion
3. Vérifier que le label est mis à jour

✅ Message : "Suggestion IA appliquée"

## Test 6 : Publication (1 min)

1. Cliquer sur "**Publier**"
2. Copier l'URL du formulaire (ex: http://localhost:5000/f/1)

✅ Badge "✓ Publié" visible
✅ Bouton "Voir le formulaire" apparaît

## Test 7 : Formulaire public (3 min)

1. Ouvrir l'URL copiée dans un **nouvel onglet** (ou mode navigation privée)
2. Vérifier l'affichage des champs
3. **Test brouillon** :
   - Remplir partiellement (ex: nom + prénom)
   - Rafraîchir la page (F5)
   - ✅ Les données sont toujours là (localStorage)

4. **Test validation** :
   - Soumettre sans remplir
   - ✅ Messages d'erreur pour champs requis
   - Mettre un email invalide (ex: "test")
   - ✅ Erreur "doit être une adresse email valide"

5. **Soumission valide** :
   - Nom : `Dupont`
   - Prénom : `Jean`
   - Email : `jean.dupont@example.com`
   - Téléphone : `0612345678`
   - Conditions : ✓
   - Soumettre

✅ Modal "Formulaire envoyé !"
✅ Bouton "Télécharger le PDF rempli"

## Test 8 : Téléchargement PDF (1 min)

1. Cliquer sur "**Télécharger le PDF rempli**"
2. Ouvrir le PDF téléchargé

✅ PDF téléchargé (ex: `formulaire_rempli_1.pdf`)
✅ Champs remplis avec les bonnes valeurs

**Note** : Si les valeurs ne s'affichent pas, essayez :
- Adobe Reader
- Chrome (ouvrir directement dans le navigateur)
- Activer "NeedAppearances" dans les préférences du lecteur

## Test 9 : Voir les soumissions (2 min)

1. Retour à l'admin (http://localhost:5000/admin)
2. Cliquer sur "**Soumissions**" pour le template
3. Vérifier la liste :
   - ✅ 1 soumission
   - ✅ Date/heure
   - ✅ IP
   - ✅ Aperçu des données
   - ✅ Bouton "Télécharger PDF"

## Test 10 : Export de données (1 min)

### Export JSON
1. Cliquer sur "**Export JSON**"
2. Ouvrir le fichier téléchargé

✅ Format :
```json
[
  {
    "id": 1,
    "created_at": "2025-11-28T...",
    "data": {
      "nom": "Dupont",
      "prenom": "Jean",
      "email": "jean.dupont@example.com",
      "telephone": "0612345678",
      "accepte_conditions": true
    }
  }
]
```

### Export CSV
1. Cliquer sur "**Export CSV**"
2. Ouvrir dans Excel/Calc

✅ Colonnes : ID, Date, IP, Nom, Prénom, Email, Téléphone, Conditions
✅ Données correctes

## Test 11 : Dépublication (1 min)

1. Retour à l'édition du template
2. Cliquer "**Dépublier**"
3. Essayer d'accéder à l'URL publique

✅ Message "Ce formulaire n'est pas disponible"

## Test 12 : Multi-soumissions & Rate Limiting (2 min)

1. Republier le formulaire
2. Ouvrir l'URL publique
3. Soumettre 5 fois d'affilée (avec données différentes)

✅ 5 premières soumissions OK
✅ 6ème soumission : "Trop de soumissions. Veuillez réessayer plus tard."

## Test 13 : Suppression (1 min)

1. Retour au dashboard admin
2. Éditer le template
3. Cliquer "**Supprimer**"
4. Confirmer

✅ Template supprimé
✅ Dashboard vide
✅ Fichiers uploads/ et outputs/ nettoyés

## Tests automatisés

### Lancer tous les tests

```bash
pytest -v
```

✅ Tous les tests passent

### Avec couverture

```bash
pytest --cov=app --cov-report=html
```

✅ Couverture > 80%

Ouvrir `htmlcov/index.html` pour voir le détail.

## Checklist complète

- [ ] PDF de démo généré
- [ ] Connexion admin OK
- [ ] Import PDF avec détection champs
- [ ] Édition des labels/types
- [ ] Sauvegarde des modifications
- [ ] Suggestions IA (si configurée)
- [ ] Publication
- [ ] Formulaire public affiché
- [ ] Brouillon localStorage
- [ ] Validation champs requis
- [ ] Validation email
- [ ] Soumission réussie
- [ ] PDF rempli téléchargé et correct
- [ ] Liste des soumissions
- [ ] Export JSON valide
- [ ] Export CSV valide
- [ ] Dépublication
- [ ] Rate limiting fonctionne
- [ ] Suppression template
- [ ] Tests automatisés passent

## Scénarios d'erreur à tester

### Upload fichier non-PDF
1. Essayer d'uploader un .txt ou .jpg

✅ Erreur "Seuls les fichiers PDF sont acceptés"

### PDF sans champs AcroForm
1. Créer un PDF vide (ex: via Word → Export PDF)
2. L'uploader

✅ Erreur "Aucun champ AcroForm détecté"

### Fichier trop gros
1. (Simuler) Upload d'un fichier > 20 Mo

✅ Erreur "Fichier trop volumineux"

### Champs invalides dans formulaire
1. Essayer email = "invalid"

✅ Erreur de validation

### Accès formulaire non publié
1. Accéder à /f/999 ou /f/<id_non_publié>

✅ Redirection ou message "non disponible"

## Performance

### Temps attendus
- Import PDF (5 champs) : < 1 seconde
- Génération PDF rempli : < 2 secondes
- Affichage formulaire : < 500 ms

## Compatibilité navigateurs testés

- ✅ Chrome/Edge (recommandé)
- ✅ Firefox
- ✅ Safari
- ⚠️ IE11 (non supporté)

## Notes

- **localStorage** : Spécifique au navigateur/domaine
- **Rate limiting** : Réinitialisé au redémarrage de l'app (en mémoire)
- **Base de données** : SQLite dans `instance/app.db`
- **Uploads** : Stockés dans `uploads/`
- **PDFs remplis** : Stockés dans `outputs/`

## Nettoyage après tests

```bash
# Supprimer la base de données
rm instance/app.db

# Supprimer les fichiers uploadés
rm -rf uploads/* outputs/*

# Relancer pour réinitialiser
python run.py
```

L'admin sera recréé automatiquement avec les credentials du `.env`.

## Problèmes fréquents

**PDF rempli vide ?**
→ Utiliser Adobe Reader ou Chrome

**Brouillon ne se sauvegarde pas ?**
→ Vérifier localStorage activé (pas en navigation privée)

**Rate limiting trop strict ?**
→ Désactiver dans `.env` : `RATELIMIT_ENABLED=false`

**Tests échouent ?**
→ Vérifier dépendances : `pip install -r requirements.txt`

## Conclusion

Si tous les tests passent, l'application fonctionne correctement ! 🎉

Vous pouvez maintenant :
- Uploader vos propres PDFs AcroForm
- Créer de vrais formulaires
- Partager les liens
- Gérer les soumissions

Bon formulaire ! 📋

