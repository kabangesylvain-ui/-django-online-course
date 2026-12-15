🎓 OnlineCourse - Plateforme de Gestion de Cours en Ligne (Django)
Solution complète d'e-learning permettant aux administrateurs de créer des cursus, des leçons et des examens à choix multiples (QCM), avec correction automatique et suivi des soumissions.

https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white
https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white
https://img.shields.io/badge/Bootstrap_5-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white
https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white
https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white
https://img.shields.io/badge/VS_Code-007ACC?style=for-the-badge&logo=visual-studio-code&logoColor=white

🔗 Dépôt GitHub : kabangesylvain-ui/-django-online-course

📑 Table des Matières
🎯 Objectifs du Projet

📖 Description du Projet

✨ Avantages & Points Forts

🏗️ Architecture Technique & Modèle de Données

📸 Galerie & Analyse Détaillée des Interfaces

Administration & Authentification

Gestion des Cours & Leçons

Gestion des Questions (QCM)

Évaluation & Soumissions

Interface Utilisateur / Connexion

🛠️ Stack Technique

🚀 Installation et Lancement

🎯 Objectifs du Projet
Ce projet a été conçu pour répondre à un besoin concret : digitaliser le processus de formation et d'évaluation.

Offrir aux formateurs un back-office intuitif pour structurer des cours (Matières > Cours > Leçons > Questions).

Automatiser la notation des apprenants grâce à un moteur d'évaluation QCM intégré.

Assurer une traçabilité complète des soumissions (dates, scores, pourcentages).

Sécuriser l'accès aux fonctionnalités selon le rôle de l'utilisateur (Groupes & Permissions Django).

📖 Description du Projet
OnlineCourse est une application web développée avec Django et stylisée avec Bootstrap 5. Elle s'appuie sur l'interface d'administration Django personnalisée (avec le thème Django Jazzmin / personnalisation CSS) pour offrir une expérience d'administration moderne.

Le système gère une hiérarchie pédagogique complète :

Matières / Cours : Création des modules principaux.

Leçons : Découpage du cours en chapitres ordonnés (Order).

Questions & Choix : Ajout de questions avec plusieurs propositions et identification de la réponse correcte (is_correct).

Soumissions : Enregistrement des tentatives des étudiants, calcul automatique du score et affichage du résultat.

✨ Avantages & Points Forts
Fonctionnalité	Bénéfice Recruteur / Utilisateur
Back-office sur-mesure	Gestion complète en quelques clics sans toucher au code.
Inlines dynamiques	Ajout de plusieurs choix (réponses) directement depuis la page de création d'une question.
Moteur d'évaluation auto	Calcul instantané du score et du pourcentage de réussite lors de la soumission.
Gestion des rôles	Attribution fine des permissions via les groupes Django.
UI Responsive	Compatible mobile, tablette et desktop grâce à Bootstrap 5.
Architecture MVC (MVT)	Code maintenable, modulaire et évolutif.
🏗️ Architecture Technique & Modèle de Données
L'application suit l'architecture MVT (Model-View-Template) de Django.

text
📁 -django-online-course/
├── 📁 cours_en_ligne/          # Configuration principale Django (settings, urls, wsgi)
├── 📁 cours/                   # Application métier (Models, Views, Forms, Admin)
│   ├── models.py               # Modèles : Course, Lesson, Question, Choice, Submission
│   ├── admin.py                # Personnalisation du back-office
│   └── views.py                # Logique de soumission et calcul de score
├── 📁 images/                  # Captures d'écran pour la documentation
├── 📁 templates/               # Templates HTML + Bootstrap 5
├── 📄 manage.py                # Point d'entrée CLI Django
└── 📄 requirements.txt         # Dépendances Python
🗂️ Modèle de Données (Entités principales)
Course : name, description (Conteneur racine d'un cours).

Lesson : course (FK), title, description, order (Rattachée à un cours).

Question : lesson (FK), text (Rattachée à une leçon).

Choice : question (FK), choice_text, is_correct (Boolean) (Réponses possibles).

Submission : user, question/lesson, score, submitted_at (Résultat de l'apprenant).

📸 Galerie & Analyse Détaillée des Interfaces
Chaque capture ci-dessous est analysée pour démontrer la valeur fonctionnelle et technique du projet.

1. Administration & Gestion des Accès
🖥️ Tableau de bord principal
https://raw.githubusercontent.com/kabangesylvain-ui/-django-online-course/main/images/Administration.png

Description : Vue d'ensemble du back-office Django personnalisé aux couleurs du projet ("Administration Django"). On y retrouve les sections Authentification et Autorisation (Groupes, Utilisateurs) et Cours (Cours, Leçons, Questions, Soumissions).

Analyse : L'interface centralise tous les modules métier. Les actions rapides (+ Ajouter, Changement) permettent une gestion CRUD immédiate.

Résultat / Interprétation : Preuve d'une configuration avancée de admin.py et d'une séparation claire entre les données utilisateurs et le contenu pédagogique.

👥 Gestion des Groupes (Permissions)
https://raw.githubusercontent.com/kabangesylvain-ui/-django-online-course/main/images/Groupes.png

Description : Liste des groupes d'utilisateurs (état vide "0 groups" à l'initialisation).

Analyse : Utilisation native du système d'authentification et de permissions de Django pour préparer le contrôle d'accès basé sur les rôles (RBAC).

Résultat / Interprétation : Base saine pour distinguer les futurs profils Étudiants, Enseignants et Administrateurs.

➕ Création d'un Groupe & Attribution des Permissions
https://raw.githubusercontent.com/kabangesylvain-ui/-django-online-course/main/images/Ajouter.png

Description : Formulaire "Add group" avec double sélecteur (Available permissions / Chosen permissions) et filtre de recherche.

Analyse : L'administrateur peut cocher finement les droits (Can add log entry, Can change group, etc.) et les transférer via les flèches.

Résultat / Interprétation : Sécurité granulaire ; aucune action critique n'est accessible sans permission explicite.

🔐 Page d'Authentification / Accès Admin
https://raw.githubusercontent.com/kabangesylvain-ui/-django-online-course/main/images/Connexion.png

Description : Écran d'accueil de l'administration restreint à la section Authentication and Authorization.

Analyse : Vue filtrée selon les droits de l'utilisateur connecté (WELCOME, ADMIN).

Résultat / Interprétation : Isolation correcte des vues selon le profil connecté.

2. Gestion des Cours & Leçons
➕ Création d'un Cours
https://raw.githubusercontent.com/kabangesylvain-ui/-django-online-course/main/images/Ajouter_cours.png

Description : Formulaire "Add course" comprenant les champs Name et Description (zone de texte).

Analyse : Interface épurée avec barre latérale de navigation rapide permettant de basculer vers Lessons, Questions ou Submissions. Boutons de sauvegarde multiples (SAVE, Save and add another, Save and continue editing).

Résultat / Interprétation : Optimisation du flux de travail pour les formateurs qui saisissent plusieurs cours à la suite.

📚 Liste des Leçons (Matières)
https://raw.githubusercontent.com/kabangesylvain-ui/-django-online-course/main/images/Mati%C3%A8res.png

Description : Vue "Select lesson to change" affichant 0 leçons au départ, avec barre de recherche et bouton ADD LESSON +.

Analyse : Le terme "Matières" dans l'onglet correspond à la gestion des leçons rattachées aux cours.

Résultat / Interprétation : Structure hiérarchique fonctionnelle prête à recevoir le contenu.

➕ Création d'une Leçon (Matière)
https://raw.githubusercontent.com/kabangesylvain-ui/-django-online-course/main/images/Ajouter_mati%C3%A8res.png

Description : Formulaire "Add lesson" avec sélecteur Course (FK), Title, Description, Order (entier) et une section inline QUESTIONS en bas.

Analyse : La relation clé étrangère vers Course est illustrée par les icônes d'édition/ajout rapide à côté du menu déroulant. Le champ Order permet de trier les leçons.

Résultat / Interprétation : Modélisation efficace du séquencement pédagogique ; l'inline permet même d'entrevoir l'ajout de questions directement liées.

3. Gestion des Questions (QCM)
❓ Liste des Questions
https://raw.githubusercontent.com/kabangesylvain-ui/-django-online-course/main/images/Question.png

Description : Interface "Select question to change" avec recherche et bouton ADD QUESTION +.

Analyse : Accès rapide à la banque de questions.

Résultat / Interprétation : Permet une gestion évolutive du catalogue d'examens.

➕ Création d'une Question avec Choix Multiples
https://raw.githubusercontent.com/kabangesylvain-ui/-django-online-course/main/images/Ajouter_questions.png

Description : Formulaire "Add question" : sélecteur Lesson, champ Question text, et tableau inline CHOIX avec 3 lignes contenant Choice text, case à cocher IS CORRECT, et bouton supprimer. Lien + Add another Choice.

Analyse : C'est le cœur du système QCM. L'utilisation d'un TabularInline (ou équivalent) dans Django Admin permet de créer la question et toutes ses réponses en une seule transaction.

Résultat / Interprétation : Haute ergonomie ; le formateur coche directement la ou les bonnes réponses (is_correct) sans gérer manuellement les IDs.

4. Évaluation & Soumissions
📝 Liste et Suivi des Soumissions
https://raw.githubusercontent.com/kabangesylvain-ui/-django-online-course/main/images/Soumettre.png

Description : Vue "Select submission to change" avec panneau latéral FILTER (Show counts, By submitted at : Any date, Today, Past 7 days, etc.).

Analyse : Le système enregistre chaque tentative de l'apprenant avec un horodatage (submitted_at). Les filtres temporels permettent de suivre l'activité récente.

Résultat / Interprétation : Traçabilité complète des résultats ; l'administrateur peut analyser les performances par période.

📊 Détail / Validation d'une Soumission
(Note : Le fichier Soumission.png complète la vue Soumettre.png)
https://raw.githubusercontent.com/kabangesylvain-ui/-django-online-course/main/images/Soumission.png

Description : Vue complémentaire des soumissions permettant de consulter les résultats individuels.

Analyse : Après validation, le backend compare les choix sélectionnés avec is_correct=True et calcule le pourcentage.

Résultat / Interprétation : Automatisation complète de la notation, supprimant le besoin de correction manuelle.

5. Interface Utilisateur / Connexion
🌐 Vue Externe du Cours
https://raw.githubusercontent.com/kabangesylvain-ui/-django-online-course/main/images/Cours_ext%C3%A9rieur.png

Description : Aperçu de l'interface côté apprenant / vue publique du cours.

Analyse : Utilisation des templates Bootstrap pour un rendu propre et responsive.

Résultat / Interprétation : Séparation claire entre le back-office d'administration et l'espace de consultation/évaluation.

🛠️ Stack Technique
Catégorie	Technologies
Backend	Python 3.x, Django (MVT, ORM, Admin personnalisé)
Frontend	HTML5, CSS3, Bootstrap 5, JavaScript
Base de données	SQLite3 (développement) — compatible PostgreSQL/MySQL en production
Sécurité	Authentification Django, CSRF, Hachage des mots de passe, Permissions
Versioning	Git, GitHub
Environnement	Visual Studio Code
🚀 Installation et Lancement
1. Cloner le dépôt
bash
git clone https://github.com/kabangesylvain-ui/-django-online-course.git
cd --django-online-course
2. Créer et activer un environnement virtuel
bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
3. Installer les dépendances
bash
pip install django
# ou si un fichier requirements.txt est présent :
pip install -r requirements.txt
4. Appliquer les migrations et créer un super-utilisateur
bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
5. Lancer le serveur de développement
bash
python manage.py runserver
Accédez ensuite à :

Back-office Admin : http://127.0.0.1:8000/admin/

Application : http://127.0.0.1:8000/

👨‍💻 Auteur
Kabange Sylvain

GitHub : @kabangesylvain-ui

Projet : OnlineCourse Django

Développé avec passion pour l'apprentissage en ligne. 🚀
