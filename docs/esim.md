# 📲 eSIM swapping

> ⚠️ **Contenu défensif et pédagogique uniquement.** Aucune procédure offensive n'est décrite ici.

## Qu'est-ce que l'eSIM ?

Une **eSIM** est une carte SIM dématérialisée, intégrée à l'appareil et activée par un profil opérateur téléchargé, sans carte plastique. Elle simplifie le changement d'appareil et d'opérateur, mais déplace la sécurité vers le **compte client de l'opérateur** et ses processus de vérification.

## Qu'est-ce que l'eSIM swapping ?

C'est un détournement de ligne : un fraudeur obtient qu'une eSIM associée à **votre numéro** soit émise et activée sur **son** appareil. Votre téléphone perd alors le réseau, et c'est le fraudeur qui reçoit vos appels et vos SMS, y compris les codes de validation (OTP).

Le fraudeur ne prend pas le contrôle de votre téléphone. Il prend le contrôle des **communications** liées à votre numéro.

## Déroulé typique (niveau défensif)

```mermaid
flowchart LR
    A[🖥️ Espace client opérateur compromis<br/>ou usurpation d'identité] --> B[📲 Commande d'une eSIM]
    B --> C[📵 Votre téléphone perd le réseau]
    C --> D[📩 Appels et SMS détournés]
    D --> E[🔁 Récupération de comptes via OTP]
    E --> F[💸 Fraude financière]
```

Deux voies d'entrée sont documentées :

- **L'espace client** : le mot de passe est changé, puis une eSIM est commandée. Un cas rapporté dans le Rhône a touché les quatre lignes d'une même famille en une soirée ([Le Dauphiné Libéré, sept. 2026](https://www.ledauphine.com/faits-divers-justice/2026/09/07/rhone-une-famille-se-fait-pirater-ses-quatre-lignes-telephoniques-en-une-soiree-le-plus-complique-c-est-que-tu-ne-sais-pas-quoi-faire)).
- **L'ingénierie sociale** : l'escroc contacte l'opérateur en se faisant passer pour le client ([20 Minutes, sept. 2026](https://www.20minutes.fr/societe/4242834-20260904-arnaque-carte-sim-menace-comptes-bancaires-voici-comment-proteger)).

## 🚩 Signaux d'alerte

| Signal | Pourquoi c'est suspect |
|--------|------------------------|
| « Pas de réseau » ou « Appels d'urgence » soudain | Votre ligne a peut-être été activée ailleurs |
| Notification de changement de mot de passe de l'espace client | Première étape possible d'un détournement |
| Message de l'opérateur sur une commande de SIM/eSIM non demandée | Une commande a été passée en votre nom |
| Codes de validation reçus sans action de votre part | Quelqu'un tente de se connecter à vos comptes |
| Alertes bancaires inhabituelles | La fraude a peut-être déjà commencé |

Source : [AlerteCyberGend, relayée par La Semaine des Pyrénées](https://www.lasemainedespyrenees.fr/sim-swapping-attention-a-cette-nouvelle-arnaque/).

## 🛡️ Se protéger

1. **Sécuriser l'espace client opérateur** avec un mot de passe unique et robuste, différent de celui de l'email. Activer la double authentification si elle existe.
2. **Remplacer le SMS** par une application d'authentification (TOTP), une clé de sécurité ou des passkeys.
3. **Demander à l'opérateur** s'il propose un code ou une question de sécurité pour toute modification de SIM/eSIM.
4. **Ne jamais communiquer** un OTP ou un code RIO, même à une personne se présentant comme l'opérateur ou la banque.
5. **Vérifier régulièrement** les informations enregistrées dans l'espace client.
6. **Se méfier** des SMS « de l'opérateur » sur une commande non faite : ne cliquez pas, passez par l'application officielle.

Le code PIN de la SIM reste utile, mais il protège contre le vol de la carte, pas contre une nouvelle SIM/eSIM émise par l'opérateur.

## 🚑 Si votre ligne est détournée

Suivez le plan complet dans [`incident-response.md`](incident-response.md). En résumé :

1. Appeler l'opérateur **depuis un autre appareil**, au numéro officiel.
2. Prévenir la banque et faire opposition si nécessaire.
3. Changer les mots de passe : espace client opérateur et email d'abord.
4. Conserver les preuves, puis déposer plainte et signaler sur [cybermalveillance.gouv.fr](https://www.cybermalveillance.gouv.fr).

## 📚 Voir aussi

- [`attaques.md`](attaques.md) · [`protection.md`](protection.md) · [`glossaire.md`](glossaire.md) · [`ressources-fr.md`](ressources-fr.md)

---
*Dernière relecture des sources : décembre 2026. Les procédures des opérateurs évoluent : signalez toute inexactitude via les [issues](https://github.com/teremuhamblin/HackSIM/issues/new/choose).*
