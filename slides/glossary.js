// Begrippenlijst: tooltips in het deck + appendix-slides. Bewerk hier.
window.WW_TERMS = [
{
"term": "Transformer",
"re": "transformer",
"def": "De bouw van bijna elk modern taalmodel (2017): tientallen lagen met attention en kleine neurale netwerken, alle tokens tegelijk verwerkt."
},
{
"term": "Activatiefunctie",
"re": "activatiefunctie",
"def": "Kleine functie in elk neuron die de gewogen som buigt, bijvoorbeeld ReLU of sigmoid. Zonder die knik leert een netwerk alleen rechte lijnen."
},
{
"term": "Backpropagation",
"re": "backpropagation",
"def": "Van achter naar voren terugrekenen hoeveel elk gewicht aan de fout bijdroeg, zodat je weet welke kant je het moet bijstellen."
},
{
"term": "Attention",
"re": "attention",
"def": "Kern van de transformer: elk token bepaalt hoeveel aandacht het geeft aan alle andere tokens in de tekst."
},
{
"term": "Grounding",
"re": "grounding",
"def": "Een antwoord laten steunen op een bron die je kunt controleren, zoals een document of een query, in plaats van op wat het model uit zijn training haalt."
},
{
"term": "Knowledge graph",
"re": "knowledge graphs?",
"def": "Legt dingen en hun relaties vast, zoals klant → plaatst → order. Zegt niet vanzelf wat iets betekent of wat mag."
},
{
"term": "Ontologie",
"re": "ontologie",
"def": "Een gedeeld model van een organisatie: welke dingen er zijn, wat ze betekenen, hoe ze samenhangen en welke acties mogen."
},
{
"term": "API",
"re": "API'?s?",
"def": "Een manier waarop programma's met elkaar praten: jij stuurt een verzoek (JSON), je krijgt een antwoord terug."
},
{
"term": "API-key",
"re": "API-keys?",
"def": "Het wachtwoord van je programma bij een provider. Hoort nooit in code of in een commit."
},
{
"term": "Agent",
"re": "agents?(?!\\.md)",
"def": "Een LLM met tools in een loop: het model kiest een actie, jouw code voert die uit, het resultaat gaat terug, tot het klaar is."
},
{
"term": "AGENTS.md",
"re": "AGENTS\\.md",
"def": "Bestand met vaste projectregels dat een coding agent aan het begin van elke sessie leest."
},
{
"term": "Aansluitcontrole",
"re": "aansluitcontroles?",
"def": "Controle of een uitkomst klopt met de bron: aantallen, sommen, unieke sleutels."
},
{
"term": "Batch-API",
"re": "batch(-API)?",
"def": "Veel verzoeken tegelijk insturen en het antwoord later ophalen. Trager, maar vaak de helft goedkoper."
},
{
"term": "BM25",
"re": "BM25",
"def": "Klassiek zoekalgoritme dat teksten scoort op overeenkomende woorden, met extra gewicht voor zeldzame woorden."
},
{
"term": "Branch",
"re": "branch(es)?",
"def": "Een eigen kopie van de code (of data) waarop je veilig kunt werken zonder de hoofdlijn te raken."
},
{
"term": "Cascade",
"re": "cascade",
"def": "Eerst een klein, goedkoop model; alleen bij twijfel of een mislukte controle door naar een groot model."
},
{
"term": "Chunk",
"re": "chunks?",
"def": "Een stuk van een document. RAG knipt documenten in chunks zodat alleen de relevante stukken in de prompt komen."
},
{
"term": "CI",
"re": "CI",
"def": "Continuous integration: bij elke wijziging draaien automatisch de tests. Rood = niet mergen."
},
{
"term": "Commit",
"re": "commits?",
"def": "Een vastgelegde versie van je wijzigingen in git. Altijd terug te draaien."
},
{
"term": "Context window",
"re": "context window",
"def": "Hoeveel tokens het model in één keer kan zien: prompt, geschiedenis en antwoord samen."
},
{
"term": "Context rot",
"re": "context rot",
"def": "Te veel of verouderde context maakt een agent slechter, niet beter."
},
{
"term": "Deterministisch",
"re": "deterministisch",
"def": "Altijd dezelfde uitkomst bij dezelfde invoer, zoals een regel, regex of SQL-query. Het tegenovergestelde van een LLM."
},
{
"term": "Diff",
"re": "diffs?",
"def": "Het overzicht van wat er in een wijziging precies veranderd is: welke regels erbij en eraf."
},
{
"term": "Drift",
"re": "drift",
"def": "Kwaliteit die langzaam verandert, bijvoorbeeld omdat de data of het model verandert."
},
{
"term": "Embedding",
"re": "embeddings?",
"def": "Tekst omgezet in een reeks getallen. Teksten met een vergelijkbare betekenis liggen dicht bij elkaar."
},
{
"term": "Eval",
"re": "evals?",
"def": "Een test voor een LLM-systeem: vaste vragen met verwacht gedrag, inclusief moeilijke gevallen."
},
{
"term": "Fixture",
"re": "fixtures?",
"def": "Opgeslagen voorbeeldantwoord, zodat een oefening of test ook zonder internet werkt."
},
{
"term": "Function calling",
"re": "function calling|tool calls?|tool calling",
"def": "Het model vraagt jouw code om een tool te draaien met bepaalde argumenten. Het voert zelf niets uit."
},
{
"term": "Gateway",
"re": "gateways?",
"def": "Eén API waarachter veel modellen van verschillende makers zitten."
},
{
"term": "Gradient descent",
"re": "gradient descent",
"def": "Leren door elk gewicht steeds een klein stapje te verschuiven in de richting die de fout kleiner maakt."
},
{
"term": "Guardrail",
"re": "guardrails?",
"def": "Een vangrail: controle of begrenzing die voorkomt dat een fout schade doet."
},
{
"term": "Hallucinatie",
"re": "hallucinaties?",
"def": "Een overtuigend maar verzonnen antwoord."
},
{
"term": "Latency",
"re": "latency",
"def": "Wachttijd: hoe lang het duurt voor het antwoord er is."
},
{
"term": "LLM",
"re": "LLM'?s?",
"def": "Large language model: een neuraal netwerk dat steeds het volgende token voorspelt."
},
{
"term": "MCP",
"re": "MCP(-servers?)?",
"def": "Model Context Protocol: open standaard om tools en databronnen aan een agent te koppelen."
},
{
"term": "Merge",
"re": "merge(n|t)?",
"def": "Een goedgekeurde wijziging samenvoegen met de hoofdlijn."
},
{
"term": "Open-weight",
"re": "open-weight",
"def": "De gewichten van het model zijn te downloaden: je kunt het zelf draaien."
},
{
"term": "Orakel",
"re": "orakel",
"def": "Een bekend-goede bron om uitkomsten mee te vergelijken, zoals een bestaande compiler of de brontabel."
},
{
"term": "Plan mode",
"re": "plan mode",
"def": "De agent maakt eerst een plan zonder iets te wijzigen; jij keurt goed voor hij uitvoert."
},
{
"term": "Prompt caching",
"re": "prompt caching",
"def": "De provider onthoudt een vast begin van je prompt; herhaalde tokens zijn dan goedkoper."
},
{
"term": "Prompt injection",
"re": "prompt injection|injection|injectie",
"def": "Verborgen instructies in gelezen tekst (ticket, document, webpagina) die het model probeert te volgen."
},
{
"term": "Pull request",
"re": "pull requests?|PR'?s?",
"def": "Voorstel om een branch samen te voegen. Hier vindt de review plaats."
},
{
"term": "RAG",
"re": "RAG",
"def": "Retrieval-augmented generation: eerst relevante stukken opzoeken, die meegeven in de prompt, antwoorden met bron."
},
{
"term": "Rate limit",
"re": "rate limits?",
"def": "Maximum aantal verzoeken of tokens per minuut of dag bij een provider."
},
{
"term": "recall@3",
"re": "recall@\\d|recall@k",
"def": "Bij hoeveel van de testvragen staat het juiste stuk in de top 3 van de zoekresultaten?"
},
{
"term": "Retry",
"re": "retries|retry",
"def": "Een mislukt verzoek na even wachten opnieuw proberen."
},
{
"term": "Sandbox",
"re": "sandbox",
"def": "Afgeschermde omgeving waarin een agent niets kan beschadigen buiten die omgeving."
},
{
"term": "Secret",
"re": "secrets?",
"def": "Een wachtwoord of key die je beheert buiten de code, bijvoorbeeld in een vault of als GitHub-secret."
},
{
"term": "Skill",
"re": "skills?",
"def": "Map met instructies (SKILL.md) en eventueel scripts die een agent pas laadt als hij relevant is."
},
{
"term": "Structured output",
"re": "structured output",
"def": "Het model antwoordt in een vast formaat, meestal JSON, zodat code het kan verwerken."
},
{
"term": "Subagent",
"re": "subagents?",
"def": "Een agent die een deeltaak doet in een eigen, schone context, eventueel met een kleiner model."
},
{
"term": "Sycofantie",
"re": "sycofantie",
"def": "Het model geeft je gelijk omdat dat waarschijnlijk is, niet omdat je gelijk hebt."
},
{
"term": "Temperature",
"re": "temperature",
"def": "Hoe willekeurig het model kiest. Laag = voorspelbaar, hoog = gevarieerder en vaker onzin."
},
{
"term": "Token",
"re": "tokens?",
"def": "Het stukje tekst waarmee een model rekent: een woord of deel van een woord. Je betaalt per token."
},
{
"term": "Trace",
"re": "traces?",
"def": "Vastgelegd verloop van een agent: welke stappen, welke tool calls, hoeveel tokens en tijd."
},
{
"term": "Vault",
"re": "vault",
"def": "Beveiligde opslag voor secrets."
},
{
"term": "Vendor lock-in",
"re": "vendor lock-in",
"def": "Zo afhankelijk van één leverancier dat overstappen duur wordt."
}
];
