<div align="center">

# 📡 H A C K S I M 💀

### `> SIM SECURITY AWARENESS PROJECT`

**Comprendre. Détecter. Se protéger.**

![Version](https://img.shields.io/badge/VERSION-1.1.0-FFB300?style=for-the-badge&logo=semanticrelease&logoColor=red)
![Status](https://img.shields.io/badge/STATUS-ACTIVE-FFB300?style=for-the-badge&logo=statuspage&logoColor=red)
![Type](https://img.shields.io/badge/TYPE-AWARENESS-FFB300?style=for-the-badge&logo=databricks&logoColor=red)
![Focus](https://img.shields.io/badge/FOCUS-MOBILE%20SECURITY-FFB300?style=for-the-badge&logo=android&logoColor=red)
![License](https://img.shields.io/badge/LICENSE-MIT-FFB300?style=for-the-badge&logo=opensourceinitiative&logoColor=red)
![Lang](https://img.shields.io/badge/LANG-FR-FFB300?style=for-the-badge&logo=googletranslate&logoColor=red)
![PRs](https://img.shields.io/badge/PRs-WELCOME-FFB300?style=for-the-badge&logo=github&logoColor=red)

```text
╔══════════════════════════════════════════════════╗
║  ⚡ AUCUN SERVICE ?  Quelqu'un a peut-être      ║
║     pris le contrôle de votre numéro.           ║
╚══════════════════════════════════════════════════╝
```

</div>

---

## 🧭 Sommaire

| # | Section | Aperçu |
|---|---------|--------|
| 1 | [🚨 Introduction](#-introduction) | Pourquoi votre numéro est critique |
| 2 | [🔥 Définition](#-quest-ce-que-le-piratage-de-carte-sim-) | Périmètre des attaques SIM |
| 3 | [🔴 Techniques d'attaque](#-les-techniques-dattaque) | SIM/eSIM swap, clonage, SS7, Toolkit, PIN |
| 4 | [⚠️ Impact](#️-impact-potentiel) | Conséquences en chaîne |
| 5 | [🚩 Signaux d'alerte](#-signaux-dalerte) | Reconnaître une attaque en cours |
| 6 | [🛡️ Protection](#️-comment-se-protéger) | Checklist défensive |
| 7 | [🚑 Réaction](#-que-faire-en-cas-dincident-) | Plan d'urgence |
| 8 | [🔬 Vision cyber](#-point-de-vue-cybersécurité) | Effet domino |
| 9 | [📚 Documentation](#-documentation) | Guides détaillés dans `docs/` |
| 10 | [🗳️ Communauté](#️-question-pour-la-communauté) | Votez / débattez |
| 11 | [📁 Structure](#-structure-du-dépôt) | Arborescence v1.1.0 |
| 12 | [🤝 Contribuer](#-contribuer) | Règles du projet |
| 13 | [🗺️ Roadmap](#️-roadmap) | Versions à venir |
| 14 | [⚖️ Avertissement](#️-avertissement-légal) | Cadre éthique |

---

## 🚨 Introduction

> Vous vous réveillez : **AUCUN SERVICE**. Vous redémarrez : rien.
> Pendant ce temps, votre numéro est peut-être entre d'autres mains. 📱💀

Votre numéro de mobile est souvent relié à votre **email**, votre **banque**, vos **réseaux sociaux** et vos **systèmes de récupération de compte**.

En France, la Gendarmerie (dispositif AlerteCyberGend) a alerté en 2026 sur le **SIM swapping**, qui passe de plus en plus par l'**eSIM** et l'**espace client de l'opérateur**.

---

## 🔥 Qu'est-ce que le piratage de carte SIM ?

Ensemble de techniques ciblant **les cartes SIM (physiques ou eSIM)**, **l'infrastructure des réseaux mobiles** ou **la sécurité des comptes télécoms**, afin d'obtenir un accès non autorisé à l'identité ou aux communications d'un abonné.

---

## 🔴 Les techniques d'attaque

| # | Technique | Principe (haut niveau) | Vecteur |
|---|-----------|------------------------|---------|
| 1️⃣ | **SIM Swapping** | Transfert du numéro vers une autre SIM via ingénierie sociale auprès de l'opérateur | 🧑‍💼 Humain / opérateur |
| 2️⃣ | **eSIM Swapping** 🆕 | Activation d'une eSIM frauduleuse après compromission de l'espace client opérateur | 🖥️ Compte opérateur |
| 3️⃣ | **SIM Cloning** | Tentative de duplication des identifiants d'authentification de la SIM | 💳 Carte |
| 4️⃣ | **Exploitation SS7** | Failles du protocole de signalisation pouvant exposer routage d'appels et SMS | 🌐 Réseau |
| 5️⃣ | **Attaques SIM Toolkit** | Vulnérabilités dans les implémentations du SIM Application Toolkit | 📲 Applicatif SIM |
| 6️⃣ | **Attaques sur le PIN SIM** | PIN faible ou processus de récupération de compte exploitable | 🔑 Authentification |

> 📖 Détails (niveau défensif) : [`docs/attaques.md`](docs/attaques.md) et [`docs/esim.md`](docs/esim.md).

---

## ⚠️ Impact potentiel

- 📩 Interception des OTP par SMS
- 🔁 Abus de la récupération de compte
- 📸 Prise de contrôle des réseaux sociaux
- ✉️ Compromission de l'email
- 💸 Fraude financière
- 🪪 Vol d'identité

```mermaid
flowchart LR
    A[📱 Numéro compromis] --> B[📩 OTP SMS]
    B --> C[✉️ Email]
    C --> D[🏦 Banque]
    C --> E[📸 Réseaux sociaux]
    D --> F[💀 Vol d'identité]
    E --> F
```

---

## 🚩 Signaux d'alerte

- 📵 Perte soudaine de réseau, avec « Pas de réseau » ou « Appels d'urgence » affiché
- 📩 SMS ou email de l'opérateur annonçant une commande de SIM/eSIM que vous n'avez pas faite
- 🔑 Notification de changement de mot de passe de votre espace client opérateur
- 🔔 Codes de validation reçus sans action de votre part
- 🏦 Alertes bancaires ou connexions inhabituelles sur vos comptes

---

## 🛡️ Comment se protéger

- [x] 🔐 Remplacer le SMS par une **application d'authentification (TOTP)**, une **clé de sécurité** ou des **passkeys**
- [x] 🖥️ Protéger l'**espace client opérateur** : mot de passe **unique** et robuste, double authentification si proposée
- [x] 🏢 Activer la protection anti-SIM-swap ou un **code de sécurité de compte** si votre opérateur la propose
- [x] 🔢 Activer le **code PIN de la SIM** et changer le code par défaut (il protège contre le vol de la carte, pas contre une nouvelle SIM/eSIM émise par l'opérateur)
- [x] 🤐 Ne **jamais** communiquer un OTP, un identifiant télécom ou un **code RIO**
- [x] ✉️ Sécuriser l'email avec une **MFA forte**
- [x] 📵 Perte de réseau inexpliquée → **contacter l'opérateur immédiatement**
- [x] 🔧 Ne pas laisser sa SIM dans un téléphone confié à un réparateur

> 📖 Guide complet : [`docs/protection.md`](docs/protection.md)

---

## 🚑 Que faire en cas d'incident ?

1. 📞 Contacter l'opérateur **depuis un autre appareil**, via le numéro officiel, pour faire bloquer/restaurer la ligne.
2. 🏦 Alerter la banque : faire opposition et bloquer les opérations en cours.
3. 🔑 Changer les mots de passe : espace client opérateur et email d'abord, puis banque et réseaux sociaux.
4. 🔐 Passer la MFA sur application ou clé de sécurité.
5. 🗂️ Conserver les preuves : captures d'écran, SMS, emails, horaires.
6. 📝 Déposer plainte et signaler sur [cybermalveillance.gouv.fr](https://www.cybermalveillance.gouv.fr).

> 📖 Plan détaillé : [`docs/incident-response.md`](docs/incident-response.md)

---

## 🔬 Point de vue cybersécurité

Un seul numéro compromis peut déclencher une **réaction en chaîne** dans toute votre vie numérique. Le SMS est un canal pratique, pas un facteur d'authentification fort.

---

## 📚 Documentation

| Document | Contenu |
|----------|---------|
| [`docs/README.md`](docs/README.md) | Index de la documentation |
| [`docs/attaques.md`](docs/attaques.md) | Techniques d'attaque, niveau défensif |
| [`docs/esim.md`](docs/esim.md) 🆕 | eSIM swapping : fonctionnement et signaux d'alerte |
| [`docs/protection.md`](docs/protection.md) | Mesures de protection détaillées |
| [`docs/incident-response.md`](docs/incident-response.md) | Réaction en cas d'incident |
| [`docs/operateurs.md`](docs/operateurs.md) 🆕 | Protections disponibles par opérateur |
| [`docs/glossaire.md`](docs/glossaire.md) 🆕 | SIM, eSIM, OTP, TOTP, SS7, RIO… |
| [`docs/ressources-fr.md`](docs/ressources-fr.md) 🆕 | Contacts et ressources officielles en France |
| [`docs/STRUCTURE.md`](docs/STRUCTURE.md) | Organisation du dépôt |

---

## 🗳️ Question pour la communauté

> Quelle attaque représente la plus grande menace aujourd'hui ?

- 🅰️ SIM / eSIM Swapping
- 🅱️ SIM Cloning
- 🅲 Exploitation SS7
- 🅳 Attaques SIM Toolkit
- 🅴 Compromission de l'espace client opérateur

👉 Répondez dans les [Discussions](https://github.com/teremuhamblin/HackSIM/discussions) du dépôt.

---

## 📁 Structure du dépôt

**v1.1.0**

```text
HackSIM/
├── README.md
├── ROADMAP.md
├── CHANGELOG.md
├── LICENSE
├── lychee.toml
├── .gitignore
├── .gitattributes
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── 01-correction.yml
│   │   ├── 02-proposition.yml
│   │   ├── 03-signalement-contenu.yml
│   │   └── config.yml
│   ├── workflows/
│   │   └── security.yml
│   ├── CODEOWNERS
│   ├── CODE_OF_CONDUCT.md
│   ├── CONTRIBUTING.md
│   ├── FUNDING.yml
│   ├── PULL_REQUEST_TEMPLATE.md
│   ├── SECURITY.md
│   └── dependabot.yml
└── docs/
    ├── README.md
    ├── STRUCTURE.md
    ├── attaques.md
    ├── esim.md              🆕
    ├── protection.md
    ├── incident-response.md
    ├── operateurs.md        🆕
    ├── glossaire.md         🆕
    └── ressources-fr.md     🆕
```

---

## 🤝 Contribuer

1. 🍴 Forkez le dépôt
2. 🌿 Créez une branche `feature/ma-contribution`
3. ✅ Contenu **défensif et pédagogique uniquement**, sans exploit ni procédure offensive
4. 🔗 Citez vos **sources** et leur **date** pour toute information chiffrée ou susceptible d'évoluer
5. 📬 Ouvrez une Pull Request avec le [template fourni](.github/PULL_REQUEST_TEMPLATE.md)

Voir aussi : [`CONTRIBUTING.md`](.github/CONTRIBUTING.md) · [`CODE_OF_CONDUCT.md`](.github/CODE_OF_CONDUCT.md) · [`SECURITY.md`](.github/SECURITY.md)

---

## 🗺️ Roadmap

Les prochaines versions sont détaillées dans [`ROADMAP.md`](ROADMAP.md). L'historique des changements est dans [`CHANGELOG.md`](CHANGELOG.md).

---

## ⚖️ Avertissement légal

> ⚠️ **À des fins éducatives et de sensibilisation uniquement.**
> N'essayez jamais d'accéder sans autorisation à des cartes SIM, comptes télécoms ou réseaux mobiles. Ces actes sont illégaux.

---

<div align="center">

### 🔐 HackTraining | Apprendre. Explorer. Sécuriser.

![HackTraining](https://img.shields.io/badge/HackTraining-Learn.%20Explore.%20Secure.-FFD600?style=flat-square&labelColor=FF8C00)

`#HackTraining` `#CyberSecurity` `#SIMSwap` `#eSIM` `#SS7` `#MobileSecurity` `#CyberAwareness`

</div>
