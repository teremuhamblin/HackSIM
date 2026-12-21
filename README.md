<!-- Creation du dépôt :
mkdir HackSIM && cd HackSIM && git init
# collez le README ci-dessous dans README.md
git add . && git commit -m "🚀 Initial commit"
gh repo create HackSIM --public --source=. --push
-->

<!-- Creation du dépôt :
mkdir HackSIM && cd HackSIM && git init
# collez le README ci-dessous dans README.md
git add . && git commit -m "🚀 Initial commit"
gh repo create HackSIM --public --source=. --push
-->

<div align="center">

# 📡 H A C K S I M 💀
![Security](https://img.shields.io/github/actions/workflow/status/teremuhamblin/HackSIM/security.yml?style=for-the-badge&label=SECURITY&logo=github&logoColor=black&color=FFD600&labelColor=FF8C00)

---
### `> SIM SECURITY AWARENESS PROJECT_`

**Comprendre. Détecter. Se protéger.**

![Status](https://img.shields.io/badge/STATUS-ACTIVE-FFD600?style=for-the-badge&logo=statuspage&logoColor=black)
![Type](https://img.shields.io/badge/TYPE-AWARENESS-FF8C00?style=for-the-badge&logo=databricks&logoColor=black)
![Focus](https://img.shields.io/badge/FOCUS-MOBILE%20SECURITY-FFC107?style=for-the-badge&logo=android&logoColor=black)
![License](https://img.shields.io/badge/LICENSE-MIT-FF6F00?style=for-the-badge&logo=opensourceinitiative&logoColor=black)
![Lang](https://img.shields.io/badge/LANG-FR-F9A825?style=for-the-badge&logo=googletranslate&logoColor=black)
![PRs](https://img.shields.io/badge/PRs-WELCOME-FFAB00?style=for-the-badge&logo=github&logoColor=black)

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
| 3 | [🔴 Les 5 techniques](#-les-5-techniques-dattaque) | SIM swap, clonage, SS7, Toolkit, PIN |
| 4 | [⚠️ Impact](#️-impact-potentiel) | Conséquences en chaîne |
| 5 | [🛡️ Protection](#️-comment-se-protéger) | Checklist défensive |
| 6 | [🚑 Réaction](#-que-faire-en-cas-dincident-) | Plan d'urgence |
| 7 | [🔬 Vision cyber](#-point-de-vue-cybersécurité) | Effet domino |
| 8 | [🗳️ Communauté](#️-question-pour-la-communauté) | Votez / débattez |
| 9 | [🤝 Contribuer](#-contribuer) | Règles du projet |
| 10 | [⚖️ Avertissement](#️-avertissement-légal) | Cadre éthique |

---

## 🚨 Introduction

> Vous vous réveillez : **AUCUN SERVICE**. Vous redémarrez : rien.
> Pendant ce temps, votre numéro est peut-être entre d'autres mains. 📱💀

Votre numéro de mobile est souvent relié à votre **email**, votre **banque**, vos **réseaux sociaux** et vos **systèmes de récupération de compte**.

---

## 🔥 Qu'est-ce que le piratage de carte SIM ?

Ensemble de techniques ciblant **les cartes SIM**, **l'infrastructure des réseaux mobiles** ou **la sécurité des comptes télécoms**, afin d'obtenir un accès non autorisé à l'identité ou aux communications d'un abonné.

---

## 🔴 Les 5 techniques d'attaque

| # | Technique | Principe (haut niveau) | Vecteur |
|---|-----------|------------------------|---------|
| 1️⃣ | **SIM Swapping** | Transfert du numéro vers une autre SIM via ingénierie sociale ou compte opérateur compromis | 🧑‍💼 Humain / opérateur |
| 2️⃣ | **SIM Cloning** | Tentative de duplication des identifiants d'authentification de la SIM | 💳 Carte |
| 3️⃣ | **Exploitation SS7** | Failles du protocole de signalisation pouvant exposer routage d'appels et SMS | 🌐 Réseau |
| 4️⃣ | **Attaques SIM Toolkit** | Vulnérabilités dans les implémentations du SIM Application Toolkit | 📲 Applicatif SIM |
| 5️⃣ | **Attaques sur le PIN SIM** | PIN faible ou processus de récupération de compte exploitable | 🔑 Authentification |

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

## 🛡️ Comment se protéger

- [x] 🔢 Activer le **code PIN de la carte SIM**
- [x] 🏢 Activer la protection anti-SIM-swap ou un **code de sécurité de compte** chez l'opérateur
- [x] 🔐 Préférer **applications d'authentification** ou **passkeys** au SMS
- [x] 🤐 Ne **jamais** partager OTP ni identifiants télécoms
- [x] ✉️ Sécuriser l'email avec une **MFA forte**
- [x] 📵 Perte de réseau inexpliquée → **contacter l'opérateur immédiatement**

---

## 🚑 Que faire en cas d'incident ?

1. 📞 Contacter l'opérateur depuis un autre appareil et faire bloquer/restaurer la ligne.
2. 🔑 Changer les mots de passe : email d'abord, puis banque et réseaux sociaux.
3. 🔐 Passer la MFA sur application ou clé de sécurité.
4. 🏦 Alerter la banque et surveiller les opérations.
5. 📝 Déposer plainte et signaler sur [cybermalveillance.gouv.fr](https://www.cybermalveillance.gouv.fr).

---

## 🔬 Point de vue cybersécurité

Un seul numéro compromis peut déclencher une **réaction en chaîne** dans toute votre vie numérique. Le SMS est un canal pratique, pas un facteur d'authentification fort.

---

## 🗳️ Question pour la communauté

> Quelle attaque représente la plus grande menace aujourd'hui ?

- 🅰️ SIM Swapping
- 🅱️ SIM Cloning
- 🅲 Exploitation SS7
- 🅳 Attaques SIM Toolkit

👉 Répondez dans les [Discussions](https://github.com/teremuhamblin/HackSIM/discussions) du dépôt.

---

## 📁 Structure initiale du dépôt

**v1.0.0**

```text
HackSIM/
├── README.md
├── .github/
│   ├── CONTRIBUTING.md
│   ├── SECURITY.md
├── docs/
│   ├── README.md
│   ├── attaques.md
│   ├── protection.md
│   └── incident-response.md
├── ROADMAP.md 
├── CHANGELOG.md 
├── LICENSE
├── .gitignore 
└── .gitattributes 
```

---

## 🤝 Contribuer

1. 🍴 Forkez le dépôt
2. 🌿 Créez une branche `feature/ma-contribution`
3. ✅ Contenu **défensif et pédagogique uniquement**, sans exploit ni procédure offensive
4. 📬 Ouvrez une Pull Request

---

## ⚖️ Avertissement légal

> ⚠️ **À des fins éducatives et de sensibilisation uniquement.**
> N'essayez jamais d'accéder sans autorisation à des cartes SIM, comptes télécoms ou réseaux mobiles. Ces actes sont illégaux.

---

<div align="center">

### 🔐 HackTraining | Apprendre. Explorer. Sécuriser.

![HackTraining](https://img.shields.io/badge/HackTraining-Learn.%20Explore.%20Secure.-FFD600?style=flat-square&labelColor=FF8C00)

`#HackTraining` `#CyberSecurity` `#SIMSwap` `#SS7` `#MobileSecurity` `#CyberAwareness`

</div>
