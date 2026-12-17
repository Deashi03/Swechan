import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Vad ska jag ha på mig?', [
 'Erik och Aiko är bjudna på en fin tillställning: Eriks kollega Anna fyller femtio år. På inbjudan står det: ”Klädkod: mörk kostym.”',
 '”Det är inte högtidsdräkt, så jag behöver inte det allra finaste”, säger Erik. Han tar sin mörkblå kostym. Aiko väljer en festlig men diskret klänning. Innan de går fönar hon håret. Hon har också vaxat benen, för klänningen är ganska kort.',
 'På festen är alla uppklädda. En kollega har kommit i jeans och tröja och känner sig underklädd. ”Jag trodde att det var avslappnat”, säger han.',
 'Förra året var Erik på en grillfest i kostym. Då var han överklädd. ”Man måste anpassa kläderna efter tillfället”, säger Aiko.',
 'En gäst har en mycket gul kostym. Han vill verkligen sticka ut. ”Är det lämpligt?” säger Aiko tyst. ”Det ger i alla fall ett starkt intryck”, säger Erik.',
 'Nästa dag frågar Leo: ”Varför var ni så finklädda i går?” Shorts hade varit olämpliga, tycker Aiko.'],
 [ch('q1', 'detail', 'Vad är klädkoden på festen?', ['Mörk kostym', 'Högtidsdräkt', 'Avslappnad', 'Ingen klädkod'],
     'På inbjudan står det: ”Klädkod: mörk kostym.”', '{招待状|しょうたいじょう}には「ドレスコード：ダークスーツ」と{書|か}いてあります。'),
  ch('q2', 'detail', 'Vad gör Aiko innan de går?', ['Hon fönar håret.', 'Hon klipper sig.', 'Hon byter klänning.', 'Hon köper en ny kostym till Erik.'],
     'Innan de går fönar hon håret.', '{出|で}かける{前|まえ}に、アイコはドライヤーで{髪|かみ}を{整|ととの}えます。'),
  tf('q3', 'detail', 'Kollegan i jeans känner sig överklädd.', False,
     'En kollega har kommit i jeans och tröja och känner sig underklädd.', 'ジーンズとセーターで{来|き}た{同僚|どうりょう}は、{自分|じぶん}の{服装|ふくそう}がくだけすぎだと{感|かん}じています。'),
  ch('q4', 'usage', 'Vad betyder det att Erik var överklädd på grillfesten?', ['Han hade finare kläder än de andra.', 'Han hade för varma kläder.', 'Han hade enklare kläder än de andra.', 'Han hade för stora kläder.'],
     'Då var han överklädd.', '「överklädd」は、{場|ば}にふさわしいよりも{立派|りっぱ}な{服|ふく}を{着|き}ているという{意味|いみ}です。グリルパーティーにスーツは{着飾|きかざ}りすぎです。'),
  tf('q5', 'inference', 'Gästen i den gula kostymen syns mycket.', True,
     'Han vill verkligen sticka ut.', '{黄色|きいろ}いスーツの{客|きゃく}は{目立|めだ}ちたいと{思|おも}っていて、{実際|じっさい}にとても{目立|めだ}ちます。')])
conv = ('Ni pratar om klädkoder och vad som passar vid olika tillfällen i Sverige och i Japan.',
 ['Har du varit på en fest med klädkod?', 'Har du någon gång känt dig överklädd eller underklädd?', 'Vad har man på sig på jobbet där du arbetar?', 'Vilka klädkoder finns i Japan?'])
v4(181, 'stil-och-tillfalle', 'Stil och tillfälle', 'スタイルと{場面|ばめん}',
   'Lär dig förstå en klädkod på en inbjudan och välja kläder som passar tillfället, så att du varken blir för fin eller för enkel.',
   '{招待状|しょうたいじょう}のドレスコードを{理解|りかい}し、{着飾|きかざ}りすぎず、くだけすぎない、その{場|ば}にふさわしい{服|ふく}を{選|えら}べるようになります。',
   'B1', reading, conv, tags=['kläder'], factSources=[{'text': 'Klädkoden mörk kostym betyder kostym i mörk färg med slips för män och klänning för kvinnor. Högtidsdräkt (frack och lång klänning) är finare.', 'source': 'Systembolaget, ”Avkoda klädkoderna”', 'checked': '2026-11-28', 'recheck': 'aldrig'}])
