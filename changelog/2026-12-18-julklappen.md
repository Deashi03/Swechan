## Osläppt – 2026-12-18: julklappen, rundturen och tipsen

Produktägarens beslut B2 i "Swechan: checklista dagen före julafton" och planen "Plan: julhälsning och rundtur i Swechan": inget nivåtest vid första starten, i stället en julhälsning följd av en rundtur som i ett spel.

- **Julhälsningen** (`ui/gift/GiftScreen.tsx`, `config/gift.ts`): första starten på julafton (24 december, svensk tid, oavsett telefonens tidszon) visar ett inslaget paket under fallande snö. Ett tryck lyfter locket, och animationen *tillsammans-julklapp* (Jonathan ger Urara en julklapp, från avatartråden) kommer fram med hälsningen på svenska och japanska. "Öppna din julklapp: Swechan" avslutar första starten utan nivåtest och startar rundturen. Andra dagar visas den vanliga välkomstskärmen.
- **Förhandsvisning:** Inställningar → Utvecklarverktyg → "Visa julhälsningen (förhandsvisning)" visar den vilken dag som helst och rör inte progressionen eller nivåtestet.
- **Rundturen** (`tour/steps.ts`, `tour/tourState.ts`, `ui/tour/TourOverlay.tsx`): 14 steg på de riktiga skärmarna. Skärmen mörknar utom det som visas, Jonathan står i en pratbubbla på svenska och japanska, och hon trycker själv på det som lyser: dagens pass, Dagens ord, sviten, Uraras meny, Kurser, Repetition, Ordboken och till sist Börja på första modulen. Platsen sparas i `meta.tour` (ingen ny Dexie-version), så en avbruten rundtur fortsätter där den var. "Hoppa över" finns i varje steg, och Inställningar → Studier → "Visa rundturen igen".
- **Tips första gången** (`tour/tips.ts`, `ui/tour/FirstTip.tsx`): efter rundturen förklarar fem tips i första modulen ordkortet, flervalsfrågan, skrivfrågan, hörfrågan och dra-frågan, ett tryck stänger dem för gott.
- **Testknapparna** är av som standard på en ny telefon (`devTools.ts`, beslut B10). På en telefon där de redan har ställts in behålls inställningen.
- **Tester:** `src/tour/tourState.test.ts`, `src/v119gift.test.tsx`; e2e går igenom paketet och hela rundturen på julafton med falsk klocka. Mät- och e2e-skripten tar sig förbi paketet (`skipFirstStart`).
- **Inte prövat:** på en riktig iPhone. Granskat i Chromium med iPhone 13-emulering.
