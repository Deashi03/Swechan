# Kompissvenska och Småord & sambandsord – ordlistor (etapp 7)

Underlag: `PLAN_BRIEF.md`. Utdata: `plan.json` = `{ "topics": [...], "modules": [...] }`. Varje modul har `subject`, `k`, `day`
(dagen i Vardag 1 enligt `vardag1/units.json`), `topic`, `slug`, `title`, `titleJa` och exakt tio `words`. Ett ord är antingen
`{"w": "s.x.n"}` (befintlig betydelse, flyttas fram) eller `{"w": "+lemma", pos, level, ja, text, label?, core?, sense?}`
(ny post; `sense` säger vilken betydelse modulen lär ut när lemmat har flera) eller `{"w": "+lemma#ny betydelse", …}`
(befintligt uppslagsord, ny betydelse). Alla 650 ord har körts mot ordboken (samma index som `senses.py`) och mot
`taken.txt`: inga dubbletter, ingen tagen betydelse, inga befintliga slugs.

## Siffror
- 65 moduler: Kompissvenska 47 (sju grupper: 7+7+7+6+7+7+6), Småord & sambandsord 18 (tre grupper: 6+7+5).
- 650 ord: **462 nya poster**, **12 nya betydelser** på befintliga uppslagsord, **176 befintliga betydelser flyttas fram**
  (ingen av dem är tagen i en tiomodul). 77 av orden är stavade som grundord (`core: true`), flest i Småord & sambandsord, där
  grundorden (*eftersom, därför, ändå, ofta, redan, tyvärr* …) är själva poängen.
- **Textord: 361** (Kompissvenska 183, Småord 178), bildord 289 (se slutet).

## Ordning
Modul k ligger på bestämd dag, så de enklaste och mest användbara temana kommer först: hälsa (k1, dag 3), *kul/skönt*
(k2), göra upp planer, säga ja/nej, *vad synd*, säga hej då, *ingen fara*, bli sen, tacka. Därefter småorden i samtalet,
slang, förstärkningsord, och sist studentlivet (k33–47) med de fula orden allra sist (k45 milda, k47 starka). I Småord
& sambandsord: *eftersom/därför* (k1, dag 6), *ofta/ibland*, *ganska/väldigt*, *fast/ändå*, *kanske/nog* … och de formella
sambandsorden sist (k16–18). Inom en modul går orden från vanligt och enkelt till mer speciellt.

## Avvikelser från den godkända planen
1. **47 moduler går inte att få med 1–2 moduler per deltema i sju grupper.** Fem teman med sex deltema vardera: tre teman
   får plats i en grupp (högst 7), två delas (högst 12 var) → högst 45. Jag har därför lagt till två deltema:
   *Gilla och inte gilla* (Reagera) och *Pank och studentrabatt* (Studentliv). Reagera och förstärka blev två grupper
   (T03 Reagera, T04 Förstärka och svära), liksom Studentliv (T06 kår, boende och plugg; T07 fika, fest och dagen efter).
   Småord & sambandsord: T03 *Tid och formell text* samlar tidsorden, de formella villkorsorden och de formella sambandsorden.
2. **Fyra titlar har bytts** eftersom titelorden redan lärs ut i en tiomodul:
   *Jaha, jaså och nja* → **Aha, ojdå och äsch** (jaha, jaså, nja i Vardag 1 n96, n99, n156);
   *Fast, ändå och däremot* → **Fast, ändå och trots att** (däremot i Studiesvenska);
   *Ofta, ibland och sällan* → **Ofta, ibland och nästan aldrig** (sällan tagen);
   *Ju, väl och nog* → **Ju, väl och visst** (nog behövs i Småords *Kanske, nog och säkert*, samma betydelse).
   *Tack för senast* och *Vi hörs* behåller titeln fast fraserna lärs ut i Vardag 1 (n73, n95); texterna får använda dem.
   I *Om, ifall och annars* är s.annars.1 (i annat fall) tagen, så modulen lär ut s.annars.2 (i övrigt).
3. Dubbla deltema har fått egna titlar på andra modulen (t.ex. *Haka på och chilla*, *Så att säga*, *Det suger och kämpa på*,
   *Dödstrött och pyttelite*, *Episkt och klockrent*, *Labb och slutspurt*, *Förfest och nachspiel*,
   *Vatten, värktablett och kebab*, *Så att och för att*, *Även om och i stället*, *Jämt och hela tiden*,
   *Först, sedan och till slut*, *Förutsatt att och såvida*, *Icke desto mindre och sålunda*). *Utbytesstudent och
   kursare* är andra modulen i *Nollning och kår* (studiestarten för en utländsk student).
4. Fula ord: k45 från mildast (*fy, herregud, gud, jösses, attans, tusan, sjutton, fasen, shit, skit*), k47 de starka
   (*svära, jäkla, jäklar, fan, fy fan, vad fan, jävla, jävlar, helvete, satan*). Inga nedsättande ord om grupper, inga
   sexuella ord.

## Osäkerheter
- **Etablerade men tveksamma som SAOL-uppslagsord:** *läget* (som egen fras för "hur är läget?"; alternativ: s.läge.2 +
  fras), *hörs* ("Hörs!"), *asgarva*, *svinkall*, *skitkul, skitsnygg, skitsvår, skitmycket, superviktig* (produktiva
  förleder – SAOL listar inte alla sammansättningar, men de hörs dagligen), *iaf* (chattförkortning, inte SAOL), *lol*,
  *nähä* (stavning; SAOL har *nähä*), *kör hårt*, *det suger*, *jag svär*, *snacka skit*, *kylskåpshylla, korridorsfest,
  korridorsrum, tentavecka, tentasal, pluggkompis, köpoäng, studentpub, kaffekassa* (genomskinliga sammansättningar).
- **Regionalt:** *gött* (väst/syd), *gasque* (Uppsala/Lund), *spex*; *nollning/fadder/overall* är rikssvenskt men
  traditionerna skiljer sig mellan lärosäten.
- **Homografer och ordklass:** *för, så, fast, om* (konjunktion) och *rätt* (adverb 'ganska') står som nya betydelser på
  befintliga uppslagsord eftersom ordboken har ett lemma med samma stavning (för = förstäv, så = så frön, fast = adj,
  rätt = maträtt). SAOL har dem som egna uppslagsord – det kan vara bättre att skapa egna poster. Samma sak för *kör*
  ("Kör!", från *köra*; befintlig post = sångkör) och *dom* (pronomen; befintlig post = domstolsbeslut). *fylla* är
  substantivet 'berusning' (*på fyllan*), inte grundverbet *fylla* – flaggat `core` bara för att stavningen är ett grundord.
  *sen* (vard. 'sedan', Kompissvenska k26) och *sedan* (Småord k14) är två poster med samma betydelse i olika stil.
- **Bild trots svordom:** *jäkla* och *jävla* är adjektiv i SAOL och får därför bild enligt regeln; det blir svårt att
  avbilda. Överväg att låta dem vara textord.
- **Betydelser att kontrollera vid modulskrivningen:** s.toastmaster.1 (definitionen gäller bröllop – fungerar för
  sittning men bör breddas), s.sur.3 (humör, 'sur') i *Det suger och kämpa på*, s.va.2/s.va.3 (två betydelser av *va* i
  två moduler; s.va.1 är tagen), s.visst.2, s.förresten.1/2 (båda betydelserna används, i Kompissvenska k18 och Småord
  k6), s.pigg.2 (*pigg på*), s.orka.2, s.gilla.2, s.gud.2, s.fan.1/2 (beundrare i *Gilla*, svordom i k47).
- **Grundord som modulord:** *kul* och *jobbig* m.fl. lärs ut på riktigt även om grundtexterna redan kan använda dem
  (*skön, tråkig, gärna, kompis, kille, tjej, plugga, dra, hinna, skål, skämmas, läsa*). De allra enklaste (*och, men,
  jag, hej, ja, nej*) är inte med.
- **Systembolaget** är ett egennamn (vard. *Systemet*); taget med eftersom ordet behövs i studentlivet, men det kan
  behöva behandlas som namn.

### Kompissvenska (R02-A07, 47 moduler)

- **T01 Hälsa och hänga** (あいさつと{遊|あそ}びの{約束|やくそく}) – 7 moduler
- **T02 Småord i samtalet** ({会話|かいわ}の{小|ちい}さなことば) – 7 moduler
- **T03 Reagera** ({反応|はんのう}する) – 7 moduler
- **T04 Förstärka och svära** ({強調|きょうちょう}と{悪|わる}いことば) – 6 moduler
- **T05 Slang och chatt** (スラングとチャット) – 7 moduler
- **T06 Studentliv: kår, boende och plugg** ({学生生活|がくせいせいかつ}：{学生会|がくせいかい}・{住|す}まい・{勉強|べんきょう}) – 7 moduler
- **T07 Studentliv: fika, fest och dagen efter** ({学生生活|がくせいせいかつ}：フィーカ・パーティー・{翌日|よくじつ}) – 6 moduler

| k | dag | grupp | titel | ord (s.… = befintlig betydelse, * = grundord) |
|---|---|---|---|---|
| 1 | 3 | T01 | Tja och läget | tja, hej på dig, läget, hur är det, allt bra, vad händer, inget särskilt, s.som-vanligt.1, s.länge-sedan-sist.1, hörru |
| 2 | 8 | T03 | Vad kul och vad skönt | kul, skön*, härlig, underbar*, toppen, kanon#vard. jättebra*, mums, äntligen*, vad bra, jippi |
| 3 | 13 | T01 | Hänga med och hitta på | s.hänga.3, s.vara-med.1, s.hitta-på.1, s.ses.1, s.träffas.1, ha tid, ska vi, s.bjuda-in.1, s.gå-ut.3, s.pigg.2 |
| 4 | 18 | T01 | Säga ja, nej och kanske | gärna*, låter bra, kör#vard. ja, då gör vi det, japp, nä, vi får se, s.kanske-en-annan-gång.1, helst inte, s.stå-över.1, absolut inte |
| 5 | 23 | T03 | Vad jobbigt och vad synd | jobbig*, vad synd, s.det-låter-jobbigt.1, tråkig*, trist, sorglig*, stackare, stackars, usch*, typiskt |
| 6 | 28 | T01 | Vi hörs | s.ses-snart.1, ha det, ha det gött, sköt om dig, puss, s.kram.1, s.kramas.1, s.höra-av-sig.1, hörs, kör hårt |
| 7 | 33 | T03 | Lugnt och ingen fara | s.det-är-lugnt.1, s.inga-problem.1, s.det-gör-inget.1, ingen stress, s.ta-det-lugnt.2, det spelar ingen roll, glöm det, det löser sig, inte hela världen, s.det-kvittar.1 |
| 8 | 38 | T01 | Bli sen och ställa in | s.ställa-in.1, s.boka-om.1, s.försova-sig.1, s.på-väg.1, hinna*, det kom något emellan, s.i-sista-minuten.1, s.skjuta-upp.1, s.sorry.1, s.lämna-återbud.1 |
| 9 | 43 | T01 | Tack för senast | tack för ikväll, tack för hjälpen, tack för det, tackar, s.tack-själv.1, s.det-var-så-lite.1, s.ingen-orsak.1, s.inget-att-tacka-för.1, jag bjuder, det var trevligt |
| 10 | 48 | T02 | Liksom och typ | liksom, typ*, eller nåt, eller så, och sånt, och grejer, du vet, på något sätt, sådär, eller vad |
| 11 | 53 | T01 | Haka på och chilla | s.umgås.1, s.kolla.2, s.chilla.1, haka på, vara på, hemmakväll, ta en öl, s.spontan.1, på stan, gå en sväng |
| 12 | 58 | T02 | Ju, väl och visst | ju*, väl*, s.visst.2, s.va.2, då*, minsann, förstås*, så klart, inte sant, antar jag |
| 13 | 63 | T03 | Najs, gött och schysst | najs, gött, schysst, s.lyx.1, gullig, s.mysa.1, s.smaskig.1, ljuvlig, vad fint, det var på tiden |
| 14 | 68 | T02 | Hålla med och tveka | precis*, exakt#interj. precis så*, verkligen*, där har du rätt, i och för sig, inte direkt, inte riktigt, s.både-och.1, s.tveka.1, s.tveksam.1 |
| 15 | 73 | T05 | Kille, tjej och polare | kille*, tjej*, kompis*, s.polare.1, snubbe, grabb, brorsa, syrra, farsa, morsa |
| 16 | 78 | T02 | Asså och ba | asså, ba, så här, seriöst, ärligt*, s.på-riktigt.2, vet du vad, kolla här, jag svär, helt enkelt |
| 17 | 83 | T03 | Det suger och kämpa på | s.kämpa-på.1, s.pinsam.1, s.sur.3, irriterande, störig, deppa, det suger, gnälla, s.hopplös.2, s.frustrerad.1 |
| 18 | 88 | T02 | Byta ämne | s.förresten.1, hur som helst, i alla fall, nåväl, som sagt, s.var-var-vi.1, en annan sak, nu när du säger det, på tal om, vad var det jag skulle säga |
| 19 | 93 | T03 | Sak samma och slappna av | skitsamma, sak samma, bry sig, s.lugna-ner-sig.1, s.slappna-av.1, s.oroa-sig.1, det händer, det är inget, hänga upp sig på, ingen panik |
| 20 | 98 | T02 | Så att säga | så att säga, på sätt och vis, vad heter det, vad ska man säga, grejen är att, det är så att, i princip, lite grann, mer eller mindre, i stort sett |
| 21 | 103 | T02 | Aha, ojdå och äsch | s.aha.1, ojdå, äsch, åh, hm, s.va.3, wow, nähä, aj, hoppla |
| 22 | 108 | T05 | Käk, bärs och stålar | käk, käka, s.macka.1, s.godis.1, snacks, bärs, stålar, spänn, kosing, deg#slang: pengar |
| 23 | 113 | T05 | Plugga, softa och dra | plugga*, softa, dra*, s.sticka.3, snacka, s.slappa.1, s.slöa.1, kolla in, palla, s.orka.2 |
| 24 | 118 | T03 | Gilla och inte gilla | s.gilla.2, digga, s.fan.1, s.favorit.1, s.inte-min-grej.1, avsky, s.äcklig.1, vidrig, överskattad, kass |
| 25 | 123 | T04 | Jätte, skit och as | jättebra, jättekul, jättemycket, skitbra, skitkul, skitsnygg, asgarva, s.himla.1, s.hemskt.1, svinkall |
| 26 | 128 | T05 | Nån, nåt och sen | nån, nåt, nånting, nånstans, sån, sen*, dom#pronomen, vard.: de, dem, mej, dej, sej |
| 27 | 133 | T04 | Grymt, sjukt och galet | grym, sjukt, galen, s.cool.1, häftig, ball, fett#slang: väldigt, vansinnig, magisk, otrolig |
| 28 | 138 | T05 | Förkortningar i chatten | lol, mvh, osv, pga, iaf, messa, s.chatta.1, s.posta.2, s.emoji.1, s.skärmdump.1 |
| 29 | 143 | T05 | Peppa, dissa och garva | s.garva.2, lajka, dissa, s.peppa.1, peppad, taggad, lacka, snacka skit, sno, s.glo.1 |
| 30 | 148 | T05 | Skämta och retas | skoja, s.reta.1, driva med, s.ironisk.1, s.sarkastisk.1, töntig, larvig, tönt, dryg, fånig |
| 31 | 153 | T04 | Dödstrött och pyttelite | s.dödstrött.1, urtråkig, pyttelite, s.jättestor.1, jättegod, stenrik, svindyr, skitsvår, superviktig, skitmycket |
| 32 | 158 | T04 | Episkt och klockrent | episk, brutal, legendarisk, klockren, suverän, mäktig, imponerande, makalös, snyggt, oslagbar |
| 33 | 163 | T06 | Nollning och kår | nollning, nolla#ny student under nollningen, fadder, kår, kårhus, overall#studentoverall, tygmärke, spex, s.sångbok.1, studentförening |
| 34 | 168 | T06 | Korridor och studentrum | s.korridor.2, studentrum, studentbostad, gemensamt kök, korridorsfest, s.tvättstuga.1, s.tvättid.1, arg lapp, kylskåpshylla, s.städdag.1 |
| 35 | 173 | T07 | Fika och lunchlåda | s.matlåda.1, micra, fikarum, fikapaus, s.kanelbulle.1, s.termos.1, s.matsäck.1, s.frysa-in.1, s.värma-upp.1, kaffekassa |
| 36 | 178 | T06 | Tentaplugg | tentaplugg, tentavecka, pluggkompis, s.kugga.1, s.skolka.1, skippa, s.energidryck.1, hinna ikapp, läsa*, s.klara.2 |
| 37 | 183 | T07 | Sittning och fest | sittning, s.toastmaster.1, snapsvisa, skål*, s.skåla.1, s.klädkod.1, s.mörk-kostym.1, s.långklänning.1, s.hålla-tal.1, bordsherre |
| 38 | 188 | T06 | Utbytesstudent och kursare | s.utbytesstudent.1, kursare, terminsstart, studentkort, studentpub, mingla, s.språkcafé.1, s.kulturkrock.1, s.uppehållstillstånd.1, gasque |
| 39 | 193 | T06 | Studentlägenhet och bostadskö | studentlägenhet, s.bostadskö.1, köpoäng, s.andrahandskontrakt.1, s.inneboende.1, möblerad, hyra ut, flytta in, s.dela-lägenhet.1, korridorsrum |
| 40 | 198 | T06 | Pank och studentrabatt | s.CSN.1, s.studielån.1, s.studiebidrag.1, s.studentrabatt.1, s.pank.1, s.sommarjobb.1, extrajobb, s.snål.1, knaper, s.ha-råd.1 |
| 41 | 203 | T06 | Labb och slutspurt | labb, labba, s.plugghäst.1, s.överstrykningspenna.1, kollegieblock, slutspurt, läsa in, tentasal, s.stressa.1, s.rätta.1 |
| 42 | 208 | T07 | Fikabröd och kakor | fikabröd, s.sju-sorters-kakor.1, s.kaffebryggare.1, havremjölk, s.kladdkaka.1, s.semla.1, chokladboll, s.lussekatt.1, s.prinsesstårta.1, mazarin |
| 43 | 213 | T07 | Förfest och nachspiel | s.förfest.1, efterfest, nachspiel, vickning, s.festa.1, s.dansgolv.1, s.krog.1, dra vidare, s.knytkalas.1, leg |
| 44 | 218 | T07 | Dagen efter | bakis, baksmälla, fylla*, packad, s.berusad.1, s.nykter.1, s.minneslucka.1, s.huvudvärk.1, s.sova-ut.1, s.ångest.2 |
| 45 | 223 | T04 | Fula ord att känna igen | fy, herregud, s.gud.2, jösses, attans, tusan, sjutton, fasen, shit, skit |
| 46 | 228 | T07 | Vatten, värktablett och kebab | fyllo, s.kebab.1, s.värktablett.1, s.vätskeersättning.1, nyktra till, s.återhämta-sig.1, s.ångra.1, s.alkoholfri.1, Systembolaget, skämmas* |
| 47 | 233 | T04 | Fan, jävlar och helvete | svära, jäkla, jäklar, s.fan.2, fy fan, vad fan, jävla, jävlar, helvete, satan |

### Småord & sambandsord (R02-A08, 18 moduler)

- **T01 Binda ihop** ({文|ぶん}をつなぐ) – 6 moduler
- **T02 Nyansera** (ニュアンスをつける) – 7 moduler
- **T03 Tid och formell text** ({時|とき}の{表現|ひょうげん}と{書|か}きことば) – 5 moduler

| k | dag | grupp | titel | ord (s.… = befintlig betydelse, * = grundord) |
|---|---|---|---|---|
| 1 | 6 | T01 | Eftersom och därför | eftersom*, därför*, därför att, varför*, för#konjunktion: eftersom*, så#konjunktion: och därför*, alltså*, det är därför, s.på-grund-av.1, s.tack-vare.1 |
| 2 | 14 | T02 | Ofta, ibland och nästan aldrig | ofta*, ibland*, s.oftast.1, s.för-det-mesta.1, vanligtvis, s.då-och-då.1, någon gång, nästan aldrig, varje gång, bruka* |
| 3 | 22 | T02 | Ganska, rätt och väldigt | ganska*, rätt#adverb: ganska*, väldigt*, riktigt, lite*, alldeles*, inte särskilt, s.inte-alls.1, tillräckligt, alltför |
| 4 | 30 | T01 | Fast, ändå och trots att | fast#konjunktion: men*, ändå*, trots att, trots*, fastän*, utan*, men ändå, trots allt, tvärtom*, oavsett* |
| 5 | 46 | T02 | Kanske, nog och säkert | kanske*, nog*, säkert*, troligen*, förmodligen, antagligen, s.knappast.1, tydligen, definitivt, garanterat |
| 6 | 54 | T01 | Dessutom och till exempel | dessutom*, till exempel, plus att, och så, till och med, inte bara, särskilt*, s.förresten.2, på köpet, förutom att |
| 7 | 62 | T02 | Redan, fortfarande och ännu | redan*, fortfarande*, ännu*, inte än, än så länge, inte längre, nyss, just nu, hittills, snart* |
| 8 | 70 | T03 | Medan, innan och tills | medan*, innan*, tills*, efter att, inte förrän, s.sedan-dess.1, ända tills, nu när, samtidigt som, så snart |
| 9 | 86 | T02 | Bara, också och även | bara*, också*, även*, inte heller, inte ens, åtminstone, just*, inte minst, bara för att, såväl som |
| 10 | 94 | T01 | Om, ifall och annars | om*, ifall, om inte, s.annars.2, s.tänk-om.1, utifall att, för säkerhets skull, om möjligt, bara om, om det behövs |
| 11 | 102 | T02 | Tyvärr och faktiskt | tyvärr*, faktiskt*, egentligen*, lyckligtvis, s.olyckligtvis.1, s.dessvärre.1, naturligtvis, som tur är, konstigt nog, tack och lov |
| 12 | 110 | T01 | Så att och för att | så att, för att, det är för att, på så sätt, så pass, ju desto, i och med att, göra att, s.orsaka.1, vilket* |
| 13 | 126 | T02 | Jämt och hela tiden | jämt, hela tiden, ständigt, emellanåt, titt som tätt, s.gång-på-gång.1, s.regelbundet.1, s.dagligen.1, nästan alltid, s.en-gång-om-dagen.1 |
| 14 | 134 | T03 | Först, sedan och till slut | först*, sedan*, till slut, så småningom, efteråt*, i början, s.ett-tag.1, plötsligt*, s.i-efterhand.1, s.först-och-främst.1 |
| 15 | 142 | T01 | Även om och i stället | även om, i stället, i stället för, trots det, s.antingen-eller.1, s.varken-eller.1, hellre än, utom*, eller också, oavsett om |
| 16 | 150 | T03 | Förutsatt att och såvida | förutsatt att, såvida, under förutsättning att, i annat fall, i den mån, vare sig, huruvida, i händelse av, såvitt, om än |
| 17 | 166 | T03 | Formella sambandsord | samt, därtill, vidare, likaså, ty, därav, till följd av, med anledning av, därigenom, därutöver |
| 18 | 174 | T03 | Icke desto mindre och sålunda | icke desto mindre, trots detta, i motsats till, på motsvarande sätt, alternativt, varpå, sålunda, i synnerhet, i övrigt, s.med-andra-ord.1 |

## Befintliga betydelser som flyttas fram

Ingen av dem finns i `taken.txt`. Kolumnen visar de äldre (icke-tio-)moduler som i dag lär ut betydelsen; i tiomodulsvägen kommer den nu tidigare.

| betydelse | ny modul | finns i dag i |
|---|---|---|
| s.som-vanligt.1 | kompissvenska k1 tja-och-laget | m.forseningar-och-trafikstorningar |
| s.länge-sedan-sist.1 | kompissvenska k1 tja-och-laget | m.halla-kontakten |
| s.hänga.3 | kompissvenska k3 hanga-med-och-hitta-pa | – |
| s.vara-med.1 | kompissvenska k3 hanga-med-och-hitta-pa | m.forklara-ett-spel |
| s.hitta-på.1 | kompissvenska k3 hanga-med-och-hitta-pa | m.planera-en-ledig-dag |
| s.ses.1 | kompissvenska k3 hanga-med-och-hitta-pa | m.boka-moten, m.landmarken-och-motesplatser |
| s.träffas.1 | kompissvenska k3 hanga-med-och-hitta-pa | m.boka-moten, m.landmarken-och-motesplatser |
| s.bjuda-in.1 | kompissvenska k3 hanga-med-och-hitta-pa | m.lara-kanna-nagon, m.att-planera-ett-hobbyevenemang |
| s.gå-ut.3 | kompissvenska k3 hanga-med-och-hitta-pa | – |
| s.pigg.2 | kompissvenska k3 hanga-med-och-hitta-pa | – |
| s.kanske-en-annan-gång.1 | kompissvenska k4 saga-ja-nej-och-kanske | m.avboja-vanligt |
| s.stå-över.1 | kompissvenska k4 saga-ja-nej-och-kanske | m.spelregler-och-turordning |
| s.det-låter-jobbigt.1 | kompissvenska k5 vad-jobbigt-och-vad-synd | m.stotta-nagon-i-kris |
| s.ses-snart.1 | kompissvenska k6 vi-hors | m.umgas-och-traffas |
| s.kram.1 | kompissvenska k6 vi-hors | m.lattnad-och-trygghet |
| s.kramas.1 | kompissvenska k6 vi-hors | m.att-bli-tillsammans, m.avstand-och-narhet |
| s.höra-av-sig.1 | kompissvenska k6 vi-hors | m.halla-kontakten, m.boka-moten, m.sjalvstandighet-hos-unga |
| s.det-är-lugnt.1 | kompissvenska k7 lugnt-och-ingen-fara | m.be-om-ursakt |
| s.inga-problem.1 | kompissvenska k7 lugnt-och-ingen-fara | m.be-om-en-tjanst |
| s.det-gör-inget.1 | kompissvenska k7 lugnt-och-ingen-fara | m.be-om-ursakt |
| s.ta-det-lugnt.2 | kompissvenska k7 lugnt-och-ingen-fara | – |
| s.det-kvittar.1 | kompissvenska k7 lugnt-och-ingen-fara | m.jamfora-alternativ |
| s.ställa-in.1 | kompissvenska k8 bli-sen-och-stalla-in | m.skjuta-upp-och-flytta-fram |
| s.boka-om.1 | kompissvenska k8 bli-sen-och-stalla-in | m.boka-och-andra-en-tid, m.boka-transport, m.bokningar-och-avbokningar |
| s.försova-sig.1 | kompissvenska k8 bli-sen-och-stalla-in | m.vakna-och-stiga-upp |
| s.på-väg.1 | kompissvenska k8 bli-sen-och-stalla-in | m.paket-och-sparning |
| s.i-sista-minuten.1 | kompissvenska k8 bli-sen-och-stalla-in | m.vakna-och-stiga-upp, m.boka-transport |
| s.skjuta-upp.1 | kompissvenska k8 bli-sen-och-stalla-in | m.skjuta-upp-och-flytta-fram, m.sakerhetsuppdateringar, m.huvudforhandling |
| s.sorry.1 | kompissvenska k8 bli-sen-och-stalla-in | m.be-om-ursakt |
| s.lämna-återbud.1 | kompissvenska k8 bli-sen-och-stalla-in | m.avboja-vanligt, m.bokningar-och-avbokningar |
| s.tack-själv.1 | kompissvenska k9 tack-for-senast | m.tacka-och-svara-pa-tack |
| s.det-var-så-lite.1 | kompissvenska k9 tack-for-senast | m.tacka-och-svara-pa-tack, m.be-om-hjalp |
| s.ingen-orsak.1 | kompissvenska k9 tack-for-senast | m.tacka-och-svara-pa-tack, m.be-om-hjalp |
| s.inget-att-tacka-för.1 | kompissvenska k9 tack-for-senast | m.tacka-och-svara-pa-tack |
| s.umgås.1 | kompissvenska k11 haka-pa-och-chilla | m.gemenskap-och-foreningsliv, m.utatriktad-och-reserverad |
| s.kolla.2 | kompissvenska k11 haka-pa-och-chilla | – |
| s.chilla.1 | kompissvenska k11 haka-pa-och-chilla | m.ungdomars-intressen |
| s.spontan.1 | kompissvenska k11 haka-pa-och-chilla | m.taoismens-begrepp, m.jazz-och-blues, m.abstrakt-maleri, m.planera-en-ledig-dag |
| s.visst.2 | kompissvenska k12 ju-val-och-visst | – |
| s.va.2 | kompissvenska k12 ju-val-och-visst | – |
| s.lyx.1 | kompissvenska k13 najs-gott-och-schysst | m.ekonomiska-prioriteringar, m.absolutism-och-hovliv |
| s.mysa.1 | kompissvenska k13 najs-gott-och-schysst | m.kvallsmat-och-nedvarvning |
| s.smaskig.1 | kompissvenska k13 najs-gott-och-schysst | m.beskriva-en-matratt |
| s.både-och.1 | kompissvenska k14 halla-med-och-tveka | m.ambivalens-och-kluvenhet, m.logiska-operatorer |
| s.tveka.1 | kompissvenska k14 halla-med-och-tveka | m.prova-klader |
| s.tveksam.1 | kompissvenska k14 halla-med-och-tveka | m.att-veta-och-tro, m.beslut-och-tvekan |
| s.polare.1 | kompissvenska k15 kille-tjej-och-polare | m.bekanta-och-vanner |
| s.på-riktigt.2 | kompissvenska k16 assa-och-ba | – |
| s.kämpa-på.1 | kompissvenska k17 det-suger-och-kampa-pa | m.ova-och-forbattras |
| s.pinsam.1 | kompissvenska k17 det-suger-och-kampa-pa | m.skam-och-skuld, m.tonar-och-pubertet |
| s.sur.3 | kompissvenska k17 det-suger-och-kampa-pa | – |
| s.hopplös.2 | kompissvenska k17 det-suger-och-kampa-pa | – |
| s.frustrerad.1 | kompissvenska k17 det-suger-och-kampa-pa | m.ilska-och-frustration |
| s.förresten.1 | kompissvenska k18 byta-amne | m.avbryta-och-ateruppta |
| s.var-var-vi.1 | kompissvenska k18 byta-amne | m.avbryta-och-ateruppta |
| s.lugna-ner-sig.1 | kompissvenska k19 sak-samma-och-slappna-av | m.losa-vardagliga-konflikter |
| s.slappna-av.1 | kompissvenska k19 sak-samma-och-slappna-av | m.soffor-och-fatoljer, m.lopningens-teknik |
| s.oroa-sig.1 | kompissvenska k19 sak-samma-och-slappna-av | m.radsla-och-oro |
| s.aha.1 | kompissvenska k21 aha-ojda-och-asch | m.forklaringar-och-exempel |
| s.va.3 | kompissvenska k21 aha-ojda-och-asch | – |
| s.macka.1 | kompissvenska k22 kak-bars-och-stalar | m.frukostmat-och-frukostvanor |
| s.godis.1 | kompissvenska k22 kak-bars-och-stalar | m.sota-och-syrliga-smaker, m.estrar |
| s.sticka.3 | kompissvenska k23 plugga-softa-och-dra | – |
| s.slappa.1 | kompissvenska k23 plugga-softa-och-dra | m.sportiga-vardagsklader |
| s.slöa.1 | kompissvenska k23 plugga-softa-och-dra | m.vila-och-avkoppling |
| s.orka.2 | kompissvenska k23 plugga-softa-och-dra | – |
| s.gilla.2 | kompissvenska k24 gilla-och-inte-gilla | – |
| s.fan.1 | kompissvenska k24 gilla-och-inte-gilla | m.rock-och-pop |
| s.favorit.1 | kompissvenska k24 gilla-och-inte-gilla | m.beskriva-en-matratt |
| s.inte-min-grej.1 | kompissvenska k24 gilla-och-inte-gilla | m.avboja-vanligt |
| s.äcklig.1 | kompissvenska k24 gilla-och-inte-gilla | m.beskriva-en-matratt |
| s.himla.1 | kompissvenska k25 jatte-skit-och-as | m.kanslors-styrkegrader |
| s.hemskt.1 | kompissvenska k25 jatte-skit-och-as | m.kanslors-styrkegrader |
| s.cool.1 | kompissvenska k27 grymt-sjukt-och-galet | m.att-beskriva-en-outfit |
| s.chatta.1 | kompissvenska k28 forkortningar-i-chatten | m.kundtjanst-och-support |
| s.posta.2 | kompissvenska k28 forkortningar-i-chatten | – |
| s.emoji.1 | kompissvenska k28 forkortningar-i-chatten | m.spraklig-forandring-i-nutid, m.sms-och-chatt, m.inlagg-och-kommentarer |
| s.skärmdump.1 | kompissvenska k28 forkortningar-i-chatten | m.netikett-och-digital-ton, m.manipulerade-bilder, m.digitala-konflikter, m.felmeddelanden-pa-webben, m.skarmar-och-upplosning, m.skrivbord-och-fonster |
| s.garva.2 | kompissvenska k29 peppa-dissa-och-garva | – |
| s.peppa.1 | kompissvenska k29 peppa-dissa-och-garva | m.att-uppmuntra-andra, m.tranare-och-ledare |
| s.glo.1 | kompissvenska k29 peppa-dissa-och-garva | m.blick-och-ogonkontakt |
| s.reta.1 | kompissvenska k30 skamta-och-retas | m.skolbarnets-vardag, m.syskon-och-kusiner |
| s.ironisk.1 | kompissvenska k30 skamta-och-retas | m.missforstand-i-text, m.kronikor-och-essaer |
| s.sarkastisk.1 | kompissvenska k30 skamta-och-retas | m.tonfall-och-betoning |
| s.dödstrött.1 | kompissvenska k31 dodstrott-och-pyttelite | m.trotthet-och-svaghet |
| s.jättestor.1 | kompissvenska k31 dodstrott-och-pyttelite | m.jamfora-storlekar |
| s.sångbok.1 | kompissvenska k33 nollning-och-kar | m.noter-och-pauser |
| s.korridor.2 | kompissvenska k34 korridor-och-studentrum | – |
| s.tvättstuga.1 | kompissvenska k34 korridor-och-studentrum | m.tvattstuga-och-tvattmaskiner |
| s.tvättid.1 | kompissvenska k34 korridor-och-studentrum | m.tvattstuga-och-tvattmaskiner |
| s.städdag.1 | kompissvenska k34 korridor-och-studentrum | m.lokalt-engagemang |
| s.matlåda.1 | kompissvenska k35 fika-och-lunchlada | m.hallbarhet-och-forvaring |
| s.kanelbulle.1 | kompissvenska k35 fika-och-lunchlada | m.gradda-och-baka |
| s.termos.1 | kompissvenska k35 fika-och-lunchlada | m.frukostmat-och-frukostvanor, m.eldning-och-matlagning-ute, m.varmeledning-och-isolering |
| s.matsäck.1 | kompissvenska k35 fika-och-lunchlada | m.skargardsutflykter, m.forskola-och-familjeliv, m.frukost-pa-morgonen |
| s.frysa-in.1 | kompissvenska k35 fika-och-lunchlada | m.skorda-och-forvara, m.hallbarhet-och-forvaring |
| s.värma-upp.1 | kompissvenska k35 fika-och-lunchlada | m.tillaga-och-servera |
| s.kugga.1 | kompissvenska k36 tentaplugg | m.prov-och-examina |
| s.skolka.1 | kompissvenska k36 tentaplugg | m.lektioner-och-raster |
| s.energidryck.1 | kompissvenska k36 tentaplugg | m.naring-och-kostvanor |
| s.klara.2 | kompissvenska k36 tentaplugg | – |
| s.toastmaster.1 | kompissvenska k37 sittning-och-fest | m.forlovning-och-brollop |
| s.skåla.1 | kompissvenska k37 sittning-och-fest | m.jubileum-och-firanden, m.matbordets-samtal |
| s.klädkod.1 | kompissvenska k37 sittning-och-fest | m.artighetsnormer-pa-resa, m.stil-och-tillfalle |
| s.mörk-kostym.1 | kompissvenska k37 sittning-och-fest | m.stil-och-tillfalle |
| s.långklänning.1 | kompissvenska k37 sittning-och-fest | m.klanningar-och-kostymer |
| s.hålla-tal.1 | kompissvenska k37 sittning-och-fest | m.forlovning-och-brollop |
| s.utbytesstudent.1 | kompissvenska k38 utbytesstudent-och-kursare | m.stipendier-och-utbyten |
| s.språkcafé.1 | kompissvenska k38 utbytesstudent-och-kursare | m.integration-och-sprakinlarning, m.bibliotekstjanster |
| s.kulturkrock.1 | kompissvenska k38 utbytesstudent-och-kursare | m.sociala-missforstand, m.kulturella-skillnader |
| s.uppehållstillstånd.1 | kompissvenska k38 utbytesstudent-och-kursare | m.uppehallstillstand, m.pass-och-resehandlingar, m.studera-utomlands |
| s.bostadskö.1 | kompissvenska k39 studentlagenhet-och-bostadsko | m.boendeformer-i-sverige, m.flytta-hemifran |
| s.andrahandskontrakt.1 | kompissvenska k39 studentlagenhet-och-bostadsko | m.flytta-hemifran |
| s.inneboende.1 | kompissvenska k39 studentlagenhet-och-bostadsko | m.1800-talets-urbanisering, m.boendeformer-i-sverige |
| s.dela-lägenhet.1 | kompissvenska k39 studentlagenhet-och-bostadsko | m.flytta-hemifran |
| s.CSN.1 | kompissvenska k40 pank-och-studentrabatt | m.studera-som-vuxen |
| s.studielån.1 | kompissvenska k40 pank-och-studentrabatt | m.studera-som-vuxen |
| s.studiebidrag.1 | kompissvenska k40 pank-och-studentrabatt | m.studera-som-vuxen |
| s.studentrabatt.1 | kompissvenska k40 pank-och-studentrabatt | m.biljetter-och-periodkort |
| s.pank.1 | kompissvenska k40 pank-och-studentrabatt | m.ekonomiskt-ansvar |
| s.sommarjobb.1 | kompissvenska k40 pank-och-studentrabatt | m.anstallningsformer, m.sjalvstandighet-hos-unga |
| s.snål.1 | kompissvenska k40 pank-och-studentrabatt | m.portioner-och-tillbehor |
| s.ha-råd.1 | kompissvenska k40 pank-och-studentrabatt | m.ekonomiska-prioriteringar, m.behova-och-vilja |
| s.plugghäst.1 | kompissvenska k41 labb-och-slutspurt | m.prov-och-examina |
| s.överstrykningspenna.1 | kompissvenska k41 labb-och-slutspurt | m.studieteknik |
| s.stressa.1 | kompissvenska k41 labb-och-slutspurt | m.talmodig-och-otalig |
| s.rätta.1 | kompissvenska k41 labb-och-slutspurt | m.gora-misstag, m.betyg-och-bedomning, m.overklaga-myndighetsbeslut |
| s.sju-sorters-kakor.1 | kompissvenska k42 fikabrod-och-kakor | m.gastfrihet-och-vardskap |
| s.kaffebryggare.1 | kompissvenska k42 fikabrod-och-kakor | m.frukostmat-och-frukostvanor, m.kaffebryggning |
| s.kladdkaka.1 | kompissvenska k42 fikabrod-och-kakor | m.mjukt-och-segt, m.dessertbakning |
| s.semla.1 | kompissvenska k42 fikabrod-och-kakor | m.mellanmal-och-fika |
| s.lussekatt.1 | kompissvenska k42 fikabrod-och-kakor | m.hogtidsmat-och-traditioner |
| s.prinsesstårta.1 | kompissvenska k42 fikabrod-och-kakor | m.mellanmal-och-fika |
| s.förfest.1 | kompissvenska k43 forfest-och-nachspiel | m.ungdomars-intressen |
| s.festa.1 | kompissvenska k43 forfest-och-nachspiel | m.elektronisk-dansmusik, m.grannar-och-storningar |
| s.dansgolv.1 | kompissvenska k43 forfest-och-nachspiel | m.elektronisk-dansmusik |
| s.krog.1 | kompissvenska k43 forfest-och-nachspiel | m.lokal-matkultur, m.japansk-mat-pa-svenska |
| s.knytkalas.1 | kompissvenska k43 forfest-och-nachspiel | m.umgas-och-traffas |
| s.berusad.1 | kompissvenska k44 dagen-efter | m.polisens-arbetsuppgifter |
| s.nykter.1 | kompissvenska k44 dagen-efter | m.baturer |
| s.minneslucka.1 | kompissvenska k44 dagen-efter | m.minnesforandringar |
| s.huvudvärk.1 | kompissvenska k44 dagen-efter | m.huvudvark-och-yrsel |
| s.sova-ut.1 | kompissvenska k44 dagen-efter | m.somnvanor |
| s.ångest.2 | kompissvenska k44 dagen-efter | – |
| s.gud.2 | kompissvenska k45 fula-ord-att-kanna-igen | – |
| s.kebab.1 | kompissvenska k46 vatten-varktablett-och-kebab | m.mat-fran-olika-varldsdelar |
| s.värktablett.1 | kompissvenska k46 vatten-varktablett-och-kebab | m.tabletter-och-kapslar |
| s.vätskeersättning.1 | kompissvenska k46 vatten-varktablett-och-kebab | m.ont-i-magen, m.salter |
| s.återhämta-sig.1 | kompissvenska k46 vatten-varktablett-och-kebab | m.motion-och-aterhamtning, m.aterhamta-sig-efter-bakslag |
| s.ångra.1 | kompissvenska k46 vatten-varktablett-och-kebab | m.be-om-ursakt, m.avsikt-och-handling, m.prova-klader, m.livsval-och-prioriteringar |
| s.alkoholfri.1 | kompissvenska k46 vatten-varktablett-och-kebab | m.restaurangmenyer |
| s.fan.2 | kompissvenska k47 fan-javlar-och-helvete | – |
| s.på-grund-av.1 | smaord k1 eftersom-och-darfor | m.skjuta-upp-och-flytta-fram |
| s.tack-vare.1 | smaord k1 eftersom-och-darfor | m.forklara-orsak-och-konsekvens |
| s.oftast.1 | smaord k2 ofta-ibland-och-nastan-aldrig | m.morgon-och-kvallsvanor, m.frekvens-och-fordelning |
| s.för-det-mesta.1 | smaord k2 ofta-ibland-och-nastan-aldrig | m.morgon-och-kvallsvanor |
| s.då-och-då.1 | smaord k2 ofta-ibland-och-nastan-aldrig | m.morgon-och-kvallsvanor |
| s.inte-alls.1 | smaord k3 ganska-ratt-och-valdigt | m.instamma-och-invanda |
| s.knappast.1 | smaord k5 kanske-nog-och-sakert | m.instamma-och-invanda |
| s.förresten.2 | smaord k6 dessutom-och-till-exempel | – |
| s.sedan-dess.1 | smaord k8 medan-innan-och-tills | m.fore-och-efter |
| s.annars.2 | smaord k10 om-ifall-och-annars | – |
| s.tänk-om.1 | smaord k10 om-ifall-och-annars | m.tankeexperiment |
| s.olyckligtvis.1 | smaord k11 tyvarr-och-faktiskt | m.nagot-gar-sonder |
| s.dessvärre.1 | smaord k11 tyvarr-och-faktiskt | m.avboja-vanligt |
| s.orsaka.1 | smaord k12 sa-att-och-for-att | m.forklara-orsak-och-konsekvens, m.orsak-och-nodvandighet, m.beskriva-ett-problem |
| s.gång-på-gång.1 | smaord k13 jamt-och-hela-tiden | m.beskriva-ett-problem |
| s.regelbundet.1 | smaord k13 jamt-och-hela-tiden | m.hobbyklubbar, m.dosering-och-intervall, m.sakerhetskopiering |
| s.dagligen.1 | smaord k13 jamt-och-hela-tiden | m.veckodagar-och-manader |
| s.en-gång-om-dagen.1 | smaord k13 jamt-och-hela-tiden | m.dosering-och-intervall |
| s.ett-tag.1 | smaord k14 forst-sedan-och-till-slut | m.tidsspann-och-varaktighet |
| s.i-efterhand.1 | smaord k14 forst-sedan-och-till-slut | m.fore-och-efter, m.att-beskriva-en-reseupplevelse |
| s.först-och-främst.1 | smaord k14 forst-sedan-och-till-slut | m.prioritera-uppgifter |
| s.antingen-eller.1 | smaord k15 aven-om-och-i-stallet | m.logiska-operatorer |
| s.varken-eller.1 | smaord k15 aven-om-och-i-stallet | m.ambivalens-och-kluvenhet |
| s.med-andra-ord.1 | smaord k18 icke-desto-mindre-och-salunda | m.forklaringar-och-exempel |

## Nya betydelser på befintliga uppslagsord (`+lemma#betydelse`)

- **kanon** – vard. jättebra (adjective, A2, 最高、すごくいい) i vad-kul-och-vad-skont. Befintliga: s.kanon.1.
- **kör** – vard. ja, då gör vi det (interjection, A2, よし、やろう、オッケー) i saga-ja-nej-och-kanske. Befintliga: s.kör.1, s.kör.2.
- **exakt** – interj. precis så (interjection, B1, まさにそれ) i halla-med-och-tveka. Befintliga: s.exakt.1.
- **deg** – slang: pengar (noun, B2, カネ) i kak-bars-och-stalar. Befintliga: s.deg.1.
- **dom** – pronomen, vard.: de, dem (pronoun, A2, 彼ら、それら（de/demの話しことば）) i nan-nat-och-sen. Befintliga: s.dom.1, s.dom.2.
- **fett** – slang: väldigt (adverb, B2, めっちゃ) i grymt-sjukt-och-galet. Befintliga: s.fett.1, s.fett.2.
- **nolla** – ny student under nollningen (noun, B1, 新入生) i nollning-och-kar. Befintliga: s.nolla.1, s.nolla.2.
- **overall** – studentoverall (noun, B1, （学生の）つなぎ) i nollning-och-kar. Befintliga: s.overall.1.
- **för** – konjunktion: eftersom (conjunction, A2, というのは、だって) i eftersom-och-darfor. Befintliga: s.för-noun.1.
- **så** – konjunktion: och därför (conjunction, A1, それで、だから) i eftersom-och-darfor. Befintliga: s.så-verb.1.
- **rätt** – adverb: ganska (adverb, B1, けっこう) i ganska-ratt-och-valdigt. Befintliga: s.rätt.1, s.rätt.2, s.rätt.3.
- **fast** – konjunktion: men (conjunction, A2, でも、〜けど) i fast-anda-och-trots-att. Befintliga: s.fast.1, s.fast.2, s.fast.3.

## Nya poster (`+lemma`)

Ordklass, nivå och japanska finns i plan.json. `sense` anger vilken betydelse modulen lär ut när lemmat har flera vanliga betydelser (posten ska ändå få alla vanliga). Grundord (`core: true`) är markerade med *.

- **kompissvenska** (310): tja (vard.), hej på dig (vard.), läget (vard.), hur är det, allt bra (vard.), vad händer (vard.), inget särskilt, hörru (vard.), kul (vard.), skön*, härlig, underbar*, toppen (vard.), mums (vard.), äntligen*, vad bra, jippi (vard.), ha tid, ska vi, gärna*, låter bra, japp (vard.), nä (vard.), vi får se, helst inte, absolut inte, jobbig* (vard.), vad synd, tråkig*, trist, sorglig*, stackare, stackars, usch*, typiskt (vard.), ha det (vard.), ha det gött (vard.), sköt om dig, puss, hörs (vard.), kör hårt (slang), ingen stress, det spelar ingen roll, glöm det, det löser sig, inte hela världen, hinna*, det kom något emellan, tack för ikväll, tack för hjälpen, tack för det, tackar (vard.), jag bjuder, det var trevligt, liksom (vard.), typ* (vard.), eller nåt (vard.), eller så (vard.), och sånt (vard.), och grejer (vard.), du vet (vard.), på något sätt, sådär (vard.), eller vad (vard.), haka på (vard.), vara på (vard.), hemmakväll, ta en öl, på stan (vard.), gå en sväng (vard.), ju*, väl*, då*, minsann, förstås*, så klart (vard.), inte sant, antar jag, najs (slang), gött (vard.), schysst (vard.), gullig, ljuvlig, vad fint, det var på tiden, precis*, verkligen*, där har du rätt, i och för sig, inte direkt, inte riktigt, kille* (vard.), tjej* (vard.), kompis* (vard.), snubbe (slang), grabb (vard.), brorsa (vard.), syrra (vard.), farsa (vard.), morsa (vard.), asså (vard.), ba (slang), så här (vard.), seriöst (vard.), ärligt* (vard.), vet du vad, kolla här (vard.), jag svär (vard.), helt enkelt, irriterande, störig (vard.), deppa (vard.), det suger (slang), gnälla (vard.), hur som helst, i alla fall, nåväl, som sagt, en annan sak, nu när du säger det, på tal om, vad var det jag skulle säga, skitsamma (vard.), sak samma, bry sig, det händer, det är inget, hänga upp sig på, ingen panik, så att säga, på sätt och vis, vad heter det, vad ska man säga, grejen är att (vard.), det är så att, i princip, lite grann, mer eller mindre, i stort sett, ojdå, äsch, åh, hm, wow (vard.), nähä (vard.), aj, hoppla, käk (slang), käka (vard.), snacks, bärs (slang), stålar (slang), spänn (slang), kosing (slang), plugga* (vard.), softa (slang), dra* (vard.), snacka (vard.), kolla in (vard.), palla (slang), digga (slang), avsky, vidrig, överskattad, kass (vard.), jättebra, jättekul, jättemycket, skitbra (vard.), skitkul (vard.), skitsnygg (vard.), asgarva (slang), svinkall (vard.), nån (vard.), nåt (vard.), nånting (vard.), nånstans (vard.), sån (vard.), sen* (vard.), mej (vard.), dej (vard.), sej (vard.), grym (vard.), sjukt (slang), galen, häftig (vard.), ball (vard.), vansinnig, magisk, otrolig, lol (slang), mvh, osv, pga, iaf (vard.), messa (vard.), lajka (slang), dissa (slang), peppad (slang), taggad (slang), lacka (slang), snacka skit (vard.), sno (vard.), skoja, driva med (vard.), töntig (vard.), larvig (vard.), tönt (vard.), dryg (vard.), fånig, urtråkig, pyttelite (vard.), jättegod, stenrik (vard.), svindyr (vard.), skitsvår (vard.), superviktig (vard.), skitmycket (vard.), episk (slang), brutal (slang), legendarisk, klockren (vard.), suverän, mäktig, imponerande, makalös, snyggt (vard.), oslagbar, nollning, fadder, kår, kårhus, tygmärke, spex, studentförening, studentrum, studentbostad, gemensamt kök, korridorsfest, arg lapp, kylskåpshylla, micra (vard.), fikarum, fikapaus, kaffekassa, tentaplugg (vard.), tentavecka, pluggkompis (vard.), skippa (vard.), hinna ikapp, läsa*, sittning, snapsvisa, skål*, bordsherre, kursare (vard.), terminsstart, studentkort, studentpub, mingla, gasque, studentlägenhet, köpoäng, möblerad, hyra ut, flytta in, korridorsrum, extrajobb, knaper (vard.), labb (vard.), labba (vard.), kollegieblock, slutspurt, läsa in, tentasal, fikabröd, havremjölk, chokladboll, mazarin, efterfest, nachspiel (vard.), vickning, dra vidare (vard.), leg (vard.), bakis (vard.), baksmälla, fylla* (vard.), packad (slang), fy, herregud (vard.), jösses (vard.), attans (vard.), tusan (vard.), sjutton (vard.), fasen (vard.), shit (slang), skit (svordom), fyllo (vard.), nyktra till, Systembolaget, skämmas*, svära, jäkla (svordom), jäklar (svordom), fy fan (svordom), vad fan (svordom), jävla (svordom), jävlar (svordom), helvete (svordom), satan (svordom)
- **smaord** (152): eftersom*, därför*, därför att, varför*, alltså*, det är därför, ofta*, ibland*, vanligtvis, någon gång, nästan aldrig, varje gång, bruka*, ganska*, väldigt*, riktigt, lite*, alldeles*, inte särskilt, tillräckligt, alltför, ändå*, trots att, trots*, fastän*, utan*, men ändå, trots allt, tvärtom*, oavsett*, kanske*, nog*, säkert*, troligen*, förmodligen, antagligen, tydligen, definitivt, garanterat (vard.), dessutom*, till exempel, plus att (vard.), och så, till och med, inte bara, särskilt*, på köpet, förutom att, redan*, fortfarande*, ännu*, inte än, än så länge, inte längre, nyss, just nu, hittills, snart*, medan*, innan*, tills*, efter att, inte förrän, ända tills, nu när, samtidigt som, så snart, bara*, också*, även*, inte heller, inte ens, åtminstone, just*, inte minst, bara för att, såväl som, om*, ifall, om inte, utifall att, för säkerhets skull, om möjligt, bara om, om det behövs, tyvärr*, faktiskt*, egentligen*, lyckligtvis, naturligtvis, som tur är, konstigt nog, tack och lov, så att, för att, det är för att, på så sätt, så pass, ju desto, i och med att, göra att, vilket*, jämt (vard.), hela tiden, ständigt, emellanåt, titt som tätt, nästan alltid, först*, sedan*, till slut, så småningom, efteråt*, i början, plötsligt*, även om, i stället, i stället för, trots det, hellre än, utom*, eller också, oavsett om, förutsatt att (formellt), såvida (formellt), under förutsättning att (formellt), i annat fall (formellt), i den mån (formellt), vare sig, huruvida (formellt), i händelse av (formellt), såvitt, om än (formellt), samt (formellt), därtill (formellt), vidare (formellt), likaså (formellt), ty (formellt), därav (formellt), till följd av (formellt), med anledning av (formellt), därigenom (formellt), därutöver (formellt), icke desto mindre (formellt), trots detta (formellt), i motsats till, på motsvarande sätt (formellt), alternativt (formellt), varpå (formellt), sålunda (formellt), i synnerhet (formellt), i övrigt

## Textord

Textord (förklaring + exempel i stället för bild) = allt som inte är substantiv, verb eller adjektiv: interjektioner, adverb, konjunktioner, prepositioner, pronomen, förkortningar och fraser.

- kompissvenska: 183 textord, 287 bildord
- smaord: 178 textord, 2 bildord