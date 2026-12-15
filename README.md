<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:092E20,100:44B78B&height=200&section=header&text=OnlineCourse&fontSize=56&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=Plateforme%20de%20cours%20en%20ligne%20et%20de%20QCM%20avec%20Django&descSize=19&descAlignY=60" alt="Bannière OnlineCourse" width="100%">

<img src="https://readme-typing-svg.herokuapp.com?font=Fira+Code&weight=600&size=20&pause=1200&color=44B78B&center=true&vCenter=true&width=780&lines=Cours+%E2%86%92+le%C3%A7ons+%E2%86%92+questions+QCM;Back-office+Django+avec+inlines+dynamiques;Soumissions+tra%C3%A7ables+par+utilisateur;Architecture+MVT+%C2%B7+Python+%C2%B7+Git" alt="Texte animé">

<br>

[![Django](https://img.shields.io/badge/Django-092E20?logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Git](https://img.shields.io/badge/Git-F05032?logo=git&logoColor=white)](https://git-scm.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENCE)

**Projet Master 2 · Développement web · Back-end Django**

*Créer un cours, le découper en leçons, y ajouter des questions à choix multiples, puis enregistrer les réponses des apprenants.*

<img src="images/Ajouter%20_questions.png" alt="Formulaire d'ajout d'une question QCM avec ses choix" width="88%">

</div>

---

> **En 30 secondes.** Une application **Django** dont le cœur est un **back-office d'administration** : un formateur crée des **cours**, les découpe en **leçons ordonnées**, ajoute des **questions QCM** avec leurs **choix** (dont la bonne réponse, cochée dans un champ `is_correct`), et les **soumissions** des utilisateurs sont enregistrées avec horodatage. Les **groupes et permissions** de Django gèrent les droits. Les captures montrent le **back-office en fonctionnement**, mais avec une **base vide** ; la partie apprenant et la notation automatique ne sont **pas encore démontrées**.

---

## 📑 Table des matières

| | Section | | Section |
|---|---------|---|---------|
| 1 | [Contexte et objectif](#-contexte-et-objectif) | 8 | [Contrôle de cohérence](#-contrôle-de-cohérence) |
| 2 | [Le problème central](#-le-problème-central) | 9 | [Analyse critique](#-analyse-critique) |
| 3 | [Description du projet](#-description-du-projet) | 10 | [Installation et lancement](#-installation-et-lancement) |
| 4 | [Fonctionnement](#-fonctionnement) | 11 | [Structure du projet](#-structure-du-projet) |
| 5 | [Modèle de données](#️-modèle-de-données) | 12 | [Stack technique](#️-stack-technique) |
| 6 | [Démonstration commentée](#-démonstration-commentée) | 13 | [Compétences démontrées](#-compétences-démontrées) |
| 7 | [Ce que les captures démontrent](#-ce-que-les-captures-démontrent) | 14 | [Limites et perspectives](#-limites-et-perspectives) |

---

## 🎯 Contexte et objectif

Créer des cours et des évaluations avec des tableurs ou des documents Word est long, difficile à suivre et impossible à corriger automatiquement. Un site de cours en ligne règle ces trois problèmes, à condition d'avoir un espace d'administration clair pour le formateur.

**Objectif :** concevoir une plateforme Django qui permet de structurer un parcours pédagogique (cours, leçons, QCM) et d'enregistrer les réponses des apprenants, avec une gestion des droits fondée sur les groupes.

| # | Objectif spécifique |
|---|---------------------|
| 1 | **Structurer** le contenu : un cours contient des leçons ordonnées, une leçon contient des questions |
| 2 | **Simplifier la saisie** : créer une question et ses choix en une seule page |
| 3 | **Enregistrer** les réponses des apprenants avec leur auteur |
| 4 | **Contrôler les accès** avec les utilisateurs, groupes et permissions de Django |
| 5 | **Garder une architecture claire** (MVT) facile à faire évoluer |

## 🧩 Le problème central

> **Comment permettre à un formateur non développeur de construire un parcours de cours avec évaluation, sans toucher au code, tout en gardant les données structurées et les accès contrôlés ?**

| Difficulté | Pourquoi c'est difficile | Réponse apportée |
|------------|--------------------------|------------------|
| **Contenu hiérarchique** | Cours, leçons, questions et choix s'emboîtent | Modèle relationnel avec clés étrangères, champ `order` pour les leçons |
| **Saisie fastidieuse** | Une question demande plusieurs lignes de choix | **Inlines Django** : la question et ses choix se saisissent sur une seule page |
| **Bonne réponse** | Il faut savoir quel choix est correct | Champ booléen `is_correct` sur chaque choix |
| **Qui fait quoi ?** | Un étudiant ne doit pas modifier un cours | Utilisateurs, groupes et permissions Django |
| **Traçabilité** | Il faut savoir qui a répondu quoi | Modèle `Submission` rattaché à l'utilisateur |
| **Du code à écrire** | Une interface d'administration complète coûte cher | Interface d'administration générée par Django (`admin.py`) |

## 📖 Description du projet

Le projet repose sur l'**interface d'administration de Django**, personnalisée par `admin.py`. Un administrateur peut :

- créer des **cours** (nom, description) ;
- ajouter des **leçons** ordonnées à un cours, avec leurs questions en ligne ;
- saisir des **questions QCM** avec plusieurs choix et la bonne réponse ;
- consulter les **soumissions** des utilisateurs ;
- gérer les **utilisateurs et les groupes** avec des permissions précises.

> D'après l'historique des commits (« Mise à jour du template avec lien Passer l'examen »), un modèle de page côté apprenant existe aussi. **Aucune capture ne le montre pour l'instant** (voir le contrôle de cohérence).

## 🔄 Fonctionnement

```mermaid
flowchart LR
    A["👤 Administrateur<br/>(groupes et permissions)"] --> B["📘 Crée un cours"]
    B --> C["📑 Ajoute des leçons<br/>ordonnées (order)"]
    C --> D["❓ Ajoute des questions<br/>+ choix (is_correct)"]
    D --> E["🧑‍🎓 Un utilisateur répond"]
    E --> F["📝 Soumission enregistrée<br/>(user, question, choix)"]
    F --> G["✅ Score et pourcentage<br/>(à démontrer)"]
```

## 🗄️ Modèle de données

Le modèle est déduit des formulaires visibles sur les captures.

```mermaid
erDiagram
    COURSE ||--o{ LESSON : contient
    LESSON ||--o{ QUESTION : contient
    QUESTION ||--o{ CHOICE : propose
    USER ||--o{ SUBMISSION : soumet
    QUESTION ||--o{ SUBMISSION : concerne
    CHOICE ||--o{ SUBMISSION : "choix retenu"
    COURSE {
        string name
        text description
    }
    LESSON {
        string title
        text description
        int order
    }
    QUESTION {
        string text
    }
    CHOICE {
        string choice_text
        bool is_correct
    }
    SUBMISSION {
        user user
        question question
        choice selected_choice
    }
```

| Modèle | Champs visibles sur les captures |
|--------|----------------------------------|
| **Course** | `name`, `description` |
| **Lesson** | `course` (FK), `title`, `description`, `order` |
| **Question** | `lesson` (FK), `text` |
| **Choice** | `question` (FK), `choice_text`, `is_correct` |
| **Submission** | `user`, `question`, `selected_choice` |

> ⚠️ L'ancien README décrivait `Submission` avec `score` et `submitted_at`. Le formulaire de la capture 11 montre **`User`, `Question` et `Selected choice`**. Vérifiez `models.py` et gardez le modèle réel dans ce tableau.

## 📸 Démonstration commentée

Les captures suivent le parcours d'un formateur : **accueil du back-office → accès et rôles → contenu pédagogique → évaluation**. Chacune est expliquée : ce qu'on **observe**, ce que ça **démontre**, et ce qu'il **reste à corriger**.

> 💡 Toutes les listes (cours, leçons, questions, groupes) affichent **« 0 »** : la base de données était vide au moment des captures. Cela montre les écrans, mais pas encore le projet « en usage ».

### Étape 1 · Accueil de l'administration

<p align="center">
  <img src="images/Administration.png" alt="Administration Django" width="85%">
</p>

| | |
|---|---|
| 👁️ **Observation** | Le titre **« Administration Django »** et le message *« Administration du site »*. Deux blocs : **Authentification et autorisation** (Groupes, Utilisateurs) et **Cours** (Cours, Leçons, Questions, Soumissions), chacun avec les liens **Ajouter** et **Changement**. À droite, un panneau **« Actions récentes »** (« Aucun disponible »). En haut : *Bienvenue, admin* et les liens *Voir le site, Modifier le mot de passe, Déconnectez-vous*. |
| 🧠 **Interprétation** | Tous les modèles métier sont enregistrés dans l'administration et regroupés sur un seul écran. La séparation entre **comptes** et **contenu pédagogique** est nette. L'interface est ici **en français**. |
| ⚠️ **À noter** | L'apparence est celle du **thème standard de Django** : la personnalisation porte sur l'organisation des modèles et les inlines, pas sur le design. |
| 🎓 **Compétence** | Enregistrement de modèles dans `admin.py` |

### Étape 2 · Accès, utilisateurs et rôles

<table>
  <tr>
    <td width="50%" valign="top">
      <b>Espace Authentification</b><br><br>
      <img src="images/Connexion.png" alt="Administration de l'authentification" width="100%"><br><br>
      L'écran <i>« Authentication and Authorization administration »</i>, avec <b>Groups</b> et <b>Users</b> (Add / Change), après connexion de <code>admin</code>. Interface <b>en anglais</b>.
    </td>
    <td width="50%" valign="top">
      <b>Liste des utilisateurs</b><br><br>
      <img src="images/Utilisateurs.png" alt="Liste des utilisateurs" width="100%"><br><br>
      <b>1 utilisateur</b> : <code>admin</code>, statut « staff » coché. Filtres : <i>By staff status, By superuser status, By active</i>, plus <i>Show counts</i> et une liste d'actions.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <b>Groupes (vide)</b><br><br>
      <img src="images/Groupes.png" alt="Liste des groupes" width="100%"><br><br>
      <i>« Select group to change »</i> : <b>0 groups</b>, avec recherche et bouton <i>ADD GROUP</i>.
    </td>
    <td width="50%" valign="top">
      <b>Création d'un groupe</b><br><br>
      <img src="images/Ajouter.png" alt="Ajout d'un groupe" width="100%"><br><br>
      Champ <i>Name</i> et double sélecteur <b>Available permissions / Chosen permissions</b> avec filtres, flèches, <i>Choose all permissions</i> et <i>Remove all permissions</i>.
    </td>
  </tr>
</table>

| | |
|---|---|
| 🧠 **Interprétation** | Le projet s'appuie sur le **système de permissions de Django** : chaque modèle a ses droits (*Can add, change, delete, view*), qu'on peut regrouper dans un groupe. **Aucun groupe n'est créé** et seul le compte administrateur existe : le principe est en place, mais **aucun rôle (enseignant, étudiant) n'est encore défini**. |
| ⚠️ **À corriger** | Créer au moins deux groupes (*Enseignants*, *Étudiants*) avec leurs permissions, puis refaire ces captures remplies. La capture « Connexion » montre en réalité **l'écran qui suit la connexion**, pas la page de connexion. |
| 🎓 **Compétence** | Authentification et autorisations Django, contrôle d'accès par groupes |

### Étape 3 · Contenu pédagogique

<table>
  <tr>
    <td width="50%" valign="top">
      <b>Liste des cours</b><br><br>
      <img src="images/cours.png" alt="Liste des cours" width="100%"><br><br>
      <i>« Select course to change »</i> : <b>0 courses</b>, recherche et bouton <i>ADD COURSE</i>.
    </td>
    <td width="50%" valign="top">
      <b>Ajouter un cours</b><br><br>
      <img src="images/Aouter_cours.png" alt="Ajout d'un cours" width="100%"><br><br>
      Champs <i>Name</i> et <i>Description</i>, avec <b>SAVE</b>, <b>Save and add another</b> et <b>Save and continue editing</b>.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <b>Liste des leçons</b><br><br>
      <img src="images/Mati%C3%A8res.png" alt="Liste des leçons" width="100%"><br><br>
      <i>« Select lesson to change »</i> : <b>0 lessons</b>, bouton <i>ADD LESSON</i>.
    </td>
    <td width="50%" valign="top">
      <b>Ajouter une leçon</b><br><br>
      <img src="images/Ajouter_mati%C3%A8res.png" alt="Ajout d'une leçon" width="100%"><br><br>
      Sélecteur <i>Course</i>, <i>Title</i>, <i>Description</i>, <i>Order</i> (valeur 0 par défaut) et section en ligne <b>QUESTIONS</b>.
    </td>
  </tr>
</table>

| | |
|---|---|
| 🧠 **Interprétation** | La hiérarchie **cours → leçon** est respectée par une clé étrangère. Le champ **`Order`** donne la séquence des leçons dans un cours. La section **QUESTIONS en ligne** permet d'ajouter des questions **sans quitter la page de la leçon**. Les trois boutons d'enregistrement accélèrent la saisie en série. |
| ⚠️ **À corriger** | Les libellés mélangent anglais (`Name`, `Title`) et français. Définir `LANGUAGE_CODE = "fr"` et des `verbose_name` en français. |
| 🎓 **Compétence** | Relations entre modèles, `TabularInline`, ergonomie de l'administration |

### Étape 4 · Le cœur du QCM : questions et choix

<table>
  <tr>
    <td width="50%" valign="top">
      <b>Liste des questions</b><br><br>
      <img src="images/Question.png" alt="Liste des questions" width="100%"><br><br>
      <i>« Select question to change »</i> : <b>0 questions</b>, recherche et bouton <i>ADD QUESTION</i>.
    </td>
    <td width="50%" valign="top">
      <b>Ajouter une question</b><br><br>
      <img src="images/Ajouter%20_questions.png" alt="Ajout d'une question" width="100%"><br><br>
      <i>Lesson</i> (avec crayon, plus et œil pour modifier, créer ou voir), <i>Question text</i>, puis tableau <b>CHOIXS</b> : <i>Choice text</i>, <b>Is correct</b>, <i>Delete?</i>, avec 3 lignes vides et <i>Add another Choix</i>.
    </td>
  </tr>
</table>

| | |
|---|---|
| 🧠 **Interprétation** | C'est **la fonction la plus aboutie du projet** : on écrit la question et ses choix **sur une seule page**, et on **coche la bonne réponse**. Le tableau propose **3 choix vides** à l'ouverture (comportement par défaut des inlines) et un lien pour en ajouter. Les icônes à côté de *Lesson* permettent de créer ou modifier une leçon sans changer de page. |
| ⚠️ **À corriger** | Le titre de la section affiche **« CHOIXS »** (un « s » ajouté à « Choix ») et le lien « Add another Choix » : définir `verbose_name_plural = "Choix"` dans le modèle. Rien n'empêche aujourd'hui de **cocher plusieurs bonnes réponses**, ni **aucune** : ajouter une validation selon le type de QCM voulu. |
| 🎓 **Compétence** | Inlines Django, modélisation d'un QCM |

### Étape 5 · Les soumissions

<p align="center">
  <img src="images/Soumission.png" alt="Ajout d'une soumission" width="85%">
</p>

| | |
|---|---|
| 👁️ **Observation** | Le formulaire **« Add submission »** contient trois listes déroulantes : **User**, **Question** et **Selected choice**, avec les boutons d'enregistrement habituels. |
| 🧠 **Interprétation** | Une soumission relie **un utilisateur à une question et au choix qu'il a retenu** : c'est ce qui rend les réponses **traçables**. À partir de ces enregistrements, on peut déduire si la réponse est correcte (via `is_correct`) et calculer un score. |
| ⚠️ **À corriger** | **Rien ne montre ici le score ni le pourcentage** annoncés dans l'ancien README. De plus, le champ *Selected choice* est une **liste indépendante de la question** : on peut choisir une réponse qui n'appartient pas à la question. Ajouter une validation (`clean()`) et une contrainte d'unicité par utilisateur et par question. |
| 🎓 **Compétence** | Modélisation d'événements utilisateur, intégrité des données |

> 📎 Le dépôt contient aussi `Soumettre.png` (liste des soumissions avec filtre temporel). Je n'ai pas pu examiner cette image : relisez-la et ajoutez-la ici si elle est pertinente.

## ✅ Ce que les captures démontrent

| Capacité | Illustrée par |
|----------|---------------|
| Back-office Django complet pour 4 modèles métier | Étape 1 |
| Authentification et gestion des utilisateurs | Étape 2 |
| Permissions fines par groupe (*Can add / change / delete / view*) | Étape 2 (Ajouter un groupe) |
| Hiérarchie cours → leçon → question → choix | Étapes 3 et 4 |
| Séquencement des leçons (`order`) | Étape 3 |
| Saisie d'une question et de ses choix en une page | Étape 4 |
| Enregistrement des réponses par utilisateur | Étape 5 |

## 🧪 Contrôle de cohérence

Ce tableau compare **ce que le projet annonçait** avec **ce que les captures montrent**.

| Affirmation de l'ancien README | Ce que montrent les captures | Verdict |
|-------------------------------|------------------------------|:-------:|
| Back-office « personnalisé, moderne et intuitif » | Thème standard de Django ; la personnalisation porte sur les inlines | ⚠️ Nuancé |
| Inlines dynamiques pour les choix | Tableau de choix avec cases « Is correct » dans l'ajout de question | ✅ Cohérent |
| Correction automatique, score et pourcentage | Aucun score visible ; la soumission contient *User, Question, Selected choice* | ❌ Non démontré |
| `Submission` = `user, score, submitted_at` | Formulaire : `User, Question, Selected choice` | ❌ Incohérent |
| Gestion des rôles par groupes | **0 groupe**, un seul utilisateur (`admin`) | ⚠️ Prévu, non utilisé |
| « Vue externe du cours » responsive (Bootstrap 5) | Aucune capture côté apprenant ; `Cours_extérieur.png` **n'existe pas** dans le dépôt | ❌ Non démontré |
| Traçabilité par horodatage et filtres temporels | Filtre « By submitted at » non vérifié (image non examinée) | ⚠️ À vérifier |
| Captures de données réelles | Toutes les listes affichent « 0 » | ⚠️ Base vide |

## 🔬 Analyse critique

Un projet web ne se juge pas seulement à ses écrans. Voici ce que j'ai relevé, la cause probable et le correctif prévu.

| Constat | Où | Cause probable | Correctif prévu |
|---------|-----|----------------|-----------------|
| **Base vide** : « 0 courses, 0 lessons, 0 questions, 0 groups » | Étapes 2 à 4 | Captures prises avant la saisie de données | Créer des données de démonstration (fixtures) et refaire les captures |
| **Aucun parcours apprenant montré** | Ensemble | Seul le back-office est capturé | Capturer la page cours, le passage de l'examen et le résultat |
| **Notation automatique non démontrée** | Étape 5 | Pas de score dans le modèle visible | Montrer le calcul (vue, méthode du modèle) avec un exemple chiffré |
| **Modèle `Submission` incohérent avec la documentation** | Étape 5 | README écrit avant le code final | Aligner la documentation sur `models.py` |
| **Réponse hors question possible** | Étape 5 | `selected_choice` non filtré | Validation `clean()` : le choix doit appartenir à la question |
| **Plusieurs bonnes réponses possibles** ou aucune | Étape 4 | Aucune contrainte sur `is_correct` | Valider le nombre de bonnes réponses par question |
| **Libellés mélangés anglais et français**, « CHOIXS » | Étapes 3 et 4 | `verbose_name` non définis, pluriel automatique | `LANGUAGE_CODE = "fr"`, `verbose_name` et `verbose_name_plural` |
| **Noms d'images fragiles** : `Aouter_cours.png` (faute), `Ajouter _questions.png` (espace), accents | Dossier `images/` | Renommages successifs | Renommer en minuscules sans accent ni espace |
| **Dossier `.vscode` versionné** | Racine du dépôt | Ajouté au premier commit | `git rm -r --cached .vscode`, puis l'ajouter à `.gitignore` |
| **Adresse e-mail visible** (`@horizon-university.tn`) | `Utilisateurs.png` | Capture non floutée | Flouter ou utiliser un compte de démonstration |
| **Nom de dépôt commençant par un tiret** (`-cours-en-ligne-django`) | GitHub | Nom créé avec un caractère de tête | Renommer en `django-online-course` (le tiret fait échouer `cd` dans un terminal) |
| **Aucun test automatisé** | Dépôt | Non réalisés | Tests unitaires de la notation et des validations |

> Ces points sont **assumés et documentés**. La structure du modèle (cours → leçons → questions → choix) et les inlines sont de vrais acquis ; il manque surtout la preuve du côté apprenant et de la notation.

## 🚀 Installation et lancement

### Prérequis

- Python 3.10 ou supérieur
- Git

<details open>
<summary><b>📦 Étapes d'installation</b></summary>

**1. Cloner le dépôt**

```bash
git clone https://github.com/kabangesylvain-ui/-cours-en-ligne-django.git
cd ./-cours-en-ligne-django
```

> Le nom du dépôt commence par un tiret : `./` évite que le terminal le prenne pour une option. Un renommage du dépôt règle le problème.

**2. Créer un environnement virtuel**

```bash
python -m venv venv

# Windows (CMD / PowerShell)
venv\Scripts\activate

# Windows (Git Bash)
source venv/Scripts/activate

# macOS / Linux
source venv/bin/activate
```

**3. Installer les dépendances**

```bash
pip install django
```

**4. Préparer la base de données et un compte administrateur**

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

**5. Lancer le serveur**

```bash
python manage.py runserver
```

| Adresse | Contenu |
|---------|---------|
| http://127.0.0.1:8000/admin/ | Back-office d'administration |
| http://127.0.0.1:8000/ | Application (à confirmer selon vos `urls.py`) |

</details>

> Pour retrouver exactement les mêmes versions, générez un fichier `requirements.txt` avec `pip freeze > requirements.txt`.

## 📁 Structure du projet

<details>
<summary><b>Afficher l'arborescence</b></summary>

```
-cours-en-ligne-django/
├── cours/            # Application métier (modèles, vues, admin)
├── cours en ligne/   # Dossier du projet Django (configuration)
├── images/           # Captures d'écran du README
├── manage.py
├── .gitignore
├── LICENCE
└── README.md
```

> L'ancien README annonçait aussi un dossier `templates/` et un dossier `.vscode/` est présent dans le dépôt : vérifiez l'arborescence réelle avec `git ls-files`.

</details>

## 🧰 Stack technique

| Catégorie | Technologies |
|-----------|--------------|
| **Backend** | Python 3, Django (modèles, ORM, administration) |
| **Base de données** | SQLite3 en développement, PostgreSQL ou MySQL possibles en production |
| **Sécurité** | Authentification, permissions et protection CSRF de Django |
| **Frontend** | HTML, CSS, Bootstrap 5 annoncé *(non visible sur les captures)* |
| **Versionnement** | Git et GitHub |
| **Environnement** | Visual Studio Code |

## 🏆 Compétences démontrées

- **Django** : modèles, relations, ORM, administration personnalisée
- **Modélisation relationnelle** : hiérarchie cours, leçons, questions, choix, soumissions
- **Ergonomie d'administration** : inlines, ordonnancement, boutons de saisie en série
- **Contrôle d'accès** : utilisateurs, groupes et permissions
- **Bonnes pratiques Git** : historique de 17 commits, licence MIT
- **Esprit critique** : écarts entre documentation et réalité identifiés et corrigés

## 🚧 Limites et perspectives

**Limites**

- Les captures montrent surtout le **back-office** ; l'**espace apprenant** n'est pas documenté.
- La **notation automatique** annoncée n'est pas encore démontrée.
- La base est **vide** sur toutes les captures.
- **Aucun test automatisé** n'accompagne le projet.
- Le design reste celui du **thème standard** de Django.

**Perspectives**

- Créer des **données de démonstration** et refaire les captures
- Développer et documenter le **parcours apprenant** : consulter un cours, passer l'examen, voir son résultat
- Calculer le **score et le pourcentage** de chaque tentative, avec un historique
- Ajouter des **validations** (une bonne réponse par question, choix appartenant à la question)
- Créer les **groupes Enseignants et Étudiants** avec leurs permissions
- Écrire des **tests unitaires** et une intégration continue
- **Déployer** l'application (PostgreSQL, serveur WSGI)

## 📄 Licence

Projet distribué sous licence **MIT** (voir le fichier [LICENCE](LICENCE)).

---

<div align="center">

### 👤 Auteur

**Sylvain Kabange Mbuya** · Master 2 Big Data & Data Science Engineering

[![GitHub](https://img.shields.io/badge/GitHub-kabangesylvain--ui-181717?logo=github)](https://github.com/kabangesylvain-ui)

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:44B78B,100:092E20&height=100&section=footer" alt="" width="100%">

</div>
