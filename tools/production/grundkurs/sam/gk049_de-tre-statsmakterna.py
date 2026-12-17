import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.grundlag.1', defSv='En av de viktigaste lagarna i ett land, som säger hur landet ska styras och vad folket har rätt till.')
fix('s.verkställande.1', explanation={
    'sv': 'Den verkställande makten genomför det som parlamentet har bestämt och styr landet i vardagen. Ordet används också om den högsta chefen i ett företag.',
    'ja': '「den verkställande makten（{行政権|ぎょうせいけん}）」は、{議会|ぎかい}が{決|き}めたことを{実行|じっこう}し、{日々|ひび}{国|くに}を{治|おさ}める{権力|けんりょく}です。この{言葉|ことば}は、{会社|かいしゃ}のいちばん{上|うえ}の{責任者|せきにんしゃ}（verkställande direktör、{社長|しゃちょう}）にも{使|つか}われます。'})
fix('s.domare.1', defSv='En person som bestämmer i en domstol hur lagen ska användas i ett fall.',
    defJa='{裁判所|さいばんしょ}で、ある{事件|じけん}に{法律|ほうりつ}をどう{当|あ}てはめるかを{決|き}める{人|ひと}。',
    usageNote={'sv': 'Domare kan också betyda en person som ser till att man följer reglerna i en match.',
               'ja': '「domare」は、{試合|しあい}でルールが{守|まも}られるようにする{人|ひと}、つまりスポーツの{審判|しんぱん}という{意味|いみ}にもなります。'})
fix('s.domare.2', defSv='En person som i en match ser till att man följer reglerna.',
    defJa='{試合|しあい}で、ルールが{守|まも}られるようにする{人|ひと}。')
fix('s.oberoende.1', explanation={
    'sv': 'Oberoende betyder att ingen annan kan bestämma över en. Enligt Sveriges grundlag får ingen, inte ens parlamentet, bestämma hur en domstol ska döma i ett visst fall. Man talar också om oberoende tidningar och oberoende forskare.',
    'ja': '「oberoende」は、ほかの{誰|だれ}にも{支配|しはい}されないという{意味|いみ}です。スウェーデンの{基本法|きほんほう}では、{議会|ぎかい}であっても、{裁判所|さいばんしょ}が{個々|ここ}の{事件|じけん}でどう{判断|はんだん}するかを{決|き}めてはいけないとされています。「oberoende tidningar（{独立系|どくりつけい}の{新聞|しんぶん}）」「oberoende forskare（{中立|ちゅうりつ}の{研究者|けんきゅうしゃ}）」のようにも{使|つか}います。'})
fix('s.oberoende.2', examples=[
    {'sv': 'Två kast med samma tärning är oberoende av varandra.', 'ja': '{同|おな}じサイコロを2{回|かい}{投|な}げるとき、その2{回|かい}は{互|たが}いに{独立|どくりつ}です。'},
    {'sv': 'Om man kastar två tärningar är kasten oberoende av varandra.', 'ja': 'サイコロを2つ{投|な}げるとき、その2つの{結果|けっか}は{互|たが}いに{独立|どくりつ}です。'}])
fix('s.valhemlighet.1', examples=[
    {'sv': 'Valhemligheten är viktig i ett fritt land.', 'ja': '{自由|じゆう}な{国|くに}では、{投票|とうひょう}の{秘密|ひみつ}は{大切|たいせつ}です。'},
    {'sv': 'Man röstar ensam för att skydda valhemligheten.', 'ja': '{投票|とうひょう}の{秘密|ひみつ}を{守|まも}るために、{一人|ひとり}で{投票|とうひょう}します。'}],
    explanation={'sv': 'Valhemligheten betyder att varje människa röstar i hemlighet. Ingen, inte ens familjen eller chefen, har rätt att se hur man röstar eller att få veta det. Därför röstar man ensam och lägger rösten i ett kuvert. Då kan alla rösta som de själva vill.',
                 'ja': '「valhemlighet」は、{一人一人|ひとりひとり}が{秘密|ひみつ}に{投票|とうひょう}できるという{原則|げんそく}です。{家族|かぞく}や{上司|じょうし}であっても、どう{投票|とうひょう}するかを{見|み}たり{知|し}ったりする{権利|けんり}はありません。そのため、{一人|ひとり}で{投票|とうひょう}し、{票|ひょう}を{封筒|ふうとう}に{入|い}れます。こうして{誰|だれ}もが{自分|じぶん}の{意思|いし}で{投票|とうひょう}できます。'})

reading = ('Tre delar av makten', [
 'Man brukar tala om tre statsmakter. Den lagstiftande makten stiftar lagarna. I Sverige är det riksdagen, landets parlament, som folket väljer i fria val. Valhemligheten gör att ingen annan får veta hur man har röstat.',
 'Den verkställande makten genomför besluten och styr landet varje dag. Den dömande makten är domstolarna. Där bestämmer domare om någon har brutit mot lagen. De dömer efter lagen och inte efter vad politikerna vill.',
 'I grundlagen står det hur makten ska fördelas. En grundlag är svårare att ändra än andra lagar. Där står det också att domstolarna ska vara oberoende. Ingen, inte ens parlamentet, får bestämma hur en domare ska döma i ett visst fall.',
 'I Sverige är statsmakterna ändå inte helt delade. Det är parlamentet som väljer vem som blir ledare för den verkställande makten. Om en majoritet i parlamentet säger att den inte längre vill ha ledaren, måste ledaren gå.',
 'I en diktatur finns det ingen riktig maktfördelning. Där kan domstolarna inte vara oberoende, eftersom diktatorn bestämmer över dem. Det blir lätt för makthavarna att göra som de vill.'],
 [ch('q1', 'detail', 'Vilken statsmakt stiftar lagarna?', ['Den lagstiftande makten', 'Den dömande makten', 'Den verkställande makten', 'Väljarna'],
     'Den lagstiftande makten stiftar lagarna.', '{法律|ほうりつ}を{作|つく}るのは{立法権|りっぽうけん}です。'),
  ch('q2', 'usage', 'Vilket ord passar? ”Den … makten genomför besluten och styr landet varje dag.”', ['verkställande', 'lagstiftande', 'dömande', 'oberoende'],
     'Den verkställande makten genomför besluten och styr landet varje dag.', '{決定|けってい}を{実行|じっこう}し、{毎日|まいにち}{国|くに}を{運営|うんえい}するのは{行政権|ぎょうせいけん}（den verkställande makten）です。'),
  tf('q3', 'detail', 'Parlamentet får bestämma hur en domare ska döma i ett visst fall.', False,
     'Ingen, inte ens parlamentet, får bestämma hur en domare ska döma i ett visst fall.', '{議会|ぎかい}であっても、{裁判官|さいばんかん}の{判断|はんだん}を{決|き}めることはできません。'),
  tf('q4', 'detail', 'I Sverige väljer parlamentet vem som blir ledare för den verkställande makten.', True,
     'Det är parlamentet som väljer vem som blir ledare för den verkställande makten.', 'スウェーデンでは、{議会|ぎかい}が{行政|ぎょうせい}のトップを{選|えら}びます。'),
  ch('q5', 'inference', 'Varför kan makthavarna i en diktatur göra som de vill?', ['Domstolarna är inte oberoende', 'Det finns för många domare', 'Grundlagen är för lång', 'Väljarna bestämmer för mycket'],
     'Där kan domstolarna inte vara oberoende, eftersom diktatorn bestämmer över dem.', '{独裁者|どくさいしゃ}が{裁判所|さいばんしょ}を{支配|しはい}しているので、{裁判所|さいばんしょ}は{独立|どくりつ}していられないからです。')])
conv = ('Ni pratar om hur makten är delad i Sverige och i Japan.',
 ['Vilka är de tre statsmakterna i Japan?', 'Varför ska domstolarna vara oberoende?',
  'Varför är det viktigt att ingen får veta hur man röstar?', 'Ska det vara svårt att ändra en grundlag? Varför?'])
gk(49, 'de-tre-statsmakterna', 'De tre statsmakterna', '{三権|さんけん}（{三|みっ}つの{国家権力|こっかけんりょく}）',
   'Lär dig hur makten i ett land delas mellan dem som stiftar lagar, dem som styr och domstolarna, och vad grundlagen säger om det.',
   '{国|くに}の{権力|けんりょく}が、{法律|ほうりつ}を{作|つく}る{人|ひと}、{国|くに}を{治|おさ}める{人|ひと}、{裁判所|さいばんしょ}の{間|あいだ}でどのように{分|わ}けられているか、そして{基本法|きほんほう}がそれについて{何|なに}を{定|さだ}めているかを{学|まな}びます。',
   'B2', reading, conv, tags=['politik', 'demokrati'],
   factSources=[('Riksdagen stiftar lag, och riksdagen röstar om statsministern.', 'Regeringsformen 1 kap. 4 § och 6 kap. (riksdagen.se)', 'årligen'),
                ('Ingen myndighet, inte heller riksdagen, får bestämma hur en domstol ska döma i ett enskilt fall.', 'Regeringsformen 11 kap. 3 § (riksdagen.se)', 'årligen'),
                ('En grundlag ändras genom två likadana beslut med ett riksdagsval emellan.', 'Regeringsformen 8 kap. 14 § (riksdagen.se)', 'årligen'),
                ('Om mer än hälften av riksdagens ledamöter förklarar att statsministern inte har riksdagens förtroende, ska statsministern entledigas.', 'Regeringsformen 13 kap. 4 § och 6 kap. 7 § (riksdagen.se)', 'årligen')])
