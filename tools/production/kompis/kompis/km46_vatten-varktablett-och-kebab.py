import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from km import *

# moved senses: rewritten so that they pass the vocabulary check of this module
set_sense('s.vätskeersättning.1', defSv='En dryck med salt och socker som man dricker när kroppen har förlorat mycket vätska.',
  explanation={'sv': 'Vätskeersättning är en dryck som hjälper kroppen att få tillbaka vatten och salter. Man använder den när man har kräkts eller haft ont i magen länge, särskilt för barn och gamla. Man kan köpa den som pulver eller som färdig dryck. Det är bättre än saft eller läsk, som har för mycket socker.',
    'ja': '{経口補水液|けいこうほすいえき}は、{体|からだ}が{水分|すいぶん}と{塩分|えんぶん}を{取|と}り{戻|もど}すのを{助|たす}ける{飲|の}み{物|もの}です。{吐|は}いたときや、{長|なが}くお{腹|なか}をこわしたときに、{特|とく}に{子|こ}どもやお{年寄|としよ}りに{使|つか}います。{粉|こな}のものと、そのまま{飲|の}めるものがあります。ジュースや{炭酸|たんさん}{飲料|いんりょう}は{砂糖|さとう}が{多|おお}すぎるので、こちらのほうが{適|てき}しています。'})
set_sense('s.värktablett.1', defSv='En tablett som man tar när man har ont någonstans, till exempel i huvudet.')
set_sense('s.återhämta-sig.1', defSv='Bli stark och må bra igen efter träning, sjukdom eller stress.')

E = [
x('Systembolaget', 'noun', 'B1',
  s('システムボラーゲット（{国営|こくえい}の{酒屋|さかや}）', 'Statens butiker i Sverige. Bara där kan man köpa vin och annan stark alkohol.',
    'スウェーデンの{国営|こくえい}の{酒屋|さかや}。ワインなどの{強|つよ}いお{酒|さけ}はここでしか{買|か}えない。',
    'Vi måste hinna till Systembolaget innan det stänger.', '{閉|し}まる{前|まえ}にシステムボラーゲットに{行|い}かなきゃ。',
    coll=['gå till Systemet', 'köpa vin på Systembolaget'], tags=['samhälle', 'fritid'],
    expl=('Vin och stark öl köper man bara på Systembolaget, inte i vanliga affärer. Man måste ha fyllt 20 och kunna visa leg. Systembolaget är stängt på söndagar och stänger tidigt på lördagar. I vanliga affärer finns bara svag öl och drycker utan alkohol. När man pratar säger man ofta bara Systemet.',
          '{強|つよ}いビール・ワイン・{蒸留酒|じょうりゅうしゅ}は、{普通|ふつう}の{店|みせ}ではなくシステムボラーゲットでだけ{買|か}えます。20{歳|さい}{以上|いじょう}で、{身分証|みぶんしょう}を{見|み}せる{必要|ひつよう}があります。{日曜日|にちようび}は{休|やす}みで、{土曜日|どようび}は{早|はや}く{閉|し}まります。{普通|ふつう}の{店|みせ}にあるのはアルコールの{弱|よわ}いビールとノンアルコール{飲料|いんりょう}だけです。{話|はな}し{言葉|ことば}では「Systemet」とよく{言|い}います。'),
    ex2=('Systembolaget har stängt på söndagar.', 'システムボラーゲットは{日曜日|にちようび}は{休|やす}みです。')),
  inv='SO'),
n('fyllo', 'ett fyllot fyllon fyllona', 'B2',
  s('{酔|よ}っぱらい', 'En person som är full, ofta så att han eller hon stör andra.',
    '{酔|よ}っていて、ほかの{人|ひと}に{迷惑|めいわく}をかけることも{多|おお}い{人|ひと}。',
    'Några fyllon sjöng högt på bussen.', '{何人|なんにん}かの{酔|よ}っぱらいがバスで{大声|おおごえ}で{歌|うた}っていました。',
    reg='informal', lab='vardagligt', coll=['ett riktigt fyllo', 'fyllon på stan'], tags=['fritid', 'samhälle'],
    expl=('Fyllo är ett vardagligt och lite elakt ord för en person som är full. Om andra säger det låter det hårt, men om man säger det om sig själv dagen efter är det ofta ett skämt. Berusad och packad beskriver hur någon är, men fyllo är ett ord för personen.',
          '「fyllo」は{酔|よ}っぱらった{人|ひと}を{指|さ}す、くだけた、{少|すこ}し{意地悪|いじわる}な{言葉|ことば}です。{他人|たにん}に{言|い}うときつく{聞|き}こえますが、{翌日|よくじつ}に{自分|じぶん}のことを{言|い}うなら{冗談|じょうだん}であることが{多|おお}いです。「berusad」「packad」は{状態|じょうたい}を{表|あらわ}す{形容詞|けいようし}で、「fyllo」は{人|ひと}を{表|あらわ}す{名詞|めいし}です。'),
    note=('Det låter hårt om andra. Säg det inte om en person som du inte känner.', '{他人|たにん}に{使|つか}うと{見下|みくだ}した{言|い}い{方|かた}になります。{知|し}らない{人|ひと}には{使|つか}いません。'),
    ex2=('Jag var ett riktigt fyllo i går, förlåt!', '{昨日|きのう}はひどい{酔|よ}っぱらいだった、ごめん！')),
  inv='SO'),
v('nyktra till', '1 nyktrar_till nyktrade_till nyktrat_till nyktra_till', 'B2',
  s('{酔|よ}いがさめる', 'Bli nykter igen efter att ha varit full.', '{酔|よ}っていた{状態|じょうたい}から、しらふに{戻|もど}る。',
    'Han satt på en bänk och nyktrade till.', '{彼|かれ}はベンチに{座|すわ}って{酔|よ}いをさましました。',
    reg='informal', lab='bli nykter', coll=['nyktra till lite', 'låta någon nyktra till'], frame='Han', tags=['hälsa', 'fritid'],
    expl=('Nyktra till tar tid: kroppen blir av med alkoholen långsamt, och kaffe eller en kall dusch hjälper inte så mycket. Nykter beskriver hur man är, men nyktra till är att man blir det. Man kan nyktra till och ändå få baksmälla dagen efter.',
          'アルコールが{体|からだ}から{抜|ぬ}けるのはゆっくりで、コーヒーや{冷|つめ}たいシャワーはあまり{効|き}きません。「nykter」は{状態|じょうたい}、「nyktra till」はその{状態|じょうたい}に{戻|もど}ることです。{酔|よ}いがさめても、{翌日|よくじつ}{二日酔|ふつかよ}いになることがあります。'),
    note=('Lite vardagligt. Det används mest om alkohol.', '{少|すこ}しくだけた{言|い}い{方|かた}で、ほとんどお{酒|さけ}について{使|つか}います。'),
    ex2=('Drick vatten och vänta tills du har nyktrat till.', '{水|みず}を{飲|の}んで、{酔|よ}いがさめるまで{待|ま}ちなさい。')),
  particle='till', inv='SO'),
v('skämmas', '2 skäms skämdes skämts skäms', 'A2',
  s('{恥|は}ずかしく{思|おも}う', 'Må dåligt för att man har gjort något dumt eller fel och tycker att andra ser ner på det.',
    'ばかなことや{悪|わる}いことをして、{人|ひと}にどう{思|おも}われるか{気|き}にして{嫌|いや}な{気持|きも}ちになる。',
    'Jag skäms över att jag glömde din födelsedag.', 'あなたの{誕生日|たんじょうび}を{忘|わす}れて、{恥|は}ずかしく{思|おも}っています。',
    coll=['skämmas över något', 'skämmas för något', 'du borde skämmas'], frame='Hon', order=1, tags=['känslor'],
    expl=('Man skäms när man har gjort något som man tycker är fel eller dumt, och andra har sett det. Du borde skämmas säger man när någon har gjort något dumt. Ångra är att man önskar att man inte hade gjort något; skämmas är känslan av att andra ser det.',
          '{自分|じぶん}が{間違|まちが}ったことや{恥|は}ずかしいことをしたと{思|おも}うときに「skämmas」と{言|い}います。「Du borde skämmas（{恥|は}を{知|し}りなさい）」は{誰|だれ}かがばかなことをしたときの{言葉|ことば}です。「ångra」は「しなければよかった」と{思|おも}うこと、「skämmas」は{人|ひと}に{見|み}られて{恥|は}ずかしいという{気持|きも}ちです。'),
    ex2=('Han skämdes och tittade ner i golvet.', '{彼|かれ}は{恥|は}ずかしくなって{床|ゆか}を{見|み}つめました。')),
  s('（{他人|たにん}のことで）{恥|は}ずかしくなる', 'skämmas för någon: må dåligt för det som en annan person gör, som om man själv hade gjort det.',
    '{他|ほか}の{人|ひと}のしていることを{見|み}て、{自分|じぶん}まで{恥|は}ずかしくなる。',
    'Jag skäms för min pappa när han dansar.', 'お{父|とう}さんが{踊|おど}ると、こっちが{恥|は}ずかしくなります。',
    lab='för någon annan', order=2, lv='B1', tags=['känslor'],
    note=('Med för: skämmas för någon.', '「skämmas för 〜（〜のことで{恥|は}ずかしくなる）」の{形|かたち}で{使|つか}います。')),
  inv=('SO', 1)),
]

words = ['s.alkoholfri.1', 's.Systembolaget.1', 's.kebab.1', 's.fyllo.1', 's.nyktra-till.1', 's.vätskeersättning.1', 's.värktablett.1', 's.återhämta-sig.1', 's.ångra.1', 's.skämmas.1']
reading = ('Söndag med Johan', [
  'På söndagen hälsar Elin på Johan i korridoren. Han ligger kvar i sängen och skäms. – Jag var ett riktigt fyllo i går, säger han. Jag dansade på bordet och sjöng hela natten.',
  '– Du behöver inte ångra något, säger Elin. Alla hade roligt. Men nu måste kroppen återhämta sig. Hon ger honom en stor flaska vatten och en värktablett.',
  '– Drick vätskeersättning också, det hjälper, säger hon. Johan dricker lite och mår snart bättre. Vid fyra har han nyktrat till.',
  '– Nu är jag hungrig, säger han. Ska vi köpa en kebab? De går ut och äter kebab på torget.',
  'På vägen hem går de förbi Systembolaget. Det är stängt, för det är söndag. – Bra, säger Johan och skrattar. I kväll blir det bara alkoholfri öl.'],
  [ch('q1', 'detail', 'Vad ger Elin till Johan först?', ['Vatten och en värktablett', 'En kebab', 'Kaffe och en bulle', 'Alkoholfri öl'],
      'Hon ger honom en stor flaska vatten och en värktablett.', '{水|みず}の{大|おお}きなボトルと{痛|いた}み{止|ど}めです。'),
   ch('q2', 'usage', 'Varför skäms Johan?', ['Han tycker att han var för full på festen', 'Han har glömt Elins födelsedag', 'Han har inte städat', 'Han kan inte dansa'],
      'Jag var ett riktigt fyllo i går, säger han.', '{昨日|きのう}ひどく{酔|よ}っぱらっていたと{思|おも}っているからです。'),
   tf('q3', 'inference', 'Johan kan köpa vin på Systembolaget på söndagen.', False,
      'Det är stängt, för det är söndag.', '{日曜日|にちようび}は{休|やす}みです。'),
   ch('q4', 'detail', 'När har Johan nyktrat till?', ['Vid fyra', 'På morgonen', 'Efter kebaben', 'På kvällen'],
      'Vid fyra har han nyktrat till.', '4{時|じ}ごろには{酔|よ}いがさめています。'),
   ch('q5', 'usage', 'Vad ska Johan dricka i kväll?', ['Öl utan alkohol', 'Vin', 'Bara kaffe', 'Läsk'],
      'I kväll blir det bara alkoholfri öl.', 'ノンアルコールビールだけです。')])
conv = ('Ni pratar om hur man tar hand om sig själv och om varandra efter en fest.',
  ['Vad äter eller dricker du när du har varit ute sent?', 'Har du skämts för något du har gjort på en fest?', 'Hur köper man alkohol i Japan? Vad tycker du om Systembolaget?', 'Är alkoholfri öl vanligt bland dina kompisar?'])
kmod('vatten-varktablett-och-kebab', '{水|みず}・{痛|いた}み{止|ど}め・ケバブ',
  'Hur man tar hand om sig själv och en kompis efter en fest, pratar om att må dåligt för det man gjorde och förstår hur man köper alkohol i Sverige.',
  'パーティーのあとに{自分|じぶん}や{友達|ともだち}の{世話|せわ}をし、したことを{恥|は}ずかしく{思|おも}う{気持|きも}ちを{話|はな}し、スウェーデンでのお{酒|さけ}の{買|か}い{方|かた}を{理解|りかい}できるようになります。',
  'B1', words, reading, conv, E,
  factSources=[('Vin, starköl och sprit säljs till kunder bara av Systembolaget, som ägs av staten; man måste ha fyllt 20 år.', 'Alkohollagen (2010:1622) 3 kap. 7 § och 5 kap.; systembolaget.se', 'årligen'),
               ('Systembolaget har stängt på söndagar.', 'systembolaget.se (öppettider)', 'årligen')])
