import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.vattenverk.1', defSv='Ett ställe där man gör vatten rent, så att det blir dricksvatten.')
reading = ('En vecka utan vatten', [
 'En måndag morgon kommer det inget vatten ur kranen hos Aiko och Erik. På kommunens webbplats står det att det har blivit en vattenläcka på gatan. Ett gammalt rör i ledningsnätet har gått sönder. Kommunen har stängt av vattnet medan de lagar röret, och vattenavstängningen ska vara i sex timmar.',
 'Erik hämtar vatten i flaskor från en stor behållare som kommunen har ställt på gatan. Leo går ner i källaren och tittar på vattenmätaren. – Den står helt still, säger han.',
 'På kvällen kommer vattnet tillbaka, men nu finns det en kokningsrekommendation. Det kan ha kommit in smuts i rören. Familjen kokar allt vatten som de dricker i två dagar. Sedan meddelar kommunen att vattnet från vattenverket är rent igen, och att alla kan dricka kranvatten som vanligt.',
 'På lördagen vill barnen bada. De åker till simhallen i en annan stadsdel. Leo åker vattenrutschbanan om och om igen, och Aiko leker med grannens lilla dotter i barnbassängen.',
 'På kvällen går familjen på en föreställning på teatern. Pjäsen handlar om en stad där vattnet tar slut. – Den känner vi igen, skrattar Erik.'],
 [ch('q1', 'detail', 'Varför kommer det inget vatten ur kranen?', ['Ett gammalt rör har gått sönder.', 'Familjen har inte betalat.', 'Vattenverket är stängt på måndagar.', 'Det är för kallt ute.'],
     'Ett gammalt rör i ledningsnätet har gått sönder.', '{配管網|はいかんもう}の{古|ふる}いパイプが{壊|こわ}れたからです。'),
  ch('q2', 'usage', 'Vad gör familjen när det finns en kokningsrekommendation?', ['De kokar vattnet som de dricker.', 'De slutar duscha.', 'De köper en ny kran.', 'De flyttar till ett hotell.'],
     'Familjen kokar allt vatten som de dricker i två dagar.', '{家族|かぞく}は2{日間|ふつかかん}、{飲|の}む{水|みず}をすべて{沸|わ}かします。'),
  tf('q3', 'inference', 'Under vattenavstängningen använde familjen inget vatten från kranen.', True,
     '– Den står helt still, säger han.', '{水道|すいどう}メーターが{止|と}まっているので、{水道|すいどう}の{水|みず}は{使|つか}われていません。'),
  ch('q4', 'detail', 'Vad gör Leo i simhallen?', ['Han åker vattenrutschbanan.', 'Han simmar längder.', 'Han sitter i bastun.', 'Han leker i barnbassängen.'],
     'Leo åker vattenrutschbanan om och om igen, och Aiko leker med grannens lilla dotter i barnbassängen.', 'レオは{何度|なんど}もウォータースライダーを{滑|すべ}ります。'),
  tf('q5', 'inference', 'Erik tycker att pjäsen liknar det som familjen var med om.', True,
     '– Den känner vi igen, skrattar Erik.', '{水|みず}がなくなる{町|まち}の{話|はなし}は、{家族|かぞく}の{一週間|いっしゅうかん}に{似|に}ているからです。')])
conv = ('Ni pratar om vattnet i kranen och om vad man gör när det inte fungerar.',
 ['Dricker du kranvatten? Varför eller varför inte?', 'Har du varit med om en vattenavstängning? Vad gjorde du?',
  'Hur får man information från kommunen när något händer?', 'Vad gör du helst i en simhall?'])
v3(169, 'vattnet-i-kranen', 'Vattnet i kranen', '{水道|すいどう}の{水|みず}',
   'Lär dig prata om dricksvattnet i Sverige och förstå vad kommunen menar när vattnet stängs av eller när man ska koka det.',
   'スウェーデンの{水道水|すいどうすい}について{話|はな}し、{断水|だんすい}や{煮沸勧告|しゃふつかんこく}のときに{自治体|じちたい}が{伝|つた}えることを{理解|りかい}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'samhälle', 'vatten'])
