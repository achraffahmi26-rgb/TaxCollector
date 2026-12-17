# TaxCollector — Système de suivi des recettes fiscales

Application web **Django** permettant de recenser les paiements d'impôts,
de suivre les contributions par contribuable et par type de taxe, et
d'assurer la traçabilité des entrées de fonds publics.

> Projet développé par **Achraf Fahmi** dans un cadre académique.
> Version la plus récente de l'application (l'ancien dépôt `django-project`
> en est la version antérieure). Les montants sont affichés en euros (€),
> comme dans l'application d'origine.

## Aperçu

_Captures réelles de l'application en fonctionnement local, avec des
données de démonstration fictives._

| Connexion | Tableau de bord |
| --- | --- |
| <img src="docs/screenshots/01-login.png" alt="Page de connexion" width="430"> | <img src="docs/screenshots/02-dashboard.png" alt="Tableau de bord" width="430"> |
| **Recettes : recherche et filtrage** | **Fiche contribuable** |
| <img src="docs/screenshots/03-recettes.png" alt="Liste des recettes" width="430"> | <img src="docs/screenshots/04-detail-contribuable.png" alt="Détail d'un contribuable" width="430"> |
| **Ajouter une recette** | **Suggestions** |
| <img src="docs/screenshots/05-ajouter-recette.png" alt="Formulaire d'ajout de recette" width="430"> | <img src="docs/screenshots/06-suggestions.png" alt="Suggestions" width="430"> |

- **Connexion** : accès protégé, toutes les pages de données exigent une authentification.
- **Tableau de bord** : total des recettes, répartition par type d'impôt, principaux contribuables et recettes récentes.
- **Recettes** : liste filtrable par contribuable, type d'impôt, montant et période.
- **Fiche contribuable** : historique des versements et répartition par type d'impôt.
- **Ajouter une recette** : formulaire d'enregistrement d'un versement.
- **Suggestions** : propositions des utilisateurs, avec modification validée et suppression confirmée par POST.

## Identité visuelle

Interface « Trésor » : **vert forêt profond + or** sur fond crème, titres
en serif, cartes arrondies et page de connexion assortie
(`static/css/theme.css`, surcouche UI uniquement — les vues, modèles et
fonctionnalités sont inchangés). La barre de progression du tableau de
bord reflète désormais le pourcentage réel de chaque type d'impôt.

## Fonctionnalités

- **Recettes fiscales** : enregistrement, modification, suppression et
  consultation de chaque versement, rattaché à un contribuable et à un
  type d'impôt.
- **Contribuables** : registre complet avec fiche détaillée et historique
  des versements.
- **Types d'impôt** : référentiel configurable (IR, TVA, taxe foncière,
  IS…).
- **Suggestions** : module de propositions des utilisateurs (ajout,
  liste, modification, suppression).
- **Tableau de bord** : total des recettes, nombre de versements,
  répartition par type d'impôt, principaux contribuables, recettes
  récentes.
- **Recherche et filtrage** : par nom ou identifiant du contribuable,
  type d'impôt, montant (min/max) et période, avec pagination.
- **API statistiques** : endpoint JSON d'agrégation des recettes.
- **Rôles utilisateurs** : *Agent du Trésor* (accès complet) et
  *Analyste Fiscal* (consultation et enregistrement), via les groupes
  Django, plus l'interface d'administration (`/admin/`).

## Technologies

| Couche | Choix |
| --- | --- |
| Backend | Python, Django 4.2.7 |
| Frontend | Templates Django, Bootstrap 5 (fichiers statiques locaux), django-bootstrap5 |
| Base de données | SQLite (développement) |
| Images | Pillow |

## Structure du projet

```
TaxCollector/
├── README.md
├── .gitignore
├── .env.example          # modèle de configuration (sans secrets)
├── manage.py
├── requirements.txt
├── TaxCollector/         # settings, urls, wsgi/asgi
├── fiscal/               # application métier
│   ├── models.py         # Contribuable, TypeImpot, Recette, Suggestion
│   ├── views.py
│   ├── forms.py
│   ├── decorators.py     # contrôle d'accès par rôle
│   ├── middleware.py
│   ├── templatetags/
│   └── migrations/
├── static/               # Bootstrap 5 + icônes + theme.css (local, sans CDN)
├── templates/
│   ├── base.html
│   └── fiscal/           # dashboard, listes, formulaires…
└── docs/
    ├── rapport_py.pdf
    ├── py presentation.pptx
    └── screenshots/      # captures réelles de l'application
```

## Installation

Prérequis : Python 3.10+ et pip.

```bash
git clone <repository-url>
cd TaxCollector

python -m venv venv
source venv/bin/activate        # Windows : venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Puis ouvrir <http://127.0.0.1:8000/> (administration :
<http://127.0.0.1:8000/admin/>).

La base SQLite locale n'est pas versionnée : `migrate` la crée de zéro.

## Configuration

La configuration sensible passe par l'environnement (voir `.env.example`
— ne jamais versionner un vrai `.env`) :

| Variable | Rôle | Défaut (dev) |
| --- | --- | --- |
| `DJANGO_SECRET_KEY` | Clé secrète Django | valeur de développement |
| `DJANGO_DEBUG` | `1` pour activer le debug | `1` |

En production : définir une vraie `DJANGO_SECRET_KEY`, passer
`DJANGO_DEBUG=0`, renseigner `ALLOWED_HOSTS` et utiliser un serveur WSGI
(Gunicorn/uWSGI) avec une base adaptée (PostgreSQL…).

## Utilisation

1. Créer les types d'impôt et les contribuables depuis `/admin/`
   (ou l'interface, selon le rôle).
2. Enregistrer une recette : contribuable, type d'impôt, montant, date,
   référence et observations.
3. Suivre l'activité depuis le tableau de bord, filtrer les recettes et
   consulter les suggestions des utilisateurs.

## Licence

Projet académique — usage pédagogique.
