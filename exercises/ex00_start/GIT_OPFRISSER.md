# Git-opfrisser

Voor wie git nog niet (goed) kent. Eerst de begrippen, dan zelf proberen, dan hoe samenwerken met een pull request in de praktijk gaat.
Je werkt in je eigen fork, dus je kunt niets kapotmaken bij een ander.

## Deel 0 · Zo lees je een terminalcommando

In de terminal typ je opdrachten in plaats van te klikken. Elk commando heeft dezelfde opbouw:

```text
git      commit          -m          "Eerste notitie"
│        │               │           │
programma  wat het moet doen  een optie   de waarde van die optie
```

- **Opties** passen aan wat een commando doet. Kort met één streepje (`-m`), lang met twee (`--message`). Vaak betekenen ze hetzelfde. Sommige opties hebben een waarde nodig, zoals `-m "uitleg"`; andere niet, zoals `-A`.
- **Aanhalingstekens** `"..."` houden tekst met spaties bij elkaar, zodat het als één waarde telt.
- **Een punt** `.` betekent: deze map. **Twee punten** `..` betekent: de map erboven.
- **`<bestand>`** in een uitleg betekent: vul hier zelf iets in, zonder de `< >`.
- **`#`** begint uitleg. Wat erna staat, voert de terminal niet uit; je hoeft het niet te typen.
- De terminal in VS Code is **PowerShell**. Typ elk commando op een eigen regel en druk op Enter.

Handige toetsen: **pijltje omhoog** haalt het vorige commando terug, **Tab** vult bestands- en mapnamen aan, **Ctrl+C** stopt iets wat blijft draaien, en **q** sluit een lange lijst zoals `git log` of `git diff`.

Mappen: `cd naam` (*change directory*) stapt een map in, `cd ..` gaat er één terug, en `ls` laat zien wat er in de map staat.

## Deel 1 · De begrippen

Git is een programma dat **standen van je project bewaart**. Zie het als een fotoalbum van je projectmap: elke foto legt vast hoe alle bestanden er op dat moment uitzagen, met een korte uitleg erbij. Je kunt altijd terugbladeren.

### De vier plekken waar een wijziging langskomt

```text
 jouw map            klaarzetten          repo op je laptop          GitHub
 (bestanden die  --> (wat gaat mee in --> (alle vastgelegde   -->   (jouw fork,
  je bewerkt)   add   de volgende foto) commit  foto's)          push   online)
                                                       <-- pull --
```

| Begrip | Wat het is | Commando |
| --- | --- | --- |
| **repository (repo)** | De projectmap mét de hele geschiedenis van alle foto's | |
| **add** | Kiezen welke wijzigingen in de volgende foto komen. Er is nog niets vastgelegd. | `git add notities.md` of `git add -A` (`-A` = *all*: alle wijzigingen) |
| **commit** | De foto vastleggen, met een uitleg. Staat alleen op jóuw laptop. | `git commit -m "Wat en waarom"` (`-m` = *message*: de uitleg) |
| **push** | Jouw nieuwe commits naar GitHub sturen. Pas nu kunnen anderen ze zien. | `git push` |
| **pull** | Nieuwe commits van GitHub ophalen en in je map zetten. | `git pull` |
| **clone** | Een kopie van een repo van GitHub naar je laptop halen. Doe je één keer. | `git clone <url>` |
| **fork** | Een eigen kopie van andermans repo op GitHub, onder jouw account. | `gh repo fork` (met `--clone` ook meteen naar je laptop) |
| **remote** | Een adres van een online kopie. Bij ons: `origin` = jouw fork, `upstream` = de repo van de trainer. | `git remote -v` (`-v` = *verbose*: toon de adressen) |
| **branch** | Een aparte lijn waarin je aan één ding werkt, zonder de hoofdlijn (`main`) te raken. | `git switch -c naam` (`-c` = *create*: maak nieuw) |
| **merge** | Een branch samenvoegen met een andere, meestal met `main`. | via een pull request |
| **pull request (PR)** | Een voorstel op GitHub: "neem mijn branch op in `main`". Collega's kijken eerst mee. | `gh pr create` |

Waarom die tussenstap met `add`? Zo kies je zelf wat er in een commit komt. Heb je drie bestanden gewijzigd maar hoort er één niet bij, dan laat je die buiten de foto.

Waarom is commit niet genoeg om te delen? Een commit staat alleen op je laptop. Pas met `push` staat hij op GitHub. Gaat je laptop kapot vóór je pusht, dan is de commit weg.

## Deel 2 · Zelf proberen

Typ de commando's in de terminal van VS Code (*Terminal → New Terminal*, dat is PowerShell). Lees na elk commando wat git zegt.

### 1. Waar sta je?

```powershell
git status
```

Je ziet `On branch main` en `nothing to commit, working tree clean`: alles is vastgelegd.
Zie je `not a git repository`? Dan staat de terminal in de verkeerde map. Open de oefenrepo via *File → Open Folder*.

### 2. Maak een nieuw bestand

Maak in VS Code in de hoofdmap een bestand `notities.md` met één regel, bijvoorbeeld `Vandaag leer ik werken met een agent.` Sla op.

```powershell
git status
```

`notities.md` staat rood onder *Untracked files*: git ziet het bestand, maar houdt het nog niet bij.

### 3. Zet klaar en leg vast

```powershell
git add notities.md
git status
```

Nu staat het groen onder *Changes to be committed*: klaargezet voor de volgende foto.

```powershell
git commit -m "Eerste notitie"
git log --oneline -3
```

In `git log` staat je commit nu bovenaan, met een code ervoor (de commit-ID). `--oneline` toont elke commit op één regel, `-3` alleen de laatste drie.

Krijg je `Please tell me who you are`? Stel dan je naam en e-mail in en commit opnieuw:

```powershell
git config user.name "Voornaam Achternaam"
git config user.email "jij@voorbeeld.nl"
```

Vergeet je `-m "..."`, dan opent git een teksteditor. Kom je in Vim terecht (onderin staat `~` of `-- INSERT --`)? Druk op Esc, typ `:q!` en Enter, en probeer opnieuw mét `-m`.

### 4. Wijzig en bekijk het verschil

Verander de regel in `notities.md` en sla op.

```powershell
git diff
```

Rood met `-` is weg, groen met `+` is nieuw. Zo controleer je straks wat een agent heeft veranderd. (Werkt het scherm niet meer? Druk op `q`.)

### 5. Draai de wijziging terug

```powershell
git restore notities.md
git status
```

Je wijziging is weg en de map is weer schoon. Dit werkt alleen voor wat je nog niet hebt vastgelegd.

### 6. Deel je commit met push

```powershell
git push
```

Open je fork op GitHub (`gh repo view --web`; `--web` opent hem in de browser). Je ziet `notities.md` en je commit staan. Dit is jouw fork; de repo van de trainer verandert niet.

### 7. Haal updates op met pull

De trainer past de trainingsrepo soms aan tijdens de dag. Die wijzigingen haal je zo op:

```powershell
git pull upstream main
```

`upstream` is de repo van de trainer, `main` de hoofdlijn. Zegt git `Already up to date`? Dan was er niets nieuws.

## Deel 3 · Een pull request in de praktijk

Bij een klant werk je bijna nooit direct op `main`. Elke wijziging gaat als voorstel via een pull request. Zo ziet dat er stap voor stap uit.

### 1. Begin met de nieuwste versie

```powershell
git switch main
git pull
```

Zo voorkom je dat je werkt op een verouderde versie.

### 2. Maak een branch voor één taak

```powershell
git switch -c fix-omzet
```

Geef de branch een naam die zegt wat je doet. Eén branch, één onderwerp.

### 3. Werk en commit in kleine stappen

```powershell
git status
git diff
git add -A
git commit -m "Tel geannuleerde orders niet mee in de omzet"
```

Liever vijf kleine commits met duidelijke uitleg dan één grote "alles gefixt". Schrijf in de uitleg wát je deed en zo nodig waarom.

### 4. Stuur de branch naar GitHub

```powershell
git push -u origin fix-omzet
```

`-u` (*upstream*) laat git onthouden dat deze branch naar `origin`, jouw fork, gaat. Dat hoeft alleen de eerste keer; daarna is `git push` genoeg.

### 5. Open de pull request

```powershell
gh pr create
```

`gh` vraagt om een titel en een beschrijving. Een goede beschrijving heeft drie delen:

- **Wat** heb je veranderd?
- **Waarom** was het nodig?
- **Hoe heb je het getest?** Bijvoorbeeld: welke query je naast het resultaat legde.

Let op: in een fork kan `gh pr create` vragen naar welke repo de PR moet. Kies voor oefenen je eigen fork.

### 6. Review: wat je op GitHub ziet

Open de PR met `gh pr view --web`. Er zijn vier tabbladen:

| Tabblad | Wat je ziet |
| --- | --- |
| **Conversation** | De beschrijving en alle opmerkingen |
| **Commits** | Alle commits in deze branch |
| **Checks** | Automatische tests (CI). Groen is geslaagd, rood is gefaald |
| **Files changed** | De diff: precies wat er verandert, regel voor regel |

Een reviewer leest de diff en kan bij een regel een opmerking plaatsen. Daarna kiest hij:

- **Comment**: alleen opmerkingen of vragen;
- **Request changes**: eerst aanpassen;
- **Approve**: goedgekeurd.

Moet je iets aanpassen? Doe het op dezelfde branch, commit en push opnieuw. De PR werkt zich vanzelf bij. Je hoeft geen nieuwe PR te maken.

### 7. Merge

Zijn de checks groen en is de PR goedgekeurd? Dan klik je op **Merge pull request** (of: `gh pr merge`). De wijziging staat nu in `main`. Bij veel teams merget de auteur, bij sommige de reviewer. Een agent mag een PR openen, maar merget nooit zelf: een mens beslist.

### 8. Opruimen

```powershell
git switch main
git pull
git branch -d fix-omzet
```

Je lokale `main` heeft nu de gemergde wijziging, en de oude branch is weg (`-d` = *delete*).

### Werkt een agent mee?

Dan verandert de route niet. De agent mag op een branch werken en een PR voorbereiden. Jij leest de diff, draait de controle en bent eigenaar van wat er gemerged wordt.

## Veelvoorkomende meldingen

| Melding | Betekenis | Wat doe je |
| --- | --- | --- |
| `rejected ... (fetch first)` bij push | Op GitHub staan commits die jij nog niet hebt | `git pull`, daarna opnieuw `git push` |
| `CONFLICT (content)` bij pull of merge | Twee mensen veranderden dezelfde regel | Open het bestand, kies tussen `<<<<<<<` en `>>>>>>>` de juiste versie, verwijder de markeringen, dan `git add` en `git commit`. Vraag hulp als je twijfelt. |
| `Your branch is ahead of 'origin/main' by 1 commit` | Je hebt een commit die nog niet gepusht is | `git push` |
| Per ongeluk op `main` gecommit | Je wilde een branch | `git switch -c nieuwe-branch`: de commit gaat mee naar de nieuwe branch |

## Spiekbriefje

| Commando | Wanneer |
| --- | --- |
| `git status` | Altijd als eerste: wat is er veranderd? |
| `git diff` | Precies zien wat er veranderd is |
| `git add -A` + `git commit -m "..."` | Een stand vastleggen, bijvoorbeeld vóór je een agent iets laat wijzigen |
| `git restore <bestand>` | Een niet-vastgelegde wijziging weggooien |
| `git push` / `git pull` | Delen met GitHub / ophalen van GitHub |
| `git switch -c naam` | Nieuwe branch voor één taak |
| `gh pr create` | Pull request openen |
