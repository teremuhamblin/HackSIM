<div align="center">

# 🗺️ ROADMAP HACKSIM

![Status](https://img.shields.io/badge/ROADMAP-LIVE-FFD600?style=for-the-badge&logo=target&logoColor=black)
![Horizon](https://img.shields.io/badge/HORIZON-2027-FF8C00?style=for-the-badge&logoColor=black)

`> Où va le projet._`

</div>

> 📌 Feuille de route **indicative** : les priorités évoluent selon la communauté et l'actualité cyber. Proposez vos idées via le [formulaire de proposition](../../issues/new/choose).

---

## 🧭 Sommaire

1. [🎯 Vision](#-vision)
2. [🧱 Jalons](#-jalons)
3. [📅 Détail des phases](#-détail-des-phases)
4. [🧪 Idées explorées](#-idées-explorées)
5. [⛔ Hors périmètre](#-hors-périmètre)
6. [📊 Indicateurs](#-indicateurs)

---

## 🎯 Vision

Devenir une **référence francophone claire et fiable** pour comprendre, détecter et contrer les attaques liées à la carte SIM, avec un contenu **toujours défensif**.

## 🧱 Jalons

```mermaid
gantt
    title 🗺️ HackSIM · Horizon 2027
    dateFormat YYYY-MM-DD
    axisFormat %b
    section 🟡 Socle
    v0.1.0 Documentation et gouvernance :done, a1, 2026-12-21, 1d
    section 🟠 Consolidation
    v0.2.0 Sources et glossaire         :b1, 2027-01-05, 30d
    v0.3.0 Guides pas à pas             :b2, after b1, 30d
    section 🔶 Ouverture
    v0.4.0 Version anglaise             :c1, after b2, 45d
    v0.5.0 Fiches et visuels            :c2, after c1, 30d
    section 🚀 Maturité
    v1.0.0 Première version stable      :milestone, d1, after c2, 0d
```

## 📅 Détail des phases

### 🟡 Phase 0 · Socle · ✅ Livrée (v0.1.0)

- [x] README stylé et sommaire opérationnel
- [x] Documentation : attaques, protection, réaction à incident
- [x] Gouvernance : contribution, sécurité, code de conduite, CODEOWNERS
- [x] Modèles d'issues et de PR
- [x] Pipeline de sécurité et Dependabot
- [x] `CHANGELOG.md`, `ROADMAP.md`, `.gitignore`, `.gitattributes`

### 🟠 Phase 1 · Consolidation · 🔜 v0.2.0 à v0.3.0

- [ ] 📖 `docs/glossaire.md` : SIM, eSIM, IMSI, ICCID, PUK, OTP, TOTP, FIDO2, SS7
- [ ] 🔗 `docs/sources.md` : références officielles (ANSSI, CNIL, Cybermalveillance, opérateurs)
- [ ] 📱 Guides de protection par système (Android, iOS) avec captures
- [ ] 🏢 Fiches par opérateur : où trouver le code de sécurité et la protection SIM-swap
- [ ] 🔄 eSIM : risques et bonnes pratiques spécifiques
- [ ] ❓ `docs/faq.md`
- [ ] 🏷️ Création des labels et activation des Discussions

### 🔶 Phase 2 · Ouverture · 🔭 v0.4.0 à v0.5.0

- [ ] 🌍 `docs/en/` : version anglaise
- [ ] 🖼️ Infographies et schémas Mermaid avancés
- [ ] 🧾 Fiches imprimables : « Réflexes en 5 minutes » et affiche d'urgence
- [ ] 🧑‍🏫 Quiz de sensibilisation
- [ ] 🏢 Guide PME : politique de numéros pro, procédure opérateur, MFA d'équipe

### 🚀 Phase 3 · Maturité · 🎯 v1.0.0

- [ ] 📚 Relecture complète par au moins un expert externe
- [ ] 🔍 Audit de toutes les sources et de tous les liens
- [ ] 🌐 Site de documentation (GitHub Pages)
- [ ] 🏁 Première version stable et annonce

## 🧪 Idées explorées

| Idée | Intérêt | Statut |
|------|---------|--------|
| 🌐 Site GitHub Pages | Lecture confortable, recherche | 🔍 À étudier |
| 🤖 Vérification automatique des sources | Qualité durable | 🔍 À étudier |
| 🗓️ Veille mensuelle d'actualités SIM | Contenu à jour | 💭 Idée |
| 🎙️ Format audio ou vidéo | Sensibilisation grand public | 💭 Idée |
| 🧩 Intégration dans des ressources de formation | Diffusion | 💭 Idée |

## ⛔ Hors périmètre

- 💣 Exploits, outils offensifs ou procédures d'usurpation
- 🪪 Données personnelles ou identifiants réels
- 🎯 Contenu visant une personne, un opérateur ou un réseau précis

## 📊 Indicateurs

| Indicateur | Objectif |
|------------|----------|
| 📚 Documents publiés | 10+ avant la v1.0.0 |
| 🔗 Liens valides | 100 % (contrôle automatique) |
| 🛡️ Alertes de sécurité ouvertes | 0 |
| 🤝 Contributeurs externes | 5+ |

---

<div align="center">

🔐 **HackTraining | Apprendre. Explorer. Sécuriser.**

</div>
