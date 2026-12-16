import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.bonusförälder.1', explanation={'sv': 'Bonusförälder är ett vardagligt och vänligt ord för den nya partnern till ens mamma eller pappa. Det betyder samma sak som styvförälder, men många tycker att det låter varmare. I formella texter används oftare styvförälder.',
 'ja': '「bonusförälder」は、{母|はは}または{父|ちち}の{新|あたら}しいパートナーを{表|あらわ}す、くだけたやさしい{言葉|ことば}です。{意味|いみ}は「styvförälder（{継親|けいしん}）」と{同|おな}じですが、より{温|あたた}かく{聞|き}こえると{感|かん}じる{人|ひと}が{多|おお}くいます。かたい{文章|ぶんしょう}では「styvförälder」のほうがよく{使|つか}われます。'})

reading = ('Vem gör vad?', [
 'Karin och Kenji har märkt att ansvarsfördelningen hemma inte är jämn. Kenji har huvudansvaret för maten, men det är Karin som håller koll på allt annat. Hon bär en stor mental belastning.',
 'Därför har de familjeråd varje söndag. Då tittar de i familjekalendern och bestämmer vem som gör vad. De turas om att handla, och deras dotter Elsa ska plocka undan sina leksaker varje kväll.',
 'Karins syster Anna har två större barn. Hennes son Albin tar ut soporna och får veckopeng för det. Varje kväll blir det läxhjälp, och sedan ska barnen till sina fritidsaktiviteter, fotboll och piano.',
 'Albin bor varannan vecka hos sin pappa och hans nya fru Lena. Lena är hans bonusförälder. Hon kör honom till fotbollen och har en egen lista på kylskåpet med vem som gör vad.',
 'Karins mormor var hemmafru på 1950-talet. Då jobbade mannen, och kvinnan tog hand om hemmet. I dag delar fler par på arbetet hemma, men många kvinnor gör fortfarande mest. Karin och Kenji vill göra på ett annat sätt.'],
 [ch('q1', 'detail', 'Vem har huvudansvaret för maten?', ['Kenji', 'Karin', 'Mormor', 'Anna'],
     'Kenji har huvudansvaret för maten, men det är Karin som håller koll på allt annat.', '{食事|しょくじ}はおもにケンジの{担当|たんとう}です。'),
  ch('q2', 'inference', 'Varför har Karin och Kenji familjeråd varje söndag?', ['Ansvarsfördelningen hemma var inte jämn', 'Elsa var sjuk', 'De ska flytta', 'Mormor ville det'],
     'Karin och Kenji har märkt att ansvarsfördelningen hemma inte är jämn.', '{家|いえ}での{役割分担|やくわりぶんたん}が{平等|びょうどう}でないと{気|き}づいたからです。'),
  ch('q3', 'usage', 'Vad betyder det att Karin håller koll på allt annat?', ['Hon vet och kommer ihåg allt som ska göras', 'Hon städar hela huset', 'Hon tittar ofta på klockan', 'Hon bestämmer allt själv'],
     'Kenji har huvudansvaret för maten, men det är Karin som håller koll på allt annat.', 'するべきことを{全部|ぜんぶ}{把握|はあく}して{覚|おぼ}えている、という{意味|いみ}です。'),
  tf('q4', 'detail', 'Lena är Albins bonusförälder.', True,
     'Lena är hans bonusförälder.', 'レーナはアルビンのお{父|とう}さんの{新|あたら}しい{妻|つま}で、アルビンにとっての{継親|けいしん}です。'),
  tf('q5', 'inference', 'I dag delar alla par i Sverige lika på arbetet hemma.', False,
     'I dag delar fler par på arbetet hemma, men många kvinnor gör fortfarande mest.', '{家事|かじ}を{分|わ}け{合|あ}うカップルは{増|ふ}えましたが、まだ{女性|じょせい}が{多|おお}くを{担|にな}うことが{多|おお}いです。'),
 ])
conv = ('Ni pratar om hur en familj kan dela upp arbetet hemma.',
 ['Vem hade huvudansvaret för maten i din familj när du var liten?', 'Fick du veckopeng som barn? Vad gjorde du för den?',
  'Hur håller ni koll på allas tider hemma?', 'Vad tror du om att ha familjeråd varje vecka?'])
v2(175, 'vem-gor-vad-hemma', 'Familjens ansvarsfördelning', '{家族|かぞく}の{役割分担|やくわりぶんたん}',
   'Lär dig prata om hur en familj delar upp arbetet hemma och vem som har ansvar för maten, tiderna och barnen.',
   '{家族|かぞく}が{家|いえ}の{仕事|しごと}をどう{分|わ}けるか、{食事|しょくじ}や{予定|よてい}、{子|こ}どものことを{誰|だれ}が{担当|たんとう}するかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['familj', 'hemmet', 'jämställdhet'])
