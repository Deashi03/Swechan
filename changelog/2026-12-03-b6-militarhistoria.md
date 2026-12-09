## Osläppt – 2026-12-03: etapp B6 + B7, Militärhistoria (R04-A02) enligt standard 2

Alla 42 moduler i *Militärhistoria* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var omkring 1 390 kontraktsfel, och alla är rättade. Språkgranskningen B7 gjordes i samma pass.

- **Ämnesgrupper:**
  - *Forntida krigföring* (cirka 205 fel) och *Medeltida slott & fästningar* (cirka 210 fel)
  - *Medeltida belägringar* (219 fel) och *Tidiga moderna arméer* (311 fel)
  - *Världskrigen* (208 fel) och *Modern krigföring* (233 fel)
- **Betydelser (K3/K4):** alla ägda poster är inventerade mot SO, och omkring 60 vanliga betydelser är nya. Exempel:
  - *klinga* (sågklinga), *trupp* (teater, idrott), *flank* och *reserv* (sport), *stigbygel* (i örat), *förfölja* (förtrycka; om tankar), *taktik* och *strategi* (i vardagen), *försörjning* (pengar att leva på)
  - *valv* (bankvalv), *uppföra* (teater och musik), *cistern* (på toalett), *bod* (liten affär), *befästa sin makt*
  - *smuggla* (ta med i hemlighet), *det finns en hake*, *hålla en hård lina*, *splittra* (en grupp), *kaliber* (bildligt), *avancera* (på jobbet)
  - *ingenmansland* och *minfält* (bildligt), *komma som en bomb*, *bunker* (golf), *flaskhals* (på en flaska, visas först), *stab* (i arbetslivet), *spaning* (polisen), *brandvägg* (i hus), *uppskjutning* (till senare)

  *läger* har `coreSense`. Glosor med två betydelser i samma definition är delade (*strategi*, *utkik*, *vakt*).
- **Förklaringar (K5–K7):** alla B2+-betydelser har kollokationer eller användningsuppgift och ett andra exempel, och de abstrakta B1-orden har en kort förklaring.
- **Beskrivningar och fakta:** alla 42 modulbeskrivningar säger vad eleven lär sig, och alla moduler med faktapåståenden har strukturerade källor. Påhittade berättelser är märkta som påhittade.
- **B7, rättat:**
  - Hopliterna kom från familjer med ”en del pengar” (texten sa ”lite pengar”). Legionärerna betalade mat och utrustning med en del av solden (Tacitus, *Annaler* 1.17).
  - Utan stigbyglar var det ”svårare att sitta kvar”. Teutoburgerskogen ligger i det som i dag är Tyskland.
  - Borggårdstexten motsade sig själv om var folket samlades. En belägrad fästning fick ”ibland” ge upp, inte ”ofta”.
  - Alesia belägrades av ”en känd ledare från Rom”, inte av en kung. Kalmar gav övertaget ”i hela området”.
  - Karl XII blev kung som fjortonåring (född juni 1682, kung april 1697), rättat i text, fråga, japansk förklaring och faktakälla. Musketörerna stod på sidorna om pikenerarna. De första kanonerna var ofta smidda.
  - Västfronten gick genom Belgien och Frankrike. Evakueringen i Storbritannien 1939 gällde omkring 1,5 miljoner människor, mest barn.
  - Krigets lagar är en del av folkrätten, inte samma sak. *Missil* är ett svenskt ord. MSB:s råd gäller nödförråd för minst en vecka. ”ett asymmetriskt krig” (böjning).
  - Japanska: rättade glosor och förklaringar som lade till uppgifter som saknas i svenskan (*falk*, *fälttecken*, *kastell*, *fällgaller*, *hoplit* m.fl.), läsningar 手榴弾＝しゅりゅうだん, 左派, 町中, 三日間.
  - Lemmat *förnödenheter* → *förnödenhet* (id oförändrat).
- **Animationer (K10):** 58 befintliga bilder har fått rörelse i `ancientWarfare.ts`, `castles.ts`, `sieges.ts`, `earlyArmies.ts`, `worldWars.ts` och `modernWarfare.ts`. Affischbilderna är oförändrade, så inga blindtest påverkas. Inga definitioner är omskrivna för att slippa K10.
- **Poster utanför R04:** bara `senseInventory`, kollokationer, andra exempel och några nya betydelser för betydelser som R04-A02 lär ut: *värva*, *läger*, *spärra*, *tillträde*, *befästa*, *höjd*, *isolerad*, *utfall*, *ladda*, *salva*, *genombrott*, *nätverk*.
- **Spärren:** "ord med animation" och "poster med flera betydelser" sjönk när modulerna lämnade äldre-omfånget; registrerat med `--allow-worse`. Övriga mått blev bättre.
