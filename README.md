# 🎓 OnlineCourse - Plateforme de Gestion de Cours en Ligne (Django)

> Application Django complète pour la gestion de cours en ligne, leçons, QCM, évaluation automatique et suivi des soumissions.

[![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Bootstrap](https://img.shields.io/badge/Bootstrap_5-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white)](https://getbootstrap.com/)
[![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)](https://git-scm.com/)
[![VS Code](https://img.shields.io/badge/VS_Code-007ACC?style=for-the-badge&logo=visual-studio-code&logoColor=white)](https://code.visualstudio.com/)

🔗 **Dépôt GitHub :** [kabangesylvain-ui/-django-online-course](https://github.com/kabangesylvain-ui/-django-online-course)

---

## 📑 Table des Matières

1. [🎯 Objectifs du Projet](#-objectifs-du-projet)
2. [📖 Description du Projet](#-description-du-projet)
3. [✨ Avantages du Projet](#-avantages-du-projet)
4. [🏗️ Architecture Technique](#️-architecture-technique)
5. [🗂️ Modèle de Données](#️-modèle-de-données)
6. [📸 Galerie & Analyse Détaillée des Images](#-galerie--analyse-détaillée-des-images)
7. [🛠️ Stack Technique](#️-stack-technique)
8. [🚀 Installation et Lancement](#-installation-et-lancement)
9. [👨‍💻 Auteur](#-auteur)

---

## 🎯 Objectifs du Projet

- Digitaliser la création et la diffusion de cours en ligne.
- Automatiser l'évaluation des apprenants via des QCM.
- Offrir un back-office d'administration clair et ergonomique.
- Assurer la traçabilité complète des soumissions et des scores.
- Sécuriser les accès via le système de groupes et permissions Django.

---

## 📖 Description du Projet

**OnlineCourse** est une application web développée avec **Django** et **Bootstrap 5**. Elle permet à un administrateur de :

- Créer des **cours** (modules principaux).
- Découper chaque cours en **leçons** ordonnées.
- Ajouter des **questions QCM** avec plusieurs choix et identification de la bonne réponse.
- Enregistrer les **soumissions** des apprenants avec calcul automatique du score et du pourcentage.
- Gérer les **utilisateurs et groupes** avec des permissions fines.

L'interface d'administration est personnalisée pour offrir une expérience moderne et intuitive.

---

## ✨ Avantages du Projet

| Avantage | Bénéfice |
| :--- | :--- |
| Back-office personnalisé | Gestion complète sans toucher au code |
| Inlines dynamiques | Ajout de plusieurs choix directement dans la question |
| Correction automatique | Calcul instantané du score et du pourcentage |
| Gestion des rôles | Permissions granulaires via les groupes Django |
| UI responsive | Compatible mobile, tablette et desktop |
| Architecture MVT | Code modulaire, maintenable et évolutif |

---

## 🏗️ Architecture Technique

-django-online-course/
├── cours_en_ligne/ # Configuration Django (settings, urls, wsgi)
├── cours/ # Application métier (models, views, admin, forms)
├── images/ # Captures d'écran pour la documentation
├── templates/ # Templates HTML + Bootstrap 5
├── manage.py
├── .gitignore
├── LICENCE
└── README.md


---

## 🗂️ Modèle de Données

- **Course** : `name`, `description`
- **Lesson** : `course (FK)`, `title`, `description`, `order`
- **Question** : `lesson (FK)`, `text`
- **Choice** : `question (FK)`, `choice_text`, `is_correct`
- **Submission** : `user`, `score`, `submitted_at`

---

## 📸 Galerie & Analyse Détaillée des Images

> Chaque image est accompagnée d'une **Explication**, d'une **Analyse**, d'une **Description**, d'un **Résultat** et d'une **Interprétation**.

---

### 1. Administration principale

![Administration](https://raw.githubusercontent.com/kabangesylvain-ui/-django-online-course/main/images/Administration.png)

- **Explication :** Vue d'ensemble du back-office Django personnalisé.
- **Analyse :** Deux sections principales : *Authentification et Autorisation* et *Cours*. Actions rapides `+ Ajouter` et `Changement`.
- **Description :** Tableau de bord listant Groupes, Utilisateurs, Cours, Leçons, Questions et Soumissions.
- **Résultat :** Tous les modules métier sont centralisés sur un seul écran.
- **Interprétation :** Preuve d'une configuration avancée de `admin.py` et d'une séparation claire entre utilisateurs et contenu pédagogique.

---

### 2. Gestion des Groupes

![Groupes](https://raw.githubusercontent.com/kabangesylvain-ui/-django-online-course/main/images/Groupes.png)

- **Explication :** Liste des groupes d'utilisateurs.
- **Analyse :** État initial `0 groups`, barre de recherche et bouton `ADD GROUP +`.
- **Description :** Interface de gestion des rôles.
- **Résultat :** Base prête pour le contrôle d'accès basé sur les rôles (RBAC).
- **Interprétation :** Séparation future entre Étudiants, Enseignants et Administrateurs.

---

### 3. Création d'un Groupe avec Permissions

![Ajouter un groupe](https://raw.githubusercontent.com/kabangesylvain-ui/-django-online-course/main/images/Ajouter.png)

- **Explication :** Formulaire `Add group` avec double sélecteur de permissions.
- **Analyse :** Colonne *Available permissions* / *Chosen permissions* avec filtre de recherche.
- **Description :** Attribution fine des droits (`Can add`, `Can change`, `Can delete`, `Can view`).
- **Résultat :** Permissions transférables via les flèches.
- **Interprétation :** Sécurité granulaire ; aucune action critique sans permission explicite.

---

### 4. Connexion / Accès Admin

![Connexion](https://raw.githubusercontent.com/kabangesylvain-ui/-django-online-course/main/images/Connexion.png)

- **Explication :** Écran d'accueil de l'administration.
- **Analyse :** Vue filtrée selon l'utilisateur connecté (`WELCOME, ADMIN`).
- **Description :** Accès restreint à *Authentication and Authorization*.
- **Résultat :** Isolation correcte des vues selon le profil.
- **Interprétation :** Le système d'authentification Django est correctement exploité.

---

### 5. Liste des Cours / Matières

![Cours](https://raw.githubusercontent.com/kabangesylvain-ui/-django-online-course/main/images/cours.png)

- **Explication :** Vue de gestion des cours.
- **Analyse :** Liste des cours avec actions d'ajout et de modification.
- **Description :** Interface de catalogue des modules.
- **Résultat :** Cours consultables et modifiables.
- **Interprétation :** Le formateur peut organiser facilement son catalogue.

---

### 6. Ajouter un Cours

![Ajouter un cours](https://raw.githubusercontent.com/kabangesylvain-ui/-django-online-course/main/images/Ajouter_cours.png)

- **Explication :** Formulaire `Add course`.
- **Analyse :** Champs `Name` et `Description`, boutons `SAVE`, `Save and add another`, `Save and continue editing`.
- **Description :** Création d'un nouveau cours.
- **Résultat :** Enregistrement rapide et enchaînement fluide.
- **Interprétation :** Optimisation du flux de travail pour la saisie en série.

---

### 7. Liste des Leçons / Matières

![Matières](https://raw.githubusercontent.com/kabangesylvain-ui/-django-online-course/main/images/Matières.png)

- **Explication :** Vue `Select lesson to change`.
- **Analyse :** `0 lessons`, recherche et bouton `ADD LESSON +`.
- **Description :** Gestion des leçons rattachées aux cours.
- **Résultat :** Structure hiérarchique fonctionnelle.
- **Interprétation :** Prête à recevoir le contenu pédagogique.

---

### 8. Ajouter une Leçon / Matière

![Ajouter une matière](https://raw.githubusercontent.com/kabangesylvain-ui/-django-online-course/main/images/Ajouter_matières.png)

- **Explication :** Formulaire `Add lesson`.
- **Analyse :** Sélecteur `Course`, `Title`, `Description`, `Order`, et inline `QUESTIONS`.
- **Description :** Création d'une leçon liée à un cours.
- **Résultat :** Le champ `Order` permet le séquencement.
- **Interprétation :** Modélisation efficace du parcours pédagogique.

---

### 9. Liste des Questions

![Questions](https://raw.githubusercontent.com/kabangesylvain-ui/-django-online-course/main/images/Question.png)

- **Explication :** Vue `Select question to change`.
- **Analyse :** Recherche et bouton `ADD QUESTION +`.
- **Description :** Banque de questions.
- **Résultat :** Accès rapide aux questions existantes.
- **Interprétation :** Catalogue d'examens évolutif.

---

### 10. Ajouter une Question QCM

![Ajouter une question](https://raw.githubusercontent.com/kabangesylvain-ui/-django-online-course/main/images/Ajouter_questions.png)

- **Explication :** Formulaire `Add question`.
- **Analyse :** Sélecteur `Lesson`, `Question text`, tableau `CHOIX` avec `Choice text`, `IS CORRECT`, `DELETE?`, et `+ Add another Choice`.
- **Description :** Création d'une question et de ses réponses en une seule transaction.
- **Résultat :** Le formateur coche directement la bonne réponse.
- **Interprétation :** Cœur du système QCM ; ergonomie élevée grâce aux inlines.

---

### 11. Soumissions / Évaluation

![Soumettre](https://raw.githubusercontent.com/kabangesylvain-ui/-django-online-course/main/images/Soumettre.png)

- **Explication :** Vue `Select submission to change`.
- **Analyse :** Panneau `FILTER` avec `Show counts`, `By submitted at` (Any date, Today, Past 7 days, This month, This year).
- **Description :** Suivi des tentatives des apprenants.
- **Résultat :** Horodatage et filtres temporels disponibles.
- **Interprétation :** Traçabilité complète ; analyse des performances par période.

---

### 12. Détail d'une Soumission

![Soumission](https://raw.githubusercontent.com/kabangesylvain-ui/-django-online-course/main/images/Soumission.png)

- **Explication :** Vue complémentaire des soumissions.
- **Analyse :** Consultation des résultats individuels.
- **Description :** Comparaison des choix avec `is_correct=True`.
- **Résultat :** Score et pourcentage calculés automatiquement.
- **Interprétation :** Notation automatisée, sans correction manuelle.

---

### 13. Vue Externe du Cours

![Cours extérieur](https://raw.githubusercontent.com/kabangesylvain-ui/-django-online-course/main/images/Cours_extérieur.png)

- **Explication :** Aperçu côté apprenant.
- **Analyse :** Rendu Bootstrap responsive.
- **Description :** Espace de consultation des cours.
- **Résultat :** Interface propre et lisible.
- **Interprétation :** Séparation claire entre back-office et espace apprenant.

---

## 🛠️ Stack Technique

| Catégorie | Technologies |
| :--- | :--- |
| **Backend** | Python 3, Django (MVT, ORM, Admin personnalisé) |
| **Frontend** | HTML5, CSS3, Bootstrap 5, JavaScript |
| **Base de données** | SQLite3 (dev) — PostgreSQL/MySQL possible en prod |
| **Sécurité** | Authentification Django, CSRF, Permissions |
| **Versioning** | Git, GitHub |
| **Environnement** | Visual Studio Code |

---

## 🚀 Installation et Lancement

### 1. Cloner le dépôt
```bash
git clone https://github.com/kabangesylvain-ui/-django-online-course.git
cd --django-online-course

2. Environnement virtuel
bash
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # macOS / Linux
3. Dépendances
bash
pip install django
4. Migrations & super-utilisateur
bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
5. Lancer le serveur
bash
python manage.py runserver
Admin : http://127.0.0.1:8000/admin/

Application : http://127.0.0.1:8000/

👨‍💻 Auteur
Kabange Sylvain

GitHub : @kabangesylvain-ui

Projet : OnlineCourse Django
