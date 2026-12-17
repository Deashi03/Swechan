import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# s.division.2 (från m.stridsvagnar-och-mekanisering): förklaringen utan armé. Andra betydelser utan armé, soldater, fronten, serie.
fix('s.division.2', explanation={
    'sv': 'Division är ett av de fyra räknesätten. Man delar ett tal i lika stora delar: 12 delat med 3 är 4. Ibland går det inte jämnt upp, och då blir det en rest.',
    'ja': '「division」は{四則計算|しそくけいさん}の1つで、ある{数|かず}を{同|おな}じ{大|おお}きさに{分|わ}けることです。12{割|わ}る3は4です。{割|わ}り{切|き}れないときは{余|あま}りが{出|で}ます。'})
fix('s.division.1', defSv='En stor grupp i ett lands försvar, med många tusen personer.',
    defJa='{国|くに}の{軍隊|ぐんたい}の、{何千人|なんぜんにん}もの{人|ひと}がいる{大|おお}きな{部隊|ぶたい}。',
    examples=[{'sv': 'Tre divisioner ryckte fram mot staden.', 'ja': '{三|みっ}つの{師団|しだん}がその{町|まち}に{向|む}かって{前進|ぜんしん}しました。'},
              {'sv': 'Hela divisionen skickades till kriget.', 'ja': '{師団|しだん}{全体|ぜんたい}が{戦争|せんそう}に{送|おく}られました。'}])
fix('s.division.3', defSv='En grupp lag som spelar mot varandra på samma nivå.',
    defJa='{同|おな}じレベルで{対戦|たいせん}するチームのグループ。')
reading = ('Gånger och delat med', [
 'Multiplikationstabellen visar svaren när man tar talen 1 till 10 gånger varandra. I Sverige lär sig barn ofta tabellen utantill i skolan. Då kan de svara snabbt på 7 × 8 utan att räkna: svaret är 56.',
 'Om man tar ett tal gånger sig självt, får man ett kvadrattal. 3 × 3 = 9, och 5 × 5 = 25. Därför är 9 och 25 kvadrattal. Att fördubbla ett tal betyder att ta det gånger två. Om man fördubblar 25, får man 50.',
 'Division är räknesättet delat med. Man delar ett tal i lika delar. 12 ÷ 3 = 4 betyder att om man delar 12 i tre lika delar, blir det 4 i varje del. Svaret i en division kallas kvoten. I 12 ÷ 3 = 4 är alltså 4 kvoten.',
 'Ibland går en division inte jämnt upp. Om man delar 14 med 4, blir kvoten 3, eftersom 3 × 4 = 12. Men då är det 2 kvar. Det som är kvar kallas resten. Man kan skriva: 14 ÷ 4 = 3, rest 2.',
 'Division används ofta i vardagen. Fem vänner äter på en restaurang, och notan är 750 kronor. De delar lika, och det blir 150 kronor per person. Sedan köper de sju glassar och tar var sin. Då är det två glassar kvar. Det är resten när man delar 7 med 5.'],
 [ch('q1', 'detail', 'Vad kallas svaret i en division?', ['Kvot', 'Rest', 'Kvadrattal', 'Faktor'],
     'Svaret i en division kallas kvoten.', '{割|わ}り{算|ざん}の{答|こた}えは「kvot（{商|しょう}）」と{言|い}います。'),
  tf('q2', 'inference', 'Talet 16 är ett kvadrattal.', True,
     'Om man tar ett tal gånger sig självt, får man ett kvadrattal.', '4 × 4 = 16なので、16は{平方数|へいほうすう}です。'),
  ch('q3', 'usage', 'Vilket uttryck passar? ”Biljetten kostar 200 kronor …”', ['per person', 'var sin', 'utantill', 'lika delar'],
     'De delar lika, och det blir 150 kronor per person.', '「{一人|ひとり}あたり」は「per person」です。'),
  ch('q4', 'inference', 'Vad blir resten om man delar 17 med 5?', ['2', '3', '5', '12'],
     'Det som är kvar kallas resten.', '3 × 5 = 15なので、17から15を{引|ひ}くと2が{残|のこ}ります。{余|あま}りは2です。'),
  tf('q5', 'detail', 'Vännerna betalar 150 kronor var på restaurangen.', True,
     'De delar lika, och det blir 150 kronor per person.', '750クローナを5{人|にん}で{等分|とうぶん}するので、{一人|ひとり}150クローナです。')])
conv = ('Ni pratar om att dela saker lika och om att lära sig tal utantill.',
 ['Hur lärde du dig multiplikationstabellen? Sjöng ni den i skolan i Japan?', 'Hur delar ni notan när ni äter ute med vänner?',
  'Vad gör ni med det som blir kvar när något inte går jämnt upp?', 'Vad kan du utantill, till exempel telefonnummer eller sånger?'])
gk(53, 'ganger-och-delat-med', 'Gånger och delat med', '{掛|か}け{算|ざん}と{割|わ}り{算|ざん}',
   'Lär dig tala om multiplikation och division med rätt ord, förklara vad som blir kvar när en division inte går jämnt upp och använda division i vardagen.',
   '{掛|か}け{算|ざん}と{割|わ}り{算|ざん}について{正|ただ}しい{言葉|ことば}で{話|はな}し、{割|わ}り{切|き}れないときに{何|なに}が{残|のこ}るかを{説明|せつめい}して、{日常|にちじょう}で{割|わ}り{算|ざん}を{使|つか}えるようになります。',
   'B1', reading, conv, tags=['matematik', 'räkning'])
