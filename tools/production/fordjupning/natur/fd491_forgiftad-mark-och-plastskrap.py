import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.lakvatten.1',
    defSv='Vatten från regn som har runnit genom sopor eller förorenad mark och tagit med sig farliga ämnen.',
    defJa='ごみや{汚染|おせん}された{土|つち}を{通|とお}って{流|なが}れ、{有害|ゆうがい}な{物質|ぶっしつ}を{含|ふく}んだ{雨水|あまみず}。',
    examples=[{'sv': 'Lakvattnet från de gamla soporna samlas upp och renas.', 'ja': '{古|ふる}いごみからの{浸出水|しんしゅつすい}は{集|あつ}められて{浄化|じょうか}されます。'},
              {'sv': 'Lakvatten från fabriken rann ut i bäcken.', 'ja': '{工場|こうじょう}からの{浸出水|しんしゅつすい}が{小川|おがわ}に{流|なが}れ{出|で}ました。'}])
fix('s.förgifta.1', examples=[
    {'sv': 'Gifterna från fabriken förgiftade brunnen.', 'ja': '{工場|こうじょう}からの{毒|どく}が、{井戸|いど}を{汚染|おせん}しました。'},
    {'sv': 'Fåglarna blev förgiftade av bekämpningsmedel.', 'ja': '{鳥|とり}たちは{農薬|のうやく}で{中毒|ちゅうどく}になりました。'}])
fix('s.sanera.1', explanation={
    'sv': 'Att sanera betyder att man gör ett förorenat område rent igen. Ofta gräver man bort den förorenade jorden och kör den till en särskild plats där den inte kan skada någon. Man kan också sanera en byggnad, till exempel från mögel.',
    'ja': '「sanera」は、{汚染|おせん}された{場所|ばしょ}をまたきれいにすることです。よく、{汚染|おせん}された{土|つち}を{掘|ほ}り{出|だ}して、{害|がい}を{与|あた}えない{専用|せんよう}の{場所|ばしょ}に{運|はこ}びます。カビなどから{建物|たてもの}を「sanera」することもあります。'})
reading = ('Från gruvor till kläder', [
 'Människor har länge lämnat spår i marken. Vid gamla gruvor ligger ofta stora högar med gruvavfall, alltså sten och sand som blev över när man tog upp metallerna. Avfallet kan innehålla tungmetaller som långsamt sprids till vattnet runt omkring.',
 'I jordbruket har man använt bekämpningsmedel mot insekter, ogräs och svampar. Vissa av dem bryts ner snabbt, men andra kan ligga kvar i marken i många år. Förr använde man gifter som förgiftade fåglar och fiskar långt från åkrarna. I dag är de förbjudna i Sverige.',
 'När det regnar på en plats med gamla sopor eller på förorenad mark, rinner vattnet genom jorden och tar med sig farliga ämnen. Det kallas lakvatten. Om man inte samlar upp lakvattnet, kan det nå grundvattnet. Därför måste kommuner ofta sanera gamla platser: man gräver bort den förorenade jorden och renar vattnet.',
 'Ett nyare problem är plast. Plast bryts inte ner, utan delas bara i mindre och mindre bitar. Mycket plastskräp kommer från engångsplast, till exempel sugrör, muggar och plastflaskor som någon har slängt i naturen. I Sverige kan man lämna tillbaka plastflaskor och burkar i affären och få pengar, och därför hamnar färre av dem i naturen.',
 'Också kläder släpper ut plast. Fleece och många andra tyg är gjorda av konstfiber, som är en sorts plast. När man tvättar dem, lossnar små fibrer som följer med vattnet till reningsverket. En del av fibrerna kommer ut i sjöar och hav.'],
 [ch('q1', 'detail', 'Vad är gruvavfall enligt texten?', ['Sten och sand som blev över när man tog upp metallerna', 'Gamla maskiner från gruvan', 'Vatten från gruvan', 'Metaller som man säljer'],
     'Vid gamla gruvor ligger ofta stora högar med gruvavfall, alltså sten och sand som blev över när man tog upp metallerna.', '{鉱山廃棄物|こうざんはいきぶつ}とは、{金属|きんぞく}を{取|と}り{出|だ}したときに{残|のこ}った{石|いし}や{砂|すな}のことです。'),
  tf('q2', 'detail', 'Alla bekämpningsmedel bryts ner snabbt.', False,
     'Vissa av dem bryts ner snabbt, men andra kan ligga kvar i marken i många år.', 'すぐに{分解|ぶんかい}される{農薬|のうやく}もありますが、{何年|なんねん}も{土|つち}に{残|のこ}るものもあります。'),
  ch('q3', 'usage', 'Vad gör man när man sanerar en plats?', ['Man gräver bort den förorenade jorden och renar vattnet', 'Man bygger hus där', 'Man lägger mer sopor där', 'Man sprider bekämpningsmedel'],
     'Därför måste kommuner ofta sanera gamla platser: man gräver bort den förorenade jorden och renar vattnet.', '{浄化|じょうか}では、{汚染|おせん}された{土|つち}を{掘|ほ}り{出|だ}し、{水|みず}をきれいにします。'),
  ch('q4', 'inference', 'Varför hamnar färre plastflaskor i naturen i Sverige?', ['Man kan lämna tillbaka dem och få pengar', 'Det är förbjudet att köpa dem', 'De bryts ner snabbt', 'De görs av konstfiber'],
     'I Sverige kan man lämna tillbaka plastflaskor och burkar i affären och få pengar, och därför hamnar färre av dem i naturen.', 'スウェーデンではペットボトルや{缶|かん}を{店|みせ}に{返|かえ}すとお{金|かね}がもらえるので、{自然|しぜん}に{捨|す}てられるものが{少|すく}なくなります。'),
  tf('q5', 'detail', 'När man tvättar en fleecetröja kan små plastfibrer komma ut i vattnet.', True,
     'När man tvättar dem, lossnar små fibrer som följer med vattnet till reningsverket.', 'フリースなどを{洗|あら}うと、{小|ちい}さな{繊維|せんい}がとれて{水|みず}といっしょに{下水処理場|げすいしょりじょう}へ{流|なが}れていきます。')])
conv = ('Ni pratar om gifter i marken och om plast i vardagen.',
 ['Hur mycket engångsplast använder du på en vanlig dag?', 'Finns det ett system för att lämna tillbaka flaskor i Japan?',
  'Skulle du sluta köpa kläder av konstfiber för miljöns skull?', 'Vem ska betala när en gammal fabrik har förorenat marken?'])
fd(491, 'forgiftad-mark-och-plastskrap', 'Förorenad mark och plastskräp', '{汚染|おせん}された{土地|とち}とプラスチックごみ',
   'Lär dig förklara hur gifter från gruvor, jordbruk och sopor sprids i marken, hur man gör marken ren igen och varför plast blir ett problem i naturen.',
   '{鉱山|こうざん}や{農業|のうぎょう}、ごみからの{毒|どく}が{土|つち}の{中|なか}でどう{広|ひろ}がるか、{土|つち}をどうきれいにするか、そしてプラスチックがなぜ{自然|しぜん}の{中|なか}で{問題|もんだい}になるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['miljö', 'föroreningar'])
