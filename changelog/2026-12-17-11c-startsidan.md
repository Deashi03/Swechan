## Osläppt – 2026-12-17: Startsidan som en rak Vardagssvenska-stig (etapp 11c, del 3)

Produktägarens modell från 16 december (`docs/TRACKS_PLAN_ETAPP11.md`, avsnitt 7): en stig för vardagssvenskan, och ett knapptryck på Universitetssvenska ger stigarna att välja mellan.

- **Stigen på startsidan visar bara Vardagssvenska**, rak upp genom mitten, med etiketterna omväxlande till vänster och höger. Universitetsmodulerna står inte längre på startsidan. Ordningen och dagarna är exakt desamma som förut: "Om 4 dagar" räknar fortfarande med universitetsdagarna emellan.
- **På en universitetsdag** står Urara vid nästa Vardagssvenska-modul, som är större, streckad och märkt "Nästa på stigen · I morgon". Dagens universitetsmodul syns i Dagens pass som förut.
- **Det blå kortet** överst öppnar Universitetssvenska med stigarna (Studiesvenska – Grundsvenska efter del 1 –, STEM, Humaniora, Samhälle), som i 1.14.
- **Dagens pass är oförändrat**, liksom "I morgon: …", som följer hela ordningen med båda systemen.
- **Kod:** `pathWindow` har ett nytt val `only` (ett system) och markerar `next` på systemets första kommande modul när dagens modul hör till det andra systemet; `PathView` tar emot `only`. Utan `only` är stigen med två sidor oförändrad.
- **Tester:** `src/v114-home.test.tsx` (4 tester: bara Vardagssvenska i ordning med samma dagar, universitetsdagen med "Nästa på stigen", oförändrat utan `only`, vyn rak och utan universitetsmoduler). E2e: stigen på startsidan har inga universitetsmoduler, på dag 3 väntar Urara vid nästa Vardagssvenska-modul, och det blå kortet öppnar stigarna.
