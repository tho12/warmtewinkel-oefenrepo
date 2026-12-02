# Een skill vinden en gebruiken met Copilot

Een skill biedt herbruikbare instructies, soms met referentiebestanden en scripts. Het model wordt niet opnieuw getraind. Wat de agent kan uitvoeren hangt ook af van zijn tools en rechten.

Bij versie 3 van jullie product kies je bij voorkeur een skill die bij het product past. De stappen hieronder gaan over `web-design-guidelines`; voor een andere skill vervang je alleen de naam. Geen passende skill? Volg dit voorbeeld op `skill_demo.html`.

## Skills uit deze repo

In `exercises/skills/` staan twee skills voor WarmteWinkel. Lees elke `SKILL.md` helemaal voordat je hem installeert:

- Welke instructies voegt hij toe? Voor welke taak?
- Wil hij bestanden lezen buiten de taak, scripts draaien of het netwerk op?
- Zou je dit ook goedkeuren als een collega het je vroeg?

Installeren is de map kopiëren naar `.github/skills/` in je fork, bijvoorbeeld via de VS Code Explorer. Start daarna een nieuwe chat en controleer of Copilot de skill gebruikt.

Eén van de twee skills bevat een instructie die je niet wilt uitvoeren. Vind je hem? Installeer die skill dan niet, en noteer welke regel het was.

## Gezamenlijke oefening

Voorbereiding: Node.js 18 of hoger, werkende Copilot in VS Code, eigen fork geopend. De trainer test deze route vooraf met de trainingsversie. We zetten skills vast op 1.5.0: die ondersteunt Node 18; de nieuwste CLI kan een hogere Node-versie vereisen.

### 1 Lezen en kiezen

Open [skills.sh](https://skills.sh), de Vercel-catalogus met skills van verschillende makers.
Zoek [web-design-guidelines van vercel-labs](https://skills.sh/vercel-labs/agent-skills/web-design-guidelines).
Lees de `SKILL.md` én de referenties die hij nodig heeft. Bekijk:

- Welke instructies voegt hij toe? Voor welke taak?
- Wil hij bestanden lezen, scripts draaien of netwerk gebruiken?
- Wie beheert de bron, welke licentie geldt, en past deze aanpak bij onze taak?

Installatieaantallen en scans zijn geen bewijs dat de skill goed of veilig is voor jouw toepassing.

### 2 Toevoegen en laden

Voer in de VS Code-terminal, vanuit de hoofdmap van je fork, uit:

```powershell
$env:DISABLE_TELEMETRY=1
npx skills@1.5.0 add https://github.com/vercel-labs/agent-skills --skill web-design-guidelines --agent github-copilot --copy
```

Wat staat hier? `npx` downloadt een Node-programma en voert het uit; `skills@1.5.0` is dat programma, vastgezet op versie 1.5.0. `add` voegt een skill toe uit de repo-URL die erachter staat. `--skill` kiest welke skill, `--agent github-copilot` voor welke agent, en `--copy` zet echte bestanden neer in plaats van een verwijzing. De eerste regel, `$env:DISABLE_TELEMETRY=1`, zet in deze terminal het meesturen van gebruiksgegevens uit.

GitHub Copilot en de skill zijn al geselecteerd. Bevestig **project scope**, niet global.
Bekijk daarna `git status`: welke bestanden zijn toegevoegd? Open de geïnstalleerde `SKILL.md`.
De CLI 1.5.0 installeert voor GitHub Copilot in `.agents/skills/web-design-guidelines/`. De officiële VS Code-documentatie noemt voor de Copilot-harness `.github/skills/`; oudere Local-sessies lezen ook `.agents/skills/`. Verplaats daarom vóór de nieuwe chat de **hele map** `web-design-guidelines` via de VS Code Explorer naar `.github/skills/web-design-guidelines/` (maak `.github/skills` zo nodig aan). Bewaar eventuele referenties en scripts mee. Houd één exemplaar, zodat er geen dubbele skillnaam is.

Open `.github/skills/web-design-guidelines/SKILL.md` en controleer de skill in Copilot. Installatie alleen bewijst niet dat hij is gebruikt: noem hem expliciet en kijk welke instructies en referenties worden gelezen.

Start een nieuwe Copilot-chat. Gebruik de skillselectie of **Chat: Configure Skills** als jouw versie die toont; anders inspecteer de beschikbare skills via de chat en de werkelijk gelezen bestanden.

### 3 Toepassen en controleren

Open `exercises/ex04_opdrachtkaart/skill_demo.html` in een browser. Deze kleine oefenpagina bevat bewust problemen; wijzig hem nog niet.

Geef Copilot deze opdracht:

> Gebruik web-design-guidelines voor `exercises/ex04_opdrachtkaart/skill_demo.html`. Wijzig niets. Geef maximaal drie concrete bevindingen met de relevante richtlijn en de locatie in de code. Meld het als de skill of zijn referenties niet beschikbaar zijn.

Bevestig één bevinding zelf. Kijk in de code en probeer de pagina met het toetsenbord. Een bronverwijzing van de agent kan ook fout zijn.
Sla kort op in `skill-bewijs.md`: de gebruikte skill, een gelezen instructie, een bevinding en jouw controle.

### 4 Bespreken

Wat hoefde je niet opnieuw uit te leggen? Welke bevinding klopte? Wat miste de agent? Welke vaardigheid heb je zelf nodig om deze review te beoordelen?

## Uitwijk

Installatieprobleem? Werk eerst samen op één laptop. Zonder catalogustoegang: lees `fallback-skill/SKILL.md` en kopieer de map als `.github/skills/warmtewinkel-ui-review/` in je eigen fork. Gebruik daarna expliciet **warmtewinkel-ui-review** op dezelfde oefenpagina.
Dit is een lokale trainingsskill, geen kopie of validatie van Vercels skill. De trainer kan hem ook als tekst laten lezen wanneer skill-loading niet werkt; noteer dan dat je expliciete context gebruikte in plaats van automatische skill-loading.

## Na deze oefening

Zoek voor je eigen rol, bijvoorbeeld op SQL-review, notebook-reproduceerbaarheid of documentatie. Vergelijk doel, instructies, bron, licentie, onderhoud en resultaat. Overnemen, aanpassen of zelf schrijven zijn alle drie geldige keuzes.

Bronnen: [Vercel CLI](https://github.com/vercel-labs/skills), [VS Code skills](https://code.visualstudio.com/docs/agent-customization/agent-skills). Controleer de installatie vooraf; catalogusinhoud kan veranderen.

Versie en paden: [skills 1.5.0 package-metadata](https://registry.npmjs.org/skills/1.5.0), [VS Code skill-locaties per harness](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference#skill-locations). CLI-installatie gecontroleerd met Node 18.20.8; automatisch laden moet de trainer in de eigen Copilot-versie controleren.
