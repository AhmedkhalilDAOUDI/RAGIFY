# Leçon 1 — Documents, PDF, OCR et passages

## Intuition

Un modèle de langage ne peut pas lire 300 pages à chaque question : son contexte est limité et chaque mot envoyé coûte du temps. On découpe donc les documents une fois, à l'import, en petits morceaux : les **passages** (*chunks*). À chaque question, on n'envoie que les quelques passages utiles.

Un bon passage remplit trois conditions :

1. **Assez court** pour qu'on puisse en envoyer plusieurs.
2. **Assez long** pour garder une idée complète. Une phrase coupée au milieu ne prouve rien.
3. **Localisable** : on doit pouvoir dire « document X, page Y, section Z ». Sans cela, pas de citation vérifiable.

RAGIFY découpe page par page et suit les titres. Un passage n'est donc jamais à cheval sur deux pages, et il garde le chemin de ses titres (*section path*).

## Les étapes, du fichier au passage

| Étape | Ce qui se passe | Où dans le code |
|---|---|---|
| Validation | Extension et contenu réel, taille ≤ 25 Mo, PDF ≤ 500 pages, archive Word inspectée avant décompression (bombe ZIP) | `ingestion/validation.py:83` (`validate`) |
| Empreinte | SHA-256 des octets, calculé pendant la validation, **avant** l'extraction du texte et l'OCR : un fichier déjà importé n'est pas réindexé | `ingestion/validation.py`, `retrieval/indexing.py:40` |
| Lecture | PDF : couche texte de chaque page ; Word et Markdown : hiérarchie des titres | `ingestion/parsers.py:22` (`parse_pdf`), `:69`, `:92` |
| OCR conditionnel | Une page PDF qui donne moins de 10 caractères est traitée comme scannée : rendue en image (≈ 8 mégapixels au plus) et envoyée au modèle hébergé `nvidia/nemotron-ocr-v1` | `ingestion/parsers.py:39`, `backend/nim/client.py:211` |
| Normalisation | Unicode, fins de ligne, espaces, caractères de contrôle ; en-têtes et pieds répétés retirés ; les décalages restent cohérents | `preprocessing/normalize.py:7`, `ingestion/pipeline.py:26` |
| Découpage | Stratégies `fixed`, `recursive`, `structure` (défaut : 1 200 caractères, chevauchement 150) | `preprocessing/strategies.py:83`, `retrieval/indexing.py:14-16` |

L'OCR (*optical character recognition*) transforme l'image d'une page en texte. Il est **conditionnel** : coûteux et parfois approximatif, on ne l'appelle que si la couche texte de la page contient moins de 10 caractères. Le texte d'une page OCR est marqué `source="ocr"` (`ingestion/models.py`, classe `Page`).

## Exemple fil rouge

Le script lit les trois fichiers avec `ingest`, puis les découpe en mode `structure`. Il utilise une taille de **300** caractères au lieu de 1 200 : avec la vraie taille, chaque petit document tiendrait en très peu de passages. Résultat (sortie §1) : **10 passages**.

| Passage | Section | Début–fin (caractères) |
|---|---|---|
| A1 | Équipe plateforme | 0–62 |
| A2 | Équipe plateforme > Membres | 62–212 |
| B3 | Projet Tournées > Base de données | 198–335 |
| C3 | Guide de sécurité > Sauvegardes | 107–189 |

Trois observations :

- **Le titre reste avec sa section.** Le texte de B3 commence par `## Base de données`. Le découpeur coupe au début de la ligne du titre, pour que le marqueur `##` ne reste pas collé à la section précédente (`preprocessing/strategies.py`, commentaire ligne 108).
- **Le chemin de section** (*section path*) `Projet Tournées > Base de données` vient de la hiérarchie `#` puis `##`. Il sera affiché dans la citation.
- **L'identifiant est stable et lisible** (sortie §1b) : `5c9eb003be571571:0:0:structure:300:50`, soit les 16 premiers caractères de l'empreinte du document, la page (0 pour un Markdown sans pages), le décalage de début, la stratégie, la taille et le chevauchement. Changer de configuration de découpage change donc les identifiants : RAGIFY réindexe le document au lieu de mélanger anciens et nouveaux passages.

## Ce qu'il faut retenir pour la soutenance

- Taille et chevauchement se comptent en **caractères** par défaut, pas en tokens (`chunk_document`, paramètre `length_fn=len`).
- Le découpage par page sert la citation. Son prix : un paragraphe qui continue sur la page suivante est coupé.
- Un document sans texte ni OCR possible donne zéro passage, avec un avertissement (`ParsedDocument.warnings`).

## Exercice

1. Pourquoi l'empreinte SHA-256 est-elle calculée **avant** l'extraction du texte et l'OCR, et pas après ?
2. Dans un PDF de 40 pages, la page 12 est une photo de contrat. Décrivez ce qui lui arrive.
3. Si l'on passe de 1 200/150 à 800/100, que deviennent les passages déjà indexés ?

## Solution

1. Pour reconnaître un doublon sans payer la lecture, et surtout sans payer l'OCR, qui est un appel hébergé. Le journal d'implémentation rapporte que la première version vérifiait les doublons après l'OCR. Codex l'a relevé en revue et c'est corrigé (`DETAILS/IMPLEMENTATION_JOURNAL.txt`, vague 2).
2. Sa couche texte donne moins de 10 caractères. Elle est rendue en image, envoyée à `nemotron-ocr-v1`, et son texte est marqué `source="ocr"`. Elle est ensuite découpée comme les autres pages, et ses passages portent le numéro de page 12.
3. Les identifiants contiennent taille et chevauchement : les nouveaux passages ont d'autres identifiants. Le document est réindexé en entier, dans une seule transaction (`retrieval/indexing.py`). On ne garde jamais un mélange des deux découpages.
