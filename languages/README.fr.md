# 🇫🇷 claudegravity-commands

Un plugin Antigravity avancé et multiplateforme qui fournit des commandes essentielles pour la configuration d'espaces de travail, des outils de diagnostic, la synchronisation de la mémoire à long terme dans Obsidian et des analyses de flux de développement.

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Python](https://img.shields.io/badge/-Python-3776AB?logo=python&logoColor=white)
![Markdown](https://img.shields.io/badge/-Markdown-000000?logo=markdown&logoColor=white)
![OS](https://img.shields.io/badge/OS-Linux%20%7C%20macOS%20%7C%20Windows-indigo)
![Platform](https://img.shields.io/badge/Platform-Antigravity%20CLI-success)

---

<div align="center">

**Language / Idioma / Langue / Língua / Lingua**

🇺🇸/🇬🇧 [English](../README.md) | 🇨🇷 [Español](README.es.md) | 🇫🇷 [**Français**](README.fr.md) | 🇵🇹/🇧🇷 [Português](README.pt.md) | 🇮🇹 [Italiano](README.it.md)

</div>

---

> [!NOTE]
> Ce dépôt est entièrement multiplateforme et modulaire. Il s'intègre de manière transparente dans votre système Antigravity CLI, offrant des commandes personnalisées pour automatiser les décisions techniques, les audits locaux et le suivi des invites.

---

## 💻 Commandes Slash Disponibles

Une fois installé, tapez `/` dans la CLI Antigravity pour voir les commandes suivantes dans la liste d'autocomplétion :

| Commande | Catégorie | Objectif | Action Principale |
|:---|:---|:---|:---|
| `/init` | 🛠️ Configuration | Initialiseur de Règles | Analyse le projet et génère un fichier `GEMINI.md` de directives locales. |
| `/doctor` | 🩺 Diagnostics | Diagnostic Système | Vérifie l'API, les dossiers de confiance, les formats de config et les outils requis. |
| `/memory`| 🧠 Mémoire | Sync Obsidian Wiki | Connecte votre coffre et synchronise vos notes de projet (prend en charge `ingest`, `query`, `lint`). |
| `/compact` | ⚡ Contexte | Compacteur de Logs | Résume l'historique de chat actif, l'exporte vers Obsidian et nettoie le contexte. |
| `/insights` | 📊 Analyses | Tableau de Bord | Génère un rapport HTML interactif avec graphiques SVG et audit des commandes. |

---

## 🚀 Installation & Validation

Pour installer le plugin de manière globale sur votre système local Antigravity :

### 1. Enregistrer le Plugin
Clonez le dépôt localement, ouvrez votre terminal dans le répertoire racine et exécutez :
```bash
agy plugin install .
```

### 2. Vérifier les Compétences
Confirmez que les 5 commandes slash sont correctement chargées :
```bash
agy plugin list
```

### 3. Valider l'Intégrité
Vérifiez la structure et les schémas de configuration du plugin en exécutant :
```bash
agy plugin validate .
```

---

## 🛠️ Spécifications des Commandes et Paramètres

### 📂 `/memory <action> [parameter]`
Gère et ingère de la documentation dans votre coffre Obsidian basée sur le modèle LLM-Wiki de Karpathy. Si aucun coffre n'est configuré, il vous demandera son chemin d'accès.
* **Ingest** (`/memory ingest`) : Scanne les fichiers bruts dans `raw/`, crée des ébauches wiki dans `wiki/` et met à jour l'index.
* **Query** (`/memory query "terme"`) : Effectue des recherches rapides par mot-clé dans toutes vos pages wiki.
* **Lint** (`/memory lint`) : Vérifie les liens brisés et les pages orphelines, offrant des corrections automatiques.

### 📊 `/insights [scope] [timeframe]`
Génère des statistiques d'utilisation des outils et ouvre un tableau de bord interactif dans votre navigateur.
* **Scope** : `workspace` (défaut, filtre uniquement le projet actuel) ou `global` (regroupe tous les espaces de travail).
* **Timeframe** : `all` (défaut, analyse tout l'historique) ou `month` (limite aux 30 derniers jours).

### ⚡ `/compact [nom_de_session]`
Extrait le contenu de la conversation actuelle, l'écrit dans `raw/Sessions/` dans votre coffre Obsidian et lance une ingestion silencieuse.
1. Exécutez `/compact base-de-donnees`.
2. Une fois terminé, effacez la terminal avec `/clear`.
3. Au début de la nouvelle session, l'agent lira la page de session dans Obsidian pour restaurer l'état.

---

## 🤖 Initialisation du Contexte pour les Assistants IA

Si vous êtes un assistant IA travaillant dans un espace de travail contenant ce dépôt :
1. Exécutez `agy plugin install .` pour enregistrer toutes les compétences.
2. Lisez les règles dans [GEMINI.md](GEMINI.md) pour vous aligner avec les directives de ce projet.

---

## 📄 Licence

Ce projet est sous licence MIT.
