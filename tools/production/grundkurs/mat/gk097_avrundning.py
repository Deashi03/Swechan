import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.centiliter.1', defSv='En hundradels liter.', defJa='1リットルの100{分|ぶん}の1。')
# avrunda uppåt/nedåt och närmevärde: utan avrundar och avrundat som egna former
fix('s.avrunda-uppåt.1', explanation={
    'sv': 'Man ska avrunda uppåt när nästa siffra är 5 eller mer: 3,7 blir 4 och 26 blir 30. Talet blir då lite större än förut. När man räknar på vad något kostar, brukar man avrunda uppåt, så att pengarna säkert räcker.',
    'ja': '{次|つぎ}の{数字|すうじ}が5{以上|いじょう}のときは{切|き}り{上|あ}げます。3,7は4に、26は30になります。そのとき、{数|かず}は{前|まえ}より{少|すこ}し{大|おお}きくなります。{費用|ひよう}を{計算|けいさん}するときは、お{金|かね}が{確実|かくじつ}に{足|た}りるように、よく{切|き}り{上|あ}げます。'})
fix('s.avrunda-nedåt.1', explanation={
    'sv': 'Man ska avrunda nedåt när nästa siffra är 4 eller mindre: 3,2 blir 3 och 43 blir 40. Talet blir då lite mindre än förut. Siffran framför den som man tar bort ändras inte.',
    'ja': '{次|つぎ}の{数字|すうじ}が4{以下|いか}のときは{切|き}り{捨|す}てます。3,2は3に、43は40になります。そのとき、{数|かず}は{前|まえ}より{少|すこ}し{小|ちい}さくなります。{取|と}り{除|のぞ}く{数字|すうじ}の{前|まえ}の{数字|すうじ}は{変|か}わりません。'})
fix('s.närmevärde.1', explanation={
    'sv': 'Ett närmevärde är ett tal efter en avrundning som används i stället för det exakta värdet. Det exakta svaret på 10/3 har oändligt många decimaler, så man använder närmevärdet 3,33. Ordet är vanligt i skolan och i texter om teknik.',
    'ja': '「närmevärde」は、{正確|せいかく}な{値|あたい}の{代|か}わりに{使|つか}う、{四捨五入|ししゃごにゅう}などをした{数|かず}です。10/3 の{正確|せいかく}な{答|こた}えは{小数|しょうすう}が{無限|むげん}に{続|つづ}くので、{近似値|きんじち} 3,33 を{使|つか}います。{学校|がっこう}や{技術|ぎじゅつ}の{文章|ぶんしょう}でよく{使|つか}われます。'})
reading = ('Avrundning', [
 'Ibland behöver man inte ett exakt tal. Då kan man göra en avrundning, alltså ändra talet till ett enklare tal som ligger nära. Om en vara kostar 1 980 kronor, kan man säga att den kostar 2 000 kronor i runda tal.',
 'Regeln är enkel. Man tittar på siffran efter den plats som man vill behålla. Är den 5 eller mer, ska man avrunda uppåt: 3,7 blir 4. Är den 4 eller mindre, ska man avrunda nedåt: 3,2 blir 3.',
 'Talet 3,5 ligger halvvägs mellan 3 och 4. Det är lika långt till båda. Ändå brukar man avrunda uppåt, så 3,5 blir 4.',
 'Efter en avrundning får man ett närmevärde. Det ligger nära det rätta värdet, men det är inte exakt. 10 delat med 3 är 3,333… med oändligt många decimaler. Ett närmevärde är 3,33. Då skriver man ≈, som betyder ungefär lika med: 10/3 ≈ 3,33.',
 'Avrundning används ofta för mått i vardagen. En skruv kan vara 4,8 millimeter, men man säger 5 millimeter. En liten flaska läsk är ofta 33 centiliter, alltså ungefär en tredjedel av en liter. Och i affären kan man be om två hekto ost, fast vågen visar 212 gram.'],
 [ch('q1', 'detail', 'Vad blir 1 980 kronor i runda tal, enligt texten?', ['2 000 kronor', '1 900 kronor', '1 000 kronor', '1 990 kronor'],
     'Om en vara kostar 1 980 kronor, kan man säga att den kostar 2 000 kronor i runda tal.', '1980クローナは、ざっと2000クローナと{言|い}えます。'),
  ch('q2', 'inference', 'Man gör en avrundning av 6,4 till ett heltal. Vad blir det?', ['6', '7', '6,5', '5'],
     'Är den 4 eller mindre, ska man avrunda nedåt: 3,2 blir 3.', '{小数点|しょうすうてん}の{後|あと}の{数字|すうじ}が4なので{切|き}り{捨|す}てて、6になります。'),
  tf('q3', 'detail', 'Talet 3,5 blir 3 efter en avrundning.', False,
     'Ändå brukar man avrunda uppåt, så 3,5 blir 4.', '3,5は3と4のちょうど{真|ま}ん{中|なか}ですが、ふつうは{切|き}り{上|あ}げて4にします。'),
  ch('q4', 'usage', 'Vilket tecken betyder ungefär lika med?', ['≈', '=', '<', '>'],
     'Då skriver man ≈, som betyder ungefär lika med: 10/3 ≈ 3,33.', '「ほぼ{等|ひと}しい」は≈と{書|か}きます。'),
  tf('q5', 'inference', 'Ett närmevärde är alltid exakt.', False,
     'Det ligger nära det rätta värdet, men det är inte exakt.', '{近似値|きんじち}は{正|ただ}しい{値|あたい}に{近|ちか}いですが、{正確|せいかく}ではありません。')])
conv = ('Ni pratar om när man behöver exakta tal och när det räcker med runda tal.',
 ['När säger du priser i runda tal, och när säger du det exakta priset?', 'Hur avrundar man när man betalar kontant i Sverige och i Japan?',
  'När är det viktigt att ett mått är exakt, till exempel i millimeter?', 'Vilka mått använder ni i Japan i stället för hekto och centiliter?'])
gk(97, 'avrundning', 'Avrundning', '{四捨五入|ししゃごにゅう}',
   'Lär dig när och hur man avrundar ett tal uppåt eller nedåt, vad ett närmevärde är och hur man säger ungefärliga mått i vardagen.',
   '{数|かず}をいつ、どのように{切|き}り{上|あ}げたり{切|き}り{捨|す}てたりするか、{近似値|きんじち}とは{何|なに}か、そして{日常|にちじょう}でおおよその{量|りょう}をどう{言|い}うかを{学|まな}びます。',
   'B1', reading, conv, tags=['matematik', 'decimaltal'])
