## Osläppt – 2026-12-03: etapp B6, Kroppen & sinnena (R02-A01) enligt standard 2

Alla 42 befintliga moduler i *Kroppen & sinnena* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var 1 318 kontraktsfel, och alla är rättade.

- **Ämnesgrupper:**
  - *Kroppens yttre delar* och *Skelett & muskler* (403 fel)
  - *Inre organ* och *Syn, hörsel & känsel* (505 fel)
  - *Kroppens funktioner* och *Rörelser & kroppsliga uttryck* (410 fel)
- **Betydelser (K3/K4):** omkring 605 ordposter är inventerade mot SO, och 93 vanliga betydelser är nya. Vardagsbetydelsen visas först och den gamla betydelsen har fått etikett. Exempel:
  - *bål* (eld; visas först), *stel* (stämning), *hållning* (åsikt), *skelett* (husets stomme), *tyngdpunkt* (det viktigaste)
  - *pulsåder* (viktig väg), *lunga* (park), *nerv* (nerver; spänning), *blind för*, *döv för*, *eko* (bildligt), *sinne för*
  - *andas ut* (känna lättnad), *lättsmält* (lätt att förstå), *smittsam* (om känslor), *greppa* (förstå), *bulta* (på dörren; visas först)
  - Två exempel som visade fel betydelse är rättade (*beröra* om att röra vid, *fingertoppskänsla* i fingrarna).
- **Förklaringar (K5–K7):** omkring 255 B2-betydelser har fått kollokationer och ett andra exempel, och 46 abstrakta B1-ord har fått en kort förklaring. Förväxlingsord förklaras i `usageNote`, till exempel *leverfläck*/*födelsemärke*, *bäcken*/*höftben*, *finmotorik*/*grovmotorik*, *pulsåder*/*ven*/*blodkärl*, *synskadad*/*blind*, *lomhörd*/*hörselskadad*, *uttorkad*/*vätskebrist* och *blänga*/*snegla*. *demens* och *humörsvängning* fick en `synonyms`-länk eftersom förväxlingsordet inte klarar ordförrådskontrollen.
- **Beskrivningar:** alla 42 modulbeskrivningar säger nu vad eleven lär sig.
- **Fakta (K9):** strängen "Vardagsscen utan faktapåståenden." är borttagen. 23 moduler har strukturerade källor, framför allt 1177 (skelett och leder, korsband, hjärta, lungor, matsmältning, njurar, hjärnan, stroke, synfel, öroninflammation, tinnitus, sömn, hormoner, vaccin), Folkhälsomyndighetens råd om höga ljudnivåer och en metaanalys om vänsterhänthet.
- **Rättat i lästexterna och förklaringarna:** urinblåsans volym (3–4 dl, inte en halv liter), hjärtslag per dygn (räknat från 1177:s 60–80 slag i minuten), inkubationstiden för förkylning (ungefär ett dygn), fettleverns vanligaste orsak, och obelagda påståenden som att ett varv i blodomloppet tar en minut och att sömnlöshet är vanligt på sommaren.
- **Animationer (K10):** överämnet hade redan många animerade scener; tio bilder har fått ny rörelse (*röntga*, *gipsa*, *ägglossning*, *befruktning*, *hjärnblödning*, *avgifta*, *urinvägsinfektion*, *donera*, *vätskebalans*, *fortplantning*). Affischbilderna är oförändrade, så blindtesten gäller fortfarande. I `organs.ts` har två delade hjälpfunktioner fått rörelse i grenar som bara ett motiv använder; övriga motiv ritas byte för byte som förut.
- **Spärren:** "ord med animation" (473 → 235) och "poster med flera betydelser" (845 → 822) räknas bara för äldre moduler och sjönk därför; överämnet hade 238 animerade ord. Det är registrerat med `--allow-worse`. Sex mått blev bättre, till exempel "B2+ med ett exempel" (7 704 → 7 448).
