# Kapiteltexter (från 24 december)

En fil per kapitel, `<kapitel-id>.json` (t.ex. `R06-A03.1.json`), med formatet `ChapterText` i `src/content/chapterTexts.ts`:

```json
{ "chapterId": "R06-A03.1", "titleSv": "…", "paragraphs": ["…"], "questions": [{ "kind": "choice", "id": "q1", "focus": "detail", "promptSv": "…", "options": ["…"], "correctIndex": 0, "explanationSv": "…", "explanationJa": "…" }] }
```

Texten är 400–600 ord och har 8 läsfrågor (beslut B3). Den använder kapitlets ord och klarar ordförrådskontrollen vid provets plats i ordningen. Kapitlen och deras moduler står i `src/content/data/tracks/chapters.json`.
