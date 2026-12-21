<div align="center">

# 🛡️ GUIDE DE PROTECTION

![Protect](https://img.shields.io/badge/PROTECTION-ACTIVE-FFD600?style=for-the-badge&logo=shield&logoColor=black)
![Priority](https://img.shields.io/badge/PRIORITE-PAR%20IMPACT-FF8C00?style=for-the-badge&logoColor=black)

</div>

---

- 📘 Le guide de l'ANSSI sur l'authentification multifacteur rappelle qu'un mot de passe associé à un code reçu par SMS n'est pas forcément une authentification forte : [ANSSI](https://messervices.cyber.gouv.fr/documents-guides/anssi-guide-authentification_multifacteur_et_mots_de_passe.pdf).

## 🧭 Sommaire

1. [🥇 Les 6 priorités](#-les-6-priorités)
2. [🔢 Activer le PIN SIM](#-activer-le-pin-sim)
3. [🏢 Protéger le compte opérateur](#-protéger-le-compte-opérateur)
4. [🔐 Sortir du SMS](#-sortir-du-sms)
5. [✉️ Verrouiller l'e-mail](#️-verrouiller-le-e-mail)
6. [👁️ Surveiller et réduire l'exposition](#️-surveiller-et-réduire-lexposition)
7. [✅ Checklist](#-checklist)

---

## 🥇 Les 6 priorités

| Priorité | Action | Effet |
|----------|--------|-------|
| 1️⃣ | 🔢 PIN SIM actif | Bloque l'usage d'une SIM volée |
| 2️⃣ | 🏢 Code de sécurité chez l'opérateur | Complique le SIM swap |
| 3️⃣ | 🔐 App d'authentification ou passkey | Le numéro ne suffit plus |
| 4️⃣ | ✉️ MFA forte sur l'e-mail | Protège la récupération de comptes |
| 5️⃣ | 🤐 Ne jamais partager un OTP | Coupe l'ingénierie sociale |
| 6️⃣ | 📵 Réagir à une perte de réseau | Limite les dégâts |

---

## 🔢 Activer le PIN SIM

- 📱 **Android** : *Paramètres → Sécurité → Verrouillage de la carte SIM*
- 🍎 **iPhone** : *Réglages → Données mobiles → PIN de la SIM*
- ⚠️ Changez le PIN par défaut de l'opérateur et **ne le mettez pas** en date de naissance.
- 🗃️ Conservez le **PUK** hors du téléphone (gestionnaire de mots de passe, espace client).
- 🚫 Trois erreurs de PIN bloquent la carte : ne tâtonnez pas.

> 🔎 Les menus varient selon la marque et la version du système.

---

## 🏢 Protéger le compte opérateur

- 🔑 Mot de passe **unique** et long pour l'espace client, avec MFA si proposée.
- 🔒 Demandez un **code de sécurité** ou une protection contre le changement de SIM, si votre opérateur l'offre.
- 📞 Repérez le numéro officiel de votre opérateur pour pouvoir le joindre depuis un autre appareil.
- 📬 Gardez à jour votre e-mail de contact : c'est par là que passent les alertes.

---

## 🔐 Sortir du SMS

```mermaid
flowchart LR
    A[💬 SMS OTP] -->|⬆️ mieux| B[📱 App d'authentification TOTP]
    B -->|⬆️ mieux| C[🔑 Passkey]
    C -->|⬆️ mieux| D[🧷 Clé de sécurité FIDO2]
```

- 🥉 **SMS** : mieux que rien, mais exposé au SIM swap et à SS7.
- 🥈 **Application TOTP** : indépendante du numéro.
- 🥇 **Passkey / clé FIDO2** : résistant au hameçonnage.
- 📘 Le guide de l'ANSSI sur l'authentification multifacteur évoque le SIM swapping comme risque : [ANSSI](https://messervices.cyber.gouv.fr/documents-guides/anssi-guide-authentification_multifacteur_et_mots_de_passe.pdf).

---

## ✉️ Verrouiller l'e-mail

L'e-mail sert de **clé de récupération** pour presque tout le reste.

- 🔐 MFA forte (passkey ou clé de sécurité) plutôt que SMS
- 🧹 Révoquer les appareils et sessions inconnus
- 📝 Vérifier les règles de transfert automatique
- 🔁 Un mot de passe unique, jamais réutilisé

---

## 👁️ Surveiller et réduire l'exposition

- 📵 Une perte de réseau **sans explication** doit déclencher un appel à l'opérateur.
- 📣 Limitez les informations personnelles publiques (date de naissance, adresse, numéro).
- 🎣 Méfiez-vous des SMS, e-mails et appels qui demandent un code, un lien ou un « rappel urgent ».
- 🏦 Activez les notifications de votre banque.

---

## ✅ Checklist

- [ ] PIN SIM activé, PUK rangé
- [ ] Code de sécurité ou protection SIM-swap chez l'opérateur
- [ ] Mot de passe opérateur unique + MFA
- [ ] Application TOTP ou passkey sur les comptes critiques
- [ ] E-mail protégé par MFA forte
- [ ] Notifications bancaires activées
- [ ] Numéro officiel de l'opérateur enregistré

---

<div align="center">

[⬅️ Attaques](attaques.md) · [🚑 Réaction ➡️](incident-response.md)

🔐 **HackTraining | Apprendre. Explorer. Sécuriser.**

</div>
