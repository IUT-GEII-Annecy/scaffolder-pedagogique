# Scaffolder Pédagogique

Générateur automatique de structure LaTeX pour supports pédagogiques.

## Installation

```bash
cd /home/ubuntu/supports_latex/tools/scaffolder
pip install -e .
```

## Utilisation

### Générer un semestre

```bash
scaffolder semestre S5 "Algorithmique avancée"
```

Crée un dossier `S5_Algorithmique_avancee/` avec structure complète.

### Générer une séquence

```bash
cd S5_Algorithmique_avancee
scaffolder sequence --num 01 --titre "Graphes et parcours"
```

Crée `Seq01_Graphes_et_parcours/` dans le semestre.

### Générer un document

```bash
cd Seq01_Graphes_et_parcours
scaffolder t tp "Dijkstra" --auto
scaffolder t td "Parcours en largeur" --num 02
scaffolder t cours "Introduction aux graphes"
```

Crée `TP01_Dijkstra/`, `TD02_Parcours_en_largeur/`, etc.

## Types de Documents

- `tp` - Travaux Pratiques
- `td` - Travaux Dirigés
- `cours` - Cours magistral
- `ds` - Devoir Surveillé
- `dm` - Devoir Maison
- `projet` - Projet
- `activite` - Activité pédagogique

## Options

- `--auto` : Numérotation automatique (détecte le prochain numéro disponible)
- `--num N` : Forcer le numéro N
- `--force` : Écraser dossier existant si présent
- `--dry-run` : Simuler sans créer fichiers

## Configuration

Chaque discipline peut personnaliser via `templates/disciplines/[nom]/config.yaml`:

```yaml
discipline_name: "Informatique"
discipline_code: "INFO"
templates_base: "../../templates/base"
templates_override: "../../templates/disciplines/informatique/overrides"
latex_class: "../../latex/UPSTI_Document"
profile: "../../latex/profiles/BUT_GEII.tex"
default_author: "Équipe Informatique"
default_institution: "IUT - Département GEII"
document_types:
  - tp
  - td
  - cours
  - ds
  - dm
  - projet
```

## Système de Templates

Le scaffolder utilise un système hiérarchique :

1. **Templates base** (`templates/base/`) : Templates communs à toutes disciplines
2. **Overrides disciplinaires** (`templates/disciplines/[nom]/overrides/`) : Templates spécifiques

Si un template override existe, il remplace le template base.

## Tokens

Les templates utilisent des tokens remplacés automatiquement :

- `__SEMESTRE_NUM__` → Numéro semestre (S1, S2, etc.)
- `__SEMESTRE_TITRE__` → Titre du semestre
- `__SEQUENCE_NUM__` → Numéro séquence (01, 02, etc.)
- `__SEQUENCE_TITRE__` → Titre de la séquence
- `__T_TYPE__` → Type document (TP, TD, Cours, etc.)
- `__T_NUM__` → Numéro document (01, 02, etc.)
- `__T_TITRE__` → Titre du document
- `__DATE__` → Date de création

## Exemples

### Workflow Complet

```bash
# Créer nouveau semestre
cd disciplines/informatique
scaffolder semestre S2 "Structures de données"

# Créer séquences
cd S2_Structures_de_donnees
scaffolder sequence --num 01 --titre "Listes chaînées"
scaffolder sequence --num 02 --titre "Arbres binaires"

# Créer documents séquence 1
cd Seq01_Listes_chainees
scaffolder t cours "Introduction listes" --auto
scaffolder t td "Exercices listes" --auto
scaffolder t tp "Implémentation liste" --auto

# Compiler
cd Cours01_Introduction_listes
pdflatex Cours01_Introduction_listes.tex
```

### Numérotation Automatique

```bash
# Détecte automatiquement TP01, TP02, etc.
scaffolder t tp "Premier TP" --auto
scaffolder t tp "Deuxième TP" --auto
scaffolder t tp "Troisième TP" --auto
# → TP01_Premier_TP, TP02_Deuxieme_TP, TP03_Troisieme_TP
```

### Forcer Numérotation

```bash
# Forcer numéro spécifique
scaffolder t tp "TP spécial" --num 10
# → TP10_TP_special
```

## Développement

### Mode Développement

```bash
pip install -e .
```

Les modifications du code sont immédiatement actives sans réinstallation.

### Structure du Code

```
scaffolder/
├── __init__.py         # Point d'entrée package
├── cli.py              # Interface ligne de commande
├── core.py             # Logique génération
├── tokens.py           # Gestion tokens
├── types_map.py        # Mapping types documents
└── util.py             # Utilitaires
```

### Tests

```bash
# Test fonctionnel complet
mkdir /tmp/test_scaffolder
cd /tmp/test_scaffolder

scaffolder semestre S_TEST "Test"
cd S_TEST_Test
scaffolder sequence --num 01 --titre "Test"
cd Seq01_Test
scaffolder t tp "Test TP" --auto

# Vérifier structure créée
tree .
```

### Linter

```bash
flake8 scaffolder/
pylint scaffolder/
```

## Architecture

Le scaffolder utilise trois sources de templates :

1. **Templates intégrés** : Templates Python par défaut
2. **Templates base** : `templates/base/` (fichiers physiques)
3. **Templates overrides** : `templates/disciplines/[nom]/overrides/` (prioritaires)

Ordre de priorité : Override > Base > Intégré

## Compatibilité

- Python 3.8+
- Toutes plateformes (Linux, macOS, Windows)
- Aucune dépendance externe (stdlib uniquement)

## License

MIT License

## Support

- Documentation : `docs/guides/GUIDE_UTILISATEUR.md`
- Issues : Voir README.md principal
- Architecture : `ARCHITECTURE_RECOMMANDATIONS.md`
