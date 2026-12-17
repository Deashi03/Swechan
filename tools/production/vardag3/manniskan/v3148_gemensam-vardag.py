import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.irritationsmoment.1', synonyms=[{'senseId': 's.gnata.1', 'relation': 'related'}], usageNote={
    'sv': 'Irritationsmoment är själva saken som stör, inte känslan. Det man känner är att man blir irriterad, ofta för att samma sak händer om och om igen.',
    'ja': '「irritationsmoment」は{気持|きも}ちではなく、イライラさせる{物事|ものごと}そのものです。{感|かん}じるのは「irriterad（イライラする）」ことで、{同|おな}じことが{何度|なんど}も{起|お}こるからということがよくあります。'})
reading = ('Sara och Johan bor ihop', [
 'För ett halvår sedan flyttade Sara och Johan ihop. De tyckte att det skulle bli lätt, men vardagslivet blev annorlunda än de trodde.',
 'Först bestämde de att de skulle dela på sysslorna. Båda vill ha ett jämställt förhållande. På kylskåpet sitter en lista med alla hushållssysslor: diska, tvätta, städa badrummet och handla. Johan tycker minst om att städa badrummet. – Din tur i dag, säger Sara varje söndag och ler.',
 'De har också gemensam ekonomi. Båda sätter in pengar på ett gemensamt konto, och därifrån betalar de hyran, maten och räkningarna. Det har fungerat bra.',
 'Det tog tid att vänja sig vid varandras vanor. Johan har vant sig vid att Sara sjunger i duschen. Men ett irritationsmoment finns kvar: Johans strumpor på golvet.',
 'Nu har de kommit in i vardagslunken. Det är jobb, middag, tv och sömn. – Ibland är det lite tråkigt, säger Johan. – Men jag tycker att det känns tryggt, säger Sara. Därför har de bestämt att fredagen är deras kväll, utan mobiler.',
 ], [
  ch('q1', 'detail', 'Vilken syssla tycker Johan minst om?', ['Att städa badrummet', 'Att diska', 'Att tvätta', 'Att handla'],
     'Johan tycker minst om att städa badrummet.', 'ヨハンはバスルームの{掃除|そうじ}がいちばん{嫌|きら}いです。'),
  tf('q2', 'detail', 'Sara och Johan betalar hyran från ett gemensamt konto.', True,
     'Båda sätter in pengar på ett gemensamt konto, och därifrån betalar de hyran, maten och räkningarna.', '{共同|きょうどう}{口座|こうざ}から{家賃|やちん}を{払|はら}っています。'),
  ch('q3', 'usage', 'Vad menar Sara när hon säger ”Din tur i dag”?', ['Att det är Johan som ska städa badrummet.', 'Att Johan får välja vad de ska äta.', 'Att Johan ska gå ut först.', 'Att det är Johan som har fel.'],
     '– Din tur i dag, säger Sara varje söndag och ler.', '「din tur」は「あなたの{番|ばん}」で、ヨハンがバスルームを{掃除|そうじ}する{番|ばん}だという{意味|いみ}です。'),
  tf('q4', 'detail', 'Sara stör sig på att Johan sjunger i duschen.', False,
     'Johan har vant sig vid att Sara sjunger i duschen.', 'シャワーで{歌|うた}うのはサラで、ヨハンはそれに{慣|な}れました。'),
  ch('q5', 'inference', 'Varför har de bestämt att fredagen är deras kväll?', ['Vardagslunken kan bli lite tråkig.', 'De jobbar inte på fredagar.', 'Johan vill titta på tv.', 'De har inte gemensam ekonomi.'],
     '– Ibland är det lite tråkigt, säger Johan.', 'いつもの{毎日|まいにち}が{少|すこ}し{退屈|たいくつ}になることもあるので、{金曜|きんよう}の{夜|よる}を{二人|ふたり}の{時間|じかん}にしています。'),
 ])
conv = ('Ni pratar om hur man delar på vardagen när man bor tillsammans med någon.',
 ['Hur delar ni på sysslorna där du bor?', 'Vilken hushållssyssla tycker du minst om?', 'Vad tycker du om gemensam ekonomi för ett par?', 'Hur delar par på sysslorna i Japan, tror du?'])
v3(148, 'gemensam-vardag', 'Gemensam vardag', '{共|とも}に{過|す}ごす{日常|にちじょう}',
   'Lär dig prata om hur ett par delar på sysslor och pengar när de bor tillsammans, och om små saker som stör i vardagen.',
   '{一緒|いっしょ}に{暮|く}らすカップルが{家事|かじ}やお{金|かね}をどう{分|わ}けるか、また{日常|にちじょう}のちょっとしたイライラについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['relationer', 'hemmet', 'vardag'])
