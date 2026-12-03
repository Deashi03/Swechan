## Osläppt – 2026-12-03: etapp B6, Känslor & psykologi (R02-A03) enligt standard 2

Alla 42 befintliga moduler i *Känslor & psykologi* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var 2 269 kontraktsfel, det största antalet i något överämne, och alla är rättade.

- **Ämnesgrupper:**
  - *Grundkänslor* och *Känslornas nyanser* (699 fel)
  - *Tankar & mentala processer* och *Personlighet & temperament* (798 fel)
  - *Stress & återhämtning* och *Motivation & självbild* (772 fel)
- **Betydelser (K3/K4):** omkring 630 ordposter är inventerade mot SO, och 81 vanliga betydelser är nya. Vardagsbetydelsen visas först och den äldre betydelsen har fått etikett. Exempel:
  - *fatta* (förstå, fatta eld), *sörja* (för något), *förbannad* (förbaskad), *lycka* (tur), *blygsam* (liten), *kluven*, *svika* (om kroppen)
  - *fokus* (i kameran), *anta* (till en skola), *tolkning* (av en tolk), *reserverad* (bokad), *personlighet* (en känd person), *schema* (ritning), *flitig* (ofta)
  - *satsa* (i spel), *ge efter* (isen gav efter), *älta* (knåda), *tuff* (vardagligt: cool), *disciplin* (gren), *felsteg* (med foten)

  Tre glosor som hade två betydelser i samma glosa (*erinran*, *omedveten*, *stressa*) är delade.
- **Förklaringar (K5–K7):** omkring 260 betydelser har fått nya eller omskrivna förklaringar, de flesta korta förklaringar för abstrakta B1-ord. Omkring 230 B2-betydelser har fått kollokationer och en användningsnot med förväxlingsorden, och 327 har fått ett andra exempel.
- **Beskrivningar:** alla 42 modulbeskrivningar säger nu vad eleven lär sig.
- **Fakta (K9):** strängen "Vardagsscen utan faktapåståenden." är borttagen. Källorna är 1177 (fobier, ångest, minnesproblem, stress, var man söker hjälp), World Athletics (maratondistansen) och NE (jantelagen). Påståenden som inte går att belägga ("psykologer säger att …", viljestyrka som en "muskel", tystnadsplikt på stödlinjer) är omskrivna eller strukna.
- **Rättat:**
  - *jantelagen*: definitionen sa att "ingen har skrivit ner" den; Aksel Sandemose formulerade den 1933.
  - *autopilot.1* (flygplanet) hade exemplet "Jag körde hem på autopilot", som hör till den bildliga betydelsen.
  - Fasta figurer: i åtta lästexter var Max Aikos partner; nu är det Erik, och Eriks roll som Max kusin är bytt till Nils.
- **Animationer (K10):** 190 befintliga verb- och processbilder har fått rörelse i `emotions.ts`, `emotions2.ts`, `mind.ts`, `traits.ts`, `wellbeing.ts` och `growth.ts`. Affischbilderna är exakt desamma som förut (kontrollerat med `posterOf`).
- **Spärren:** "ord med animation" och "poster med flera betydelser" räknas bara för äldre moduler och sjönk därför. Det är registrerat med `--allow-worse`. Sex andra mått blev bättre.
