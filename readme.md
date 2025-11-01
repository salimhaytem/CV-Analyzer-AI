# 🤖 CV Analyzer AI — Outil d'analyse intelligente de CV

CV Analyzer AI est une application Python qui exploite la puissance de l’intelligence artificielle pour **analyser automatiquement le contenu d’un CV** et fournir un **rapport complet d’évaluation professionnelle**.  
Elle permet d’aider les candidats à **comprendre leurs points forts, leurs points faibles** et à **améliorer leur profil** selon le poste qu’ils souhaitent décrocher.

---

## 🎯 Objectif du projet

L’objectif de ce projet est de créer un **assistant IA pour les candidats**, capable de :
- Lire automatiquement un CV (au format PDF),
- Comprendre le contenu et les compétences du candidat,
- Générer une **évaluation détaillée** et une **note sur 20**,
- Calculer la **compatibilité** du profil avec un poste donné,
- Donner des **recommandations précises** pour améliorer le CV.

Ce projet peut servir :
- Aux **étudiants** souhaitant préparer leurs candidatures,
- Aux **recruteurs** cherchant un outil d’évaluation rapide,
- Aux **développeurs IA** comme base de projet OpenAI pratique.

---

## 🧠 Fonctionnalités principales

### 🔍 Lecture et extraction du CV
- Lecture automatique d’un fichier PDF (via `pdfplumber`)
- Nettoyage du texte et traitement du contenu

### 💬 Interaction avec l’utilisateur
- L’utilisateur entre le chemin du CV (ex: `data/cv.pdf`)
- L’utilisateur choisit le poste qu’il vise (ex: “Data Analyst”, “Développeur Java”, “Chef de projet”)

### 🤖 Analyse IA
L’IA (modèle GPT d’OpenAI) produit :
- Une **note globale sur 20**
- Un **rapport structuré** avec :
  - Forces du profil
  - Faiblesses détectées
  - Recommandations personnalisées
- Un **score de compatibilité en %** avec le poste ciblé

### 🧾 Génération de rapport
- Le rapport est automatiquement enregistré dans `reports/rapport.txt`
- Chaque exécution crée un nouveau rapport basé sur les entrées de l’utilisateur



### Technologies utilisées

Langage : Python 3.10+

IA : OpenAI GPT

Librairies principales : pdfplumber, openai, dotenv

Environnement : Terminal / Visual Studio Code

Format de sortie : Rapport texte (.txt)


🧑‍💻 Auteur

👤 Salim Haytem
📍 Casablanca, Maroc
🎓 Étudiant ingénieur en développement (EMSI)
💼 Passionné d’IA, de Data et de Développement web
📧 salimhaytem.11@gmail.com