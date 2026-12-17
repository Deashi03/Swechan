import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.utbrott.1', examples=[{'sv': 'Det har varit ett utbrott av influensa på skolan.', 'ja': '{学校|がっこう}でインフルエンザが{流行|りゅうこう}しました。'}])
fix('s.insjukna.1', synonyms=[{'senseId': 's.krasslig.1', 'relation': 'related'}], usageNote={'sv': 'Insjukna säger att sjukdomen börjar. Sjukdomsförlopp är hela vägen från början till slut.',
    'ja': 'insjukna は{病気|びょうき}が{始|はじ}まることを{表|あらわ}します。sjukdomsförlopp は{始|はじ}まりから{終|お}わりまでの{経過|けいか}{全体|ぜんたい}です。'})
fix('s.böld.1', defSv='Ett stort ställe på kroppen som har blivit tjockt och gör ont, och som kommer av en infektion.',
    examples=[{'sv': 'Många sjuka fick stora bölder på halsen eller under armarna.', 'ja': '{多|おお}くの{病人|びょうにん}の{首|くび}やわきの{下|した}に、{大|おお}きな{腫|は}れ{物|もの}ができました。'},
    {'sv': 'Bölden var röd och stor och gjorde mycket ont.', 'ja': 'その{腫|は}れ{物|もの}は{赤|あか}くて{大|おお}きく、とても{痛|いた}みました。'}],
    explanation={'sv': 'En böld är ett ställe under huden där det samlas var, alltså en gul vätska som kroppen gör vid en infektion. Den vanligaste sortens pest kallas böldpest, eftersom de sjuka fick stora bölder.',
    'ja': '「böld」は、{皮膚|ひふ}の{下|した}に{膿|うみ}、つまり{感染|かんせん}のときに{体|からだ}が{作|つく}る{黄色|きいろ}い{液体|えきたい}がたまったところです。いちばん{多|おお}い{種類|しゅるい}のペストは、{病人|びょうにん}に{大|おお}きな{腫|は}れ{物|もの}ができるので「böldpest（{腺|せん}ペスト）」と{呼|よ}ばれます。'})
fix('s.massgrav.1', explanation={'sv': 'En massgrav är en grav där man har lagt många döda samtidigt, ofta efter en stor olycka, en epidemi eller ett krig. Under digerdöden dog så många att det inte fanns tid eller plats att ge alla en egen grav.',
    'ja': '「massgrav」は、{大|おお}きな{事故|じこ}、{伝染病|でんせんびょう}、{戦争|せんそう}などの{後|あと}に、{多|おお}くの{死者|ししゃ}を{一度|いちど}に{葬|ほうむ}った{墓|はか}です。{黒死病|こくしびょう}のときには{死者|ししゃ}があまりに{多|おお}く、{一人一人|ひとりひとり}に{墓|はか}を{作|つく}る{時間|じかん}も{場所|ばしょ}もありませんでした。'})

reading = ('När pesten kom', [
 'Hösten 1347 kom ett utbrott av pest i hamnar i södra Europa. Sjukdomen följde med fartyg från hamn till hamn och spred sig snabbt över hela Europa.',
 'Pesten var mycket smittsam. Den kunde smitta både från djur och mellan människor. Den som insjuknade fick hög feber och ofta stora bölder på halsen eller under armarna. Många dog efter bara några dagar.',
 'År 1349 kom pesten till Norge med ett fartyg, och året efter drabbade den Sverige. Pesten härjade i flera år, både i städerna och på landet. Den drabbade fattiga och rika, unga och gamla.',
 'Dödligheten var mycket hög. Man tror att mellan en tredjedel och hälften av alla människor i Europa dog. I många städer dog så många på kort tid att man inte hann ge alla en egen grav. I stället lade man de döda i massgravar.',
 'För de överlevande förändrades livet. Många gårdar stod tomma, och det tog mer än hundra år innan det bodde lika många människor i Sverige som före pesten. Sjukdomen kom också tillbaka flera gånger under de följande hundra åren.',
 ], [
 ch('q1', 'detail', 'Hur spred sig pesten mellan länderna?', ['Med fartyg från hamn till hamn', 'Med fåglar', 'Genom vattnet i sjöarna', 'Med vinden'],
    'Sjukdomen följde med fartyg från hamn till hamn och spred sig snabbt över hela Europa.',
    'ペストは{船|ふね}に{乗|の}って{港|みなと}から{港|みなと}へ{広|ひろ}がりました。'),
 ch('q2', 'usage', 'Vad betyder det att pesten härjade i flera år?', ['Den spred sig och gjorde stor skada', 'Den försvann snabbt', 'Den var lätt att ta bort', 'Den fanns bara hos djur'],
    'Pesten härjade i flera år, både i städerna och på landet.',
    '「härja」は、{広|ひろ}がって{大|おお}きな{被害|ひがい}を{与|あた}えるという{意味|いみ}です。'),
 tf('q3', 'detail', 'Pesten kom till Sverige före Norge.', False,
    'År 1349 kom pesten till Norge med ett fartyg, och året efter drabbade den Sverige.',
    'ノルウェーが{先|さき}で、スウェーデンはその{翌年|よくねん}でした。'),
 tf('q4', 'inference', 'Det dog så många att man inte kunde ge alla en egen grav.', True,
    'I stället lade man de döda i massgravar.',
    '{死者|ししゃ}が{多|おお}すぎたので、{集団墓地|しゅうだんぼち}に{葬|ほうむ}りました。'),
 ch('q5', 'inference', 'Vad visar det att det tog mer än hundra år innan det bodde lika många i Sverige igen?', ['Att pesten dödade väldigt många', 'Att många flyttade till Norge', 'Att pesten bara fanns ett år', 'Att gårdarna var för små'],
    'Många gårdar stod tomma, och det tog mer än hundra år innan det bodde lika många människor i Sverige som före pesten.',
    '{人口|じんこう}が{元|もと}に{戻|もど}るのに100{年|ねん}{以上|いじょう}かかったことから、ペストでとても{多|おお}くの{人|ひと}が{亡|な}くなったことがわかります。'),
 ])
conv = ('Ni jämför pesten på 1300-talet med epidemier i vår tid.',
 ['Vad är likt och olikt mellan pesten och epidemier i dag?', 'Varför tror du att pesten spred sig så snabbt?',
  'Vad gör man i dag för att inte smitta andra när man är sjuk?', 'Hur skulle samhället förändras om många människor dog på kort tid?'])
fo(72, 'smitta-och-dod-under-pesten', 'Smitta och död under pesten', 'ペストの{感染|かんせん}と{死|し}',
   'Lär dig berätta hur pesten spred sig på 1300-talet, hur människor blev sjuka och vad den stora dödligheten betydde för dem som levde kvar.',
   '1300{年代|ねんだい}にペストがどのように{広|ひろ}がり、{人々|ひとびと}がどう{病気|びょうき}になったか、そして{多|おお}くの{死者|ししゃ}が{生|い}き{残|のこ}った{人々|ひとびと}にとって{何|なに}を{意味|いみ}したかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'medeltiden', 'sjukdom'],
   factSources=[('Pesten kom till hamnar i södra Europa (bland annat Messina på Sicilien) hösten 1347, nådde Norge (Bergen) 1349 och Sverige 1350. Mellan en tredjedel och hälften av Europas befolkning dog.', 'Nationalencyklopedin, artikeln digerdöden', 'aldrig'),
    ('Det dröjde mer än hundra år innan befolkningen i Sverige var lika stor som före pesten, och pesten återkom flera gånger under 1300- och 1400-talen.', 'Nationalencyklopedin, artiklarna digerdöden och pest', 'aldrig')])
