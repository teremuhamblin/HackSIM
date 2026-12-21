<div align="center">

# 🔴 LES 5 TECHNIQUES D'ATTAQUE SIM

![Level](https://img.shields.io/badge/NIVEAU-HAUT%20NIVEAU-FFD600?style=for-the-badge&logoColor=black)
![Mode](https://img.shields.io/badge/MODE-PEDAGOGIQUE-FF8C00?style=for-the-badge&logoColor=black)

</div>

> ⚠️ Ce document explique **ce que sont** ces attaques pour mieux s'en protéger. Il ne contient **aucune procédure, aucun outil, aucun exploit**.

---

## 🧭 Sommaire

1. [🧠 Vue d'ensemble](#-vue-densemble)
2. [1️⃣ SIM Swapping](#1️⃣-sim-swapping)
3. [2️⃣ SIM Cloning](#2️⃣-sim-cloning)
4. [3️⃣ Exploitation SS7](#3️⃣-exploitation-ss7)
5. [4️⃣ SIM Toolkit](#4️⃣-sim-toolkit)
6. [5️⃣ PIN SIM](#5️⃣-pin-sim)
7. [📊 Comparatif](#-comparatif)

---

## 🧠 Vue d'ensemble

Le piratage de SIM regroupe des techniques qui visent **la carte**, **l'infrastructure mobile** ou **la sécurité du compte télécom**, pour accéder à l'identité ou aux communications d'un abonné.

```mermaid
flowchart TB
    S[📱 Identité mobile] --> H[🧑‍💼 Facteur humain]
    S --> C[💳 Carte SIM]
    S --> R[🌐 Réseau]
    H --> A1[1️⃣ SIM Swapping]
    C --> A2[2️⃣ SIM Cloning]
    C --> A4[4️⃣ SIM Toolkit]
    C --> A5[5️⃣ PIN SIM]
    R --> A3[3️⃣ SS7]
```

---

## 1️⃣ SIM Swapping

- 🎯 **Principe** : le numéro est transféré vers une autre SIM, par ingénierie sociale ou via un compte opérateur compromis.
- 🧑‍💼 **Vecteur** : humain et organisationnel, pas technique.
- 🔍 **Signaux** : perte soudaine de réseau, SMS de l'opérateur non sollicités, alertes de connexion inattendues.
- 🛡️ **Défense** : code de sécurité opérateur, authentification hors SMS, vigilance sur les données personnelles diffusées.
- 💡 La CNIL décrit le mécanisme comme une usurpation d'identité auprès de l'opérateur, souvent à partir de données volées auparavant : [cnil.fr](https://cnil.fr/fr/fuite-de-donnees-sur-internet-et-vol-de-votre-iban-comment-vous-proteger-si-vous-etes-concerne).

## 2️⃣ SIM Cloning

- 🎯 **Principe** : tentative de dupliquer les identifiants d'authentification d'une SIM pour se faire passer pour l'abonné.
- 💳 **Vecteur** : la carte elle-même, ce qui suppose un accès physique ou des faiblesses de conception.
- 📉 **Risque réel** : variable selon la génération de la carte et du réseau ; les cartes modernes sont mieux protégées.
- 🛡️ **Défense** : remplacer les très anciennes SIM, ne jamais prêter sa carte, signaler toute perte.

## 3️⃣ Exploitation SS7

- 🎯 **Principe** : SS7 est un protocole de signalisation entre opérateurs. Des failles ou un accès abusif au réseau peuvent exposer des informations de routage d'appels et de SMS.
- 🌐 **Vecteur** : le réseau télécom, hors de portée de l'abonné.
- 🧱 **Conséquence** : le SMS ne garantit pas la confidentialité d'un code à usage unique.
- 🛡️ **Défense** : ne pas dépendre du SMS pour les comptes sensibles. Le NIST déconseille le SMS comme second facteur depuis 2016.

## 4️⃣ SIM Toolkit

- 🎯 **Principe** : le SIM Application Toolkit permet à la carte d'exécuter de petites applications. Des implémentations vulnérables peuvent créer des risques.
- 📲 **Vecteur** : couche applicative de la carte, déclenchée par des messages spécifiques.
- 🛡️ **Défense** : appareils et cartes à jour, opérateur sérieux, et signaler tout comportement inhabituel (menus SIM inattendus, SMS étranges).

## 5️⃣ PIN SIM

- 🎯 **Principe** : exploiter un PIN faible, ou les processus de récupération de compte (PIN, PUK, support client).
- 🔑 **Vecteur** : authentification.
- 🛡️ **Défense** : PIN SIM actif et non trivial, PUK conservé hors du téléphone, authentification renforcée chez l'opérateur.

---

## 📊 Comparatif

| Technique | Vecteur | Accès requis | Difficulté de défense côté utilisateur |
|-----------|---------|--------------|----------------------------------------|
| 🔁 SIM Swapping | 🧑‍💼 Humain / opérateur | Données personnelles | 🟠 Moyenne |
| 💳 SIM Cloning | 💳 Carte | Physique ou faiblesse de conception | 🟡 Faible à moyenne |
| 🌐 SS7 | 🌐 Réseau | Accès à l'infrastructure | 🔴 Élevée : éviter le SMS |
| 📲 SIM Toolkit | 📲 Applicatif SIM | Variable | 🟡 Moyenne |
| 🔑 PIN SIM | 🔑 Authentification | Physique ou social | 🟢 Faible : PIN actif |

> 🗳️ Quelle menace vous semble la plus importante ? Débattez dans les [Discussions](https://github.com/teremuhamblin/HackSIM/discussions).

---

<div align="center">

[⬅️ Index](README.md) · [🛡️ Protection ➡️](protection.md)

🔐 **HackTraining | Apprendre. Explorer. Sécuriser.**

</div>
