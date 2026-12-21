<div align="center">

# 🗂️ STRUCTURE DU DÉPÔT

![Docs](https://img.shields.io/badge/DOCS-STRUCTURE-FFD600?style=for-the-badge&logo=readthedocs&logoColor=black)
![Repo](https://img.shields.io/badge/REPO-HACKSIM-FF8C00?style=for-the-badge&logo=github&logoColor=black)

`> Cartographie du projet HackSIM_`

</div>

---

## 🧭 Sommaire

1. [🌳 Arborescence](#-arborescence)
2. [📖 Rôle des fichiers](#-rôle-des-fichiers)
3. [🔗 Alignement avec le README](#-alignement-avec-le-readme)
4. [🔄 Flux de contribution](#-flux-de-contribution)
5. [🛡️ Chaîne de sécurité](#️-chaîne-de-sécurité)
6. [🧱 Conventions](#-conventions)

---

## 🌳 Arborescence

```text
HackSIM/
├── 📄 README.md                      # Vitrine principale du projet
├── ⚖️ LICENSE                        # Licence MIT
├── 📁 docs/
│   └── 🗂️ structure.md               # Ce document
└── 📁 .github/
    ├── 💛 FUNDING.yml                # Bouton Sponsor
    ├── 👥 CODEOWNERS                 # Propriétaires et revues obligatoires
    ├── 🧬 CODE_OF_CONDUCT.md         # Règles de la communauté
    ├── 🤝 CONTRIBUTING.md            # Guide de contribution
    ├── 🔐 SECURITY.md                # Politique de sécurité
    ├── 📬 PULL_REQUEST_TEMPLATE.md   # Modèle de pull request
    ├── 🤖 dependabot.yml             # Mises à jour des actions
    ├── 📁 ISSUE_TEMPLATE/
    │   ├── ⚙️ config.yml             # Sélecteur d'issues
    │   ├── 🛠️ 01-correction.yml      # Correction de contenu
    │   ├── ✨ 02-proposition.yml     # Proposition de contenu
    │   └── 🚩 03-signalement-contenu.yml  # Signalement non conforme
    └── 📁 workflows/
        └── 🔐 security.yml           # Pipeline de sécurité
```

> 💡 Le README prévoit aussi `docs/attaques.md`, `docs/protection.md` et `docs/incident-response.md`. Ils sont à créer au fil du projet.

---

## 📖 Rôle des fichiers

### 🏠 Racine

| Fichier | Rôle | Statut |
|---------|------|--------|
| `README.md` | Présentation, sommaire, 5 techniques, protection, réaction | ✅ |
| `LICENSE` | Licence MIT, alignée sur le badge du README | ✅ |

### 📚 `docs/`

| Fichier | Rôle | Statut |
|---------|------|--------|
| `structure.md` | Cartographie du dépôt | ✅ |
| `attaques.md` | Détail pédagogique des 5 techniques (haut niveau) | 🕓 prévu |
| `protection.md` | Guides de protection (PIN SIM, code opérateur, passkeys, MFA) | 🕓 prévu |
| `incident-response.md` | Plan d'urgence en cas de SIM swap | 🕓 prévu |

### 🛡️ `.github/` · Gouvernance

| Fichier | Rôle |
|---------|------|
| `CODEOWNERS` | Désigne `@teremuhamblin` comme relecteur par défaut |
| `CODE_OF_CONDUCT.md` | Comportements attendus, éthique cyber, sanctions |
| `CONTRIBUTING.md` | Contenus acceptés et refusés, processus, conventions de commit |
| `SECURITY.md` | Signalement privé, délais, divulgation coordonnée |
| `FUNDING.yml` | Lien de soutien via GitHub Sponsors |

### 🎫 `.github/ISSUE_TEMPLATE/`

| Fichier | Usage |
|---------|-------|
| `config.yml` | Désactive les issues vides et redirige vers signalement privé, Discussions et aide aux victimes |
| `01-correction.yml` | Faute, lien cassé, information obsolète |
| `02-proposition.yml` | Nouvelle section ou ressource défensive |
| `03-signalement-contenu.yml` | Contenu offensif, lien suspect, violation du code de conduite |

### ⚙️ `.github/` · Automatisation

| Fichier | Rôle |
|---------|------|
| `workflows/security.yml` | Gitleaks, CodeQL (`actions`), vérification des liens ; chaque lundi et à chaque PR |
| `dependabot.yml` | Mises à jour hebdomadaires des actions, groupées, avec délai de 3 jours |
| `PULL_REQUEST_TEMPLATE.md` | Checklist défensive avant fusion |

---

## 🔗 Alignement avec le README

| Section du README | Fichiers associés |
|-------------------|-------------------|
| 🚨 Introduction et 🔥 Définition | `README.md` |
| 🔴 Les 5 techniques | `docs/attaques.md` |
| 🛡️ Protection | `docs/protection.md` |
| 🚑 Réaction à incident | `docs/incident-response.md`, `.github/SECURITY.md` |
| 🗳️ Communauté | Discussions, `ISSUE_TEMPLATE/config.yml` |
| 🤝 Contribuer | `CONTRIBUTING.md`, `PULL_REQUEST_TEMPLATE.md`, `ISSUE_TEMPLATE/` |
| ⚖️ Avertissement légal | `CODE_OF_CONDUCT.md`, `LICENSE` |

---

## 🔄 Flux de contribution

```mermaid
flowchart LR
    A[💡 Idée ou erreur] --> B{🎫 Issue}
    B -->|01| C[🛠️ Correction]
    B -->|02| D[✨ Proposition]
    B -->|03| E[🚩 Signalement]
    C --> F[🍴 Fork + branche]
    D --> F
    F --> G[📬 Pull Request]
    G --> H[🔐 security.yml]
    H --> I[👥 Revue CODEOWNERS]
    I --> J[✅ Fusion sur main]
    E --> K[🧑‍⚖️ Modération]
```

---

## 🛡️ Chaîne de sécurité

```mermaid
flowchart TB
    P[📬 Push / PR / Lundi 06:00 UTC] --> S1[🕵️ Gitleaks<br/>secrets]
    P --> S2[🧬 CodeQL<br/>workflows]
    P --> S3[🔗 Lychee<br/>liens]
    D[🤖 Dependabot<br/>lundi 07:00 Paris] --> PR[📦 PR groupée des actions]
    PR --> P
    S1 --> G{🚦 Contrôles requis}
    S2 --> G
    S3 --> G
    G -->|✅| M[🔀 Fusion main]
    G -->|❌| X[⛔ Blocage]
```

---

## 🧱 Conventions

| Élément | Règle |
|---------|-------|
| 🌿 Branches | `feature/…`, `fix/…`, `docs/…` |
| 💬 Commits | `✨ feat:`, `🐛 fix:`, `📚 docs:`, `🛡️ security:` |
| 🎨 Style | Badges jaune `#FFD600` et orange `#FF8C00`, emojis sobres |
| 🌍 Langue | Français, anglais accepté dans `docs/en/` |
| ⚖️ Périmètre | Contenu défensif et pédagogique uniquement |

---

<div align="center">

🔐 **HackTraining | Apprendre. Explorer. Sécuriser.**

</div>
