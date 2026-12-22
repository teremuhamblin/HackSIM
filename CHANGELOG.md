# 📝 Changelog

Tous les changements notables de HackSIM sont documentés dans ce fichier.

Format basé sur [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/) et versionnement [SemVer](https://semver.org/lang/fr/).

## [Unreleased]

## [1.1.0] - À dater à la publication

> Thème : **eSIM & contexte France**

### Ajouté
- Technique d'attaque « eSIM Swapping » (compromission de l'espace client opérateur) dans le README et `docs/attaques.md`.
- Section « Signaux d'alerte » dans le README : perte de réseau, SMS d'opérateur inattendu, changement de mot de passe de l'espace client.
- Nouveaux documents : `docs/esim.md`, `docs/operateurs.md`, `docs/glossaire.md`, `docs/ressources-fr.md`.
- Badge de version et hashtag `#eSIM` dans le README.
- Option « Compromission de l'espace client opérateur » dans la question communautaire.
- Étapes « opposition bancaire » et « conservation des preuves » dans le plan d'incident.
- Règle de contribution : sources et dates obligatoires pour toute information chiffrée ou évolutive.

### Modifié
- « Les 5 techniques d'attaque » devient « Les techniques d'attaque » (6 techniques listées).
- Checklist de protection réorganisée : authentification hors SMS et sécurisation de l'espace client passent en priorité.
- Le code PIN SIM est précisé : il protège contre le vol de la carte, pas contre une SIM/eSIM émise par l'opérateur.
- Section « Structure » alignée sur l'arborescence réelle (workflows, templates d'issues, CODEOWNERS, `lychee.toml`).
- Plan d'incident : l'espace client opérateur est sécurisé dès les premiers changements de mots de passe.
- `ROADMAP.md` mis à jour avec les jalons 1.2.0 et suivants.

### Sécurité
- Rappel : ne jamais communiquer de code RIO ni d'OTP.

## [1.0.0] - 2026-12-22

### Ajouté
- README principal : introduction, définition, 5 techniques d'attaque (SIM swapping, clonage, SS7, SIM Toolkit, PIN SIM), impacts, protection, réaction, schéma Mermaid.
- Documentation : `docs/README.md`, `docs/STRUCTURE.md`, `docs/attaques.md`, `docs/protection.md`, `docs/incident-response.md`.
- Gouvernance : `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `CODEOWNERS`, `FUNDING.yml`, template de Pull Request.
- Templates d'issues : correction, proposition, signalement de contenu, `config.yml`.
- Automatisation : workflow `security.yml`, `dependabot.yml`, vérification de liens `lychee.toml`.
- Licence MIT, `.gitignore`, `.gitattributes`, `ROADMAP.md`, `CHANGELOG.md`.

[Unreleased]: https://github.com/teremuhamblin/HackSIM/compare/v1.1.0...HEAD
[1.1.0]: https://github.com/teremuhamblin/HackSIM/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/teremuhamblin/HackSIM/releases/tag/v1.0.0
