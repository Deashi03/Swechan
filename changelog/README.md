# Ändringslogg

En fil per release eller etapp (från 2026-11-19, kvalitetsplanen A7). Äldre historik står i arkivet `../CHANGELOG.md`.

- **Filnamn:** `ÅÅÅÅ-MM-DD-<kort-namn>.md`, t.ex. `2026-11-20-b1-typografi.md`. Filerna sorteras i tidsordning efter namnet.
- **Innehåll:** första raden `## <version> – ÅÅÅÅ-MM-DD: <rubrik>`, sedan punkter om vad som ändrats och varför. Skriv för en läsare som inte var med.
- **Regler:** skriv en ny fil, ändra aldrig en annan sessions fil (rätta i en ny fil om något var fel). Läs bara de filer du behöver – aldrig alla.
- Varje fil hör till en commit eller PR. Från 1.19 får varje sammanslagen uppdatering ett eget versionsnummer (1.19.1, 1.19.2 …), så *Osläppt* används inte längre. Lägg också en rad överst i `docs/VERSION_HISTORY.md`.
