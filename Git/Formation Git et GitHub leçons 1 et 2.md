# Formation Git et GitHub : leçons 1 et 2

Phase 1 · du 11 novembre au 31 décembre 2026

## Règles de travail

- Travaille sous Git Bash, dans un dossier dont le chemin ne contient ni « & » ni espace.
- Avant tout `git init`, lance `pwd` puis `git status` pour vérifier que tu n’es pas déjà dans un dépôt.
- Une commande Git s’écrit toujours `git [options globales] <commande> [options de la commande]`. Exemple : `--oneline` appartient à `git log`, jamais à `git` seul.
- Lis le message d’erreur de Git avant de relancer une commande, et consulte `git help <commande>` en cas de doute.
- Un commit = une seule idée. Message à l’impératif, avec une majuscule, qui dit quoi et où (par exemple « Corriger le calcul du total dans app.py »).
- Avant chaque commit, relis `git status -s` et `git diff --staged`.

## Leçon 1 : les trois zones de Git

### 1. Objectifs

Expliquer le trajet d’une modification à travers les trois zones, lire `git status -s`, distinguer `git diff` de `git diff --staged`, écrire un message de commit clair et inspecter l’historique.

### 2. Théorie

Un fichier suivi par Git est dans l’un de ces trois états :

- **modified** : modifié dans le *working directory*, pas encore préparé.
- **staged** : préparé dans la *staging area*, prêt pour le prochain commit.
- **committed** : enregistré dans le *repository* (le dossier `.git`).

Le trajet : working directory → (`git add`) → staging area → (`git commit`) → repository. La staging area permet de construire un commit précis. Un commit est un **instantané complet** du projet, avec un identifiant unique (le hash), un auteur, une date, un message et un lien vers son commit parent.

### 3. Définitions

- **Working directory** : les fichiers tels que tu les édites.
- **Staging area (index)** : la zone intermédiaire qui prépare le prochain commit.
- **Repository** : la base de données de l’historique, dans `.git`.
- **Tracked / untracked** : fichier connu de Git ou non.
- **Hash** : l’identifiant de 40 caractères d’un commit (on utilise souvent les 7 premiers).
- **HEAD** : le commit sur lequel tu es actuellement.

### 4. Commandes

- `git status` : l’état des fichiers par zone. L’option `-s` donne la version courte.
- `git add <fichier>` : copie l’état actuel du fichier dans la staging area. Une modification faite après le `add` n’est pas incluse.
- `git commit -m "message"` : enregistre la staging area comme nouveau commit. Sans `-m`, Git ouvre un éditeur.
- `git diff` : compare le working directory à la staging area.
- `git diff --staged` : compare la staging area au dernier commit.
- `git log` : liste l’historique. Les options `--oneline`, `--stat`, `--graph` et `-n <nombre>` donnent des vues plus lisibles.

### 5. Lire `git status -s`

La sortie a deux colonnes : la première compare la staging area au dernier commit, la seconde compare le working directory à la staging area.

| Sortie | Signification |
| --- | --- |
| `  M fichier ` | modifié, pas encore préparé |
| `M  fichier` | modifié et préparé |
| `MM fichier` | préparé, puis modifié à nouveau après le `add` |
| `?? fichier` | non suivi par Git |

### 6. Exemple

```
$ git status -s
 M app.py
?? notes.md
$ git add app.py
$ git status -s
M  app.py
?? notes.md
```

### 7. Exercices

1. Exécute `git status` puis `git status -s`. Explique chaque lettre, colonne par colonne.
2. Ajoute une modification à la staging area, puis compare `git diff` et `git diff --staged`. Explique ce que tu observes.
3. Fais un second commit avec un message respectant la convention. Affiche `git log --oneline`, puis `git log --stat`.
4. Explore `.git` : liste son contenu (`ls -a .git`), ouvre `HEAD`, puis affiche ton dernier commit avec `git cat-file -p HEAD`. Décris chaque champ.
5. Crée deux nouveaux fichiers, modifie un fichier déjà suivi, puis prépare et commite un seul fichier, sans `git add .`. Vérifie avec `git status` ce qui reste.
6. Lis `git help log` : trouve une option qui limite le nombre de commits affichés et une qui dessine un graphe.

### 8. Mise en situation (Projet 1)

Crée un dépôt pour un journal d’apprentissage versionné, avec au moins cinq commits, chacun contenant une seule idée avec un message clair. Livrable : la sortie de `git log --oneline` et deux phrases expliquant ton découpage.

### 9. À retenir (issu des corrections)

- Un commit n’est pas une différence : c’est un **instantané complet**. Il pointe vers un `tree` (la liste du contenu d’un dossier), qui pointe vers des `blob` (le contenu des fichiers, sans leur nom). Les fichiers inchangés réutilisent le même blob.
- Le hash d’un blob dépend uniquement du contenu du fichier. Le hash d’un commit dépend de tout son contenu, parent compris.
- La ligne `parent` d’un commit désigne le commit **précédent**, pas le dernier. `HEAD~1` désigne l’avant-dernier commit.
- La chaîne complète est : `HEAD` → `refs/heads/<branche>` → commit → `tree` → `blob`. Une branche est un simple fichier qui contient le hash d’un commit.
- Dans `.git` : `objects/` contient tous les objets (commits, trees, blobs), `refs/` les pointeurs (branches, tags), `index` la staging area.
- Un commit enregistre la staging area, pas le working directory.
- `git status` liste les fichiers modifiés ; `git diff` montre le contenu des changements.
- `git add .` peut ajouter des fichiers qu’on ne veut jamais publier (clés, mots de passe, `.env`). Le risque se matérialise quand ils sont commités puis envoyés avec `git push`.
- `git show` affiche **un commit** avec son diff. `git log` liste l’historique. Aucun des deux n’affiche la staging area : pour cela, c’est `git diff --staged`.

## Leçon 2 : annuler et corriger

### 1. Objectifs

Inspecter un commit, annuler une modification à chaque niveau (working directory, staging area, historique), corriger le dernier commit, choisir entre `reset` et `revert`, renommer ou supprimer proprement des fichiers, et empêcher Git de suivre certains fichiers.

### 2. Théorie

Annuler dans Git dépend de **la zone où se trouve l’erreur** :

| Où est l’erreur ? | Outil |
| --- | --- |
| Working directory (modification non préparée) | `git restore <fichier>` |
| Staging area (fichier ajouté à tort) | `git restore --staged <fichier>` |
| Dernier commit (message ou contenu) | `git commit --amend` |
| Plusieurs commits locaux, non partagés | `git reset` |
| Commits déjà partagés | `git revert` |

La règle centrale : **`reset` réécrit l’historique, `revert` ajoute un commit qui annule**. Réécrire un historique déjà partagé avec d’autres casse leur travail.

### 3. Définitions

- **`restore`** : remet un fichier dans l’état d’une autre zone.
- **`reset`** : déplace la branche vers un autre commit. Selon le mode (`--soft`, `--mixed`, `--hard`), il touche aussi la staging area et le working directory.
- **`revert`** : crée un **nouveau** commit qui défait les changements d’un commit précédent.
- **`--amend`** : remplace le dernier commit par un nouveau (donc un nouveau hash).
- **`.gitignore`** : fichier listant les motifs de fichiers que Git ne doit pas suivre.

### 4. Commandes

- `git show [<commit>]` : affiche le message et le diff d’un commit. Sans argument, il montre `HEAD`.
- `git restore <fichier>` : annule les modifications non préparées. Irréversible : ces modifications ne sont enregistrées nulle part.
- `git restore --staged <fichier>` : retire un fichier de la staging area, sans toucher à son contenu.
- `git commit --amend -m "message"` : remplace le dernier commit. À réserver aux commits non partagés. Sans `-m`, Git ouvre l’éditeur.
- `git reset --soft <commit>` : déplace la branche, garde la staging area et le working directory.
- `git reset --mixed <commit>` (mode par défaut) : déplace la branche et vide la staging area, garde le working directory.
- `git reset --hard <commit>` : aligne tout sur le commit visé. Les modifications non commitées sont perdues. Les commits « perdus » restent récupérables un temps via `git reflog` (à lire dans la documentation).
- `git revert <commit>` : crée un commit d’annulation. `--no-edit` évite d’ouvrir l’éditeur.
- `git rm <fichier>` : supprime le fichier et enregistre la suppression. Avec `--cached`, Git arrête de le suivre mais le garde sur le disque.
- `git mv <ancien> <nouveau>` : renomme et prépare le changement d’un coup.

`.gitignore` n’agit que sur les fichiers **non suivis**. Si un fichier est déjà suivi, il faut d’abord arrêter de le suivre.

### 5. Exemples

Annuler une modification non préparée :

```
$ git status -s
 M app.py
$ git restore app.py
$ git status -s
$
```

Un `.gitignore` typique :

```
.env
__pycache__/
*.log
node_modules/
```

Annuler un commit sans réécrire l’historique :

```
$ git log --oneline
c3d4e5f Ajouter la validation
a1b2c3d Ajouter le calcul du total
$ git revert --no-edit c3d4e5f
$ git log --oneline
f7a8b9c Revert "Ajouter la validation"
c3d4e5f Ajouter la validation
a1b2c3d Ajouter le calcul du total
```

### 6. Exercices

Travaille dans un nouveau dépôt `lab-versions`, dans un chemin sans « & » ni espace.

1. Crée `app.py` (3 lignes) avec **3 commits**, une idée chacun, messages corrects. Affiche chaque commit avec `git show` (`HEAD`, puis `HEAD~1`). Que montre cette commande en plus de `git log` ?
2. Ajoute une ligne erronée à `app.py`, sans la préparer. Annule-la avec la bonne commande et prouve que le fichier est revenu. Explique pourquoi cette annulation est irréversible.
3. Modifie `app.py` et crée `notes.txt`, prépare les deux. Retire **seulement** `notes.txt` de la staging area, sans perdre son contenu. Prouve-le avec `git status -s` avant et après.
4. Fais un commit avec une faute volontaire dans le message, puis corrige-le **sans créer un second commit**. Compare les hashs avant et après, et explique pourquoi le hash a changé.
5. Crée trois commits `Test 1`, `Test 2`, `Test 3` : chacun ajoute un fichier distinct (`a.txt`, `b.txt`, `c.txt`). Note le hash de `Test 3`. Pour chaque mode (`--soft`, `--mixed`, `--hard`), reviens à `Test 3`, applique `reset <mode> HEAD~1`, puis relève dans un tableau l’état de la branche, de la staging area et du working directory.
6. Reviens à `Test 3`, puis annule `Test 2` (au milieu) **sans toucher à `Test 3`**. Montre `git log --oneline`. Explique pourquoi `revert` plutôt que `reset` si le dépôt était partagé.
7. Crée `debug.log` et `secrets/.env`. Configure `.gitignore` pour les ignorer et prouve-le avec `git status -s`. Puis : un fichier `config.local` est **déjà suivi** et tu veux désormais l’ignorer sans le supprimer du disque. Comment fais-tu ? Prouve-le.
8. Renomme `a.txt` en `a_renamed.txt` avec la commande adaptée, supprime `b.txt` avec `git rm`, lis `git status`, puis fais **un** commit propre.

### 7. Mise en situation

Tu as commité par erreur un fichier `mot_de_passe.txt` (fictif) dans `lab-versions`, pas encore publié. Retire-le du dernier commit en gardant le reste, empêche qu’il revienne, et justifie ton choix de commande. Dis aussi ce qui changerait si le commit avait déjà été publié sur GitHub.

### 8. Évaluation

Envoie les exercices 1 à 8 et la mise en situation, avec les commandes, les sorties et tes explications écrites avec tes mots. L’évaluation de la semaine 2 sera à rendre ensuite (seuil de validation : 16/20). Pour t’aider : `git help restore`, `git help reset` et `git help revert` contiennent chacun une section d’exemples.
