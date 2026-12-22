# 🗺️ Roadmap HackSIM

Feuille de route indicative du projet. Les priorités évoluent selon les retours de la communauté et l'actualité des menaces.

**Principe directeur :** contenu **défensif, pédagogique et sourcé**, sans exploit ni procédure offensive.

## Vue d'ensemble

| Version | Thème | Statut |
|---------|-------|--------|
| v1.0.0 | Fondations & documentation initiale | ✅ Publiée |
| v1.1.0 | eSIM & contexte France | 🚧 En cours |
| v1.2.0 | Qualité & automatisation | 📅 Prévue |
| v1.3.0 | Pédagogie & outils pratiques | 💡 Envisagée |
| v2.0.0 | Projet multilingue & communautaire | 💡 Envisagée |

## ✅ v1.0.0 : Fondations

- [x] README principal, documentation de base (`docs/`)
- [x] Gouvernance : CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, CODEOWNERS
- [x] Templates d'issues et de PR
- [x] Workflow de sécurité, Dependabot, vérification de liens (lychee)
- [x] Licence MIT

## 🚧 v1.1.0 : eSIM & contexte France

- [x] README mis à jour (eSIM swapping, signaux d'alerte, structure réelle)
- [ ] `docs/esim.md` : fonctionnement défensif et signaux d'alerte
- [ ] `docs/operateurs.md` : protections par opérateur (Orange, SFR, Bouygues, Free, MVNO), sourcées et datées
- [ ] `docs/glossaire.md` : SIM, eSIM, OTP, TOTP, SS7, RIO
- [ ] `docs/ressources-fr.md` : cybermalveillance.gouv.fr, AlerteCyberGend, médiation des télécoms
- [ ] Mise à jour de `docs/attaques.md`, `docs/protection.md` et `docs/incident-response.md`
- [ ] Sondage communautaire dans GitHub Discussions
- [ ] Release `v1.1.0` publiée à partir du CHANGELOG

**Critères de sortie :** aucun lien mort, aucun contenu offensif, informations chiffrées sourcées et datées.

## 📅 v1.2.0 : Qualité & automatisation

- [ ] Release automatisée (release-please ou workflow sur tag `v*`)
- [ ] Workflow hebdomadaire de vérification des liens, avec ouverture d'issue automatique
- [ ] `markdownlint` et correcteur orthographique FR (cspell) en CI
- [ ] Scan de secrets / CodeQL si pertinent
- [ ] Dependabot étendu à `github-actions`
- [ ] Template d'issue `04-source-actualite.yml` (URL et date obligatoires)
- [ ] Image de prévisualisation sociale (1280×640) et topics du dépôt

## 💡 v1.3.0 : Pédagogie & outils pratiques

- [ ] Checklist imprimable (A4 / PDF) : « Mon numéro est-il protégé ? »
- [ ] Quiz d'auto-évaluation en Markdown (8 questions)
- [ ] `docs/changelog-menaces.md` : journal daté des alertes officielles
- [ ] FAQ grand public
- [ ] Fiches « 1 minute » pour les réseaux sociaux

## 💡 v2.0.0 : Multilingue & communauté

- [ ] Traduction EN (structure `docs/en/`)
- [ ] Site de documentation (GitHub Pages)
- [ ] Guide de relecture pour les contributeurs
- [ ] Programme de mainteneurs et de relecteurs
- [ ] Extension à d'autres menaces mobiles (smishing, vishing), toujours en mode défensif

## 🙋 Participer

Proposez une idée via les [issues](https://github.com/teremuhamblin/HackSIM/issues/new/choose) ou les [Discussions](https://github.com/teremuhamblin/HackSIM/discussions). Voir [`CONTRIBUTING.md`](.github/CONTRIBUTING.md).
