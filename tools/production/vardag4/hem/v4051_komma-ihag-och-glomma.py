import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Presenten till Oskar', [
 'Anna är ganska glömsk. Hon glömmer nycklar, tider och namn. Därför sitter det alltid en minneslapp på kylskåpet. På den här lappen står det: ”Present till Oskar – skor!” Hennes bror Oskar fyller trettio på lördag.',
 'I affären frågar försäljaren vilken skostorlek Oskar har. Anna tänker efter. Hon har för sig att det är 43. Men hon är inte säker, för hon brukar minnas fel.',
 'Hon ringer sin väninna Eva, som är mycket minnesgod. Eva kommer ihåg allt: födelsedagar, telefonnummer och vad folk åt på festen förra året. – Oskar har 44, säger Eva direkt. Det sa han på midsommar.',
 'Anna väljer ett par vita skor. – De är unisex, säger försäljaren, så de passar alla. Anna vill också köpa ett par byxor till honom, men på byxorna är fållen för kort för en lång person som Oskar.',
 'På vägen ut möter hon en gammal kollega. Hon vill säga hans namn, men det ligger på tungan och kommer inte fram. – Det är min glömska igen, skrattar hon. Hon skriver en ny minneslapp: ”Fråga Eva”.'],
 [ch('q1', 'detail', 'Varför sitter det en lapp på kylskåpet?', ['Anna glömmer lätt saker.', 'Oskar har skrivit den.', 'Den är en present.', 'Den visar hans skostorlek.'],
     'Därför sitter det alltid en minneslapp på kylskåpet.', 'アンナは{忘|わす}れっぽいので、いつも{冷蔵庫|れいぞうこ}にメモを{貼|は}っています。'),
  ch('q2', 'usage', 'Vad betyder det att Anna har för sig att det är 43?', ['Hon tror det, men är inte säker.', 'Hon vet det helt säkert.', 'Hon har frågat Oskar.', 'Hon har glömt allt.'],
     'Men hon är inte säker, för hon brukar minnas fel.', '「ha för sig」は、そうだと{思|おも}うけれど{確|たし}かではないという{意味|いみ}です。'),
  tf('q3', 'detail', 'Oskar har skostorlek 43.', False,
     '– Oskar har 44, säger Eva direkt.', 'エヴァによると、オスカルの{靴|くつ}のサイズは44です。'),
  ch('q4', 'inference', 'Varför köper Anna inte byxorna?', ['De är för korta för Oskar.', 'De är för dyra.', 'De är bara för kvinnor.', 'De har fel färg.'],
     'Anna vill också köpa ett par byxor till honom, men på byxorna är fållen för kort för en lång person som Oskar.', 'すそが{短|みじか}すぎて、{背|せ}の{高|たか}いオスカルには{合|あ}わないからです。'),
  tf('q5', 'usage', 'När något ligger på tungan kommer man nästan ihåg det.', True,
     'På vägen ut möter hon en gammal kollega. Hon vill säga hans namn, men det ligger på tungan och kommer inte fram.', '「ligga på tungan」は、{言葉|ことば}がのどまで{出|で}かかっているのに{思|おも}い{出|だ}せないことです。')])
conv = ('Ni pratar om att komma ihåg och glömma saker.',
 ['Är du glömsk eller minnesgod?', 'Hur gör du för att komma ihåg viktiga saker?',
  'Vad glömmer du oftast?', 'Har du någon gång minnts fel om något viktigt?'])
v4(51, 'komma-ihag-och-glomma', 'Komma ihåg och glömma', '{覚|おぼ}えることと{忘|わす}れること',
   'Lär dig säga att du inte är säker på något, att du har glömt och hur du gör för att komma ihåg.',
   '{何|なに}かに{自信|じしん}がないこと、{忘|わす}れたこと、{覚|おぼ}えておくための{工夫|くふう}を{言|い}えるようになります。',
   'B2', reading, conv, tags=['vardag', 'minne', 'kläder'])
