## Osläppt – 2026-12-19: kapitelproven på stigen, kapitel per underämne

Produktägarens beslut 19 december (planen "Kapitelprov per underämne: nuläge och förutsägelse"): kapitelproven följer underämnena (Fysik, Religion & idéhistoria …) och ska finnas på stigen nu. Innehållet fylls på från 24 december.

- **Kapitel per underämne:** varje underämne (katalogens R..-A..) delas i round(n / 10) lika stora kapitel i den frysta ordningen utan fokus, där systemen turas om dag för dag. Det blir 220 kapitel i 51 underämnen, nästan alla med 9–11 moduler. Indelningen står still även med fokus och fri studie. Filen `src/content/data/tracks/chapters.json` skrivs av `npm run tracks:chapters` och kontrolleras i CI (`-- --check`). Logiken finns i `src/content/chapters.ts`.
- **Provet på stigen:** efter kapitlets sista modul står ett kapitelprov som ett eget stopp på alla ritade stigar (Kurser, Universitet och Grundsvenska). Det är låst tills kapitlets moduler är klara och blir gult när de är det. Stoppet öppnar `#/prov/<kapitel>`.
- **Provsidan** visar kapitlet, antalet ord och modulerna med Klar eller Kvar. Den säger att själva provet (ordfrågor, en längre text med läsfrågor och betyg A–F) läggs in senare. Inget sparas än, och ingenting spärras.
- **Markering på modulerna:** modulsidan och modulmenyn visar till exempel "Fysik · kap. 1 · modul 3 av 10".
- De gamla kapitlen (tio klara moduler, kistan, Urara-stunderna och det frivilliga kapitelprovet) är oförändrade tills beslutet om kistan (B7 i planen) är taget.
- Tester: `src/chapters.test.ts`. Typkontroll, alla 2 932 tester, bygget och e2e är gröna.
