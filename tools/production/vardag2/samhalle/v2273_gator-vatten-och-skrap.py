import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.bevattningsförbud.1', explanation={'sv': 'Vid vattenbrist kan kommunen bestämma att det blir bevattningsförbud. Då får man inte vattna gräsmattan med slang, eller tvätta bilen med slang. Man får oftast vattna blommor för hand. Det gäller dem som har vatten från kommunen.',
                                          'ja': '{水不足|みずぶそく}のとき、{自治体|じちたい}は{散水禁止|さんすいきんし}を{決|き}めることがあります。そのときは、ホースで{芝生|しばふ}に{水|みず}をまいたり、{車|くるま}を{洗|あら}ったりしてはいけません。{手|て}で{花|はな}に{水|みず}をやるのは、たいてい{大丈夫|だいじょうぶ}です。{対象|たいしょう}は、{自治体|じちたい}の{水道|すいどう}を{使|つか}っている{人|ひと}です。'})

reading = ('Nytt från kommunen i sommar', [
 'Här kommer samhällsinformation till alla som bor i kommunen. Du kan också läsa den på flera andra språk på vår webbplats.',
 'Vattenbrist: Det har varit en varm och torr sommar, och det finns för lite vatten. Därför har kommunen infört bevattningsförbud från och med måndag. Du får inte vattna gräsmattan eller tvätta bilen med slang. Blommor får du vattna för hand.',
 'Avlopp och dagvatten: Häll aldrig fett i avloppet i köket, eftersom fettet blir hårt i rören. Häll inte heller färg eller olja i brunnarna på gatan. Dagvattnet från gatorna går ofta direkt ut i sjön.',
 'Rena gator: Varje morgon kör en sopmaskin genom centrum, och i parkerna tar vi bort löv med lövblåsare. Men efter helgerna ligger det mycket skräp på torget. Det är tråkigt när folk skräpar ner. Nedskräpning kostar kommunen mycket pengar varje år, och man kan få böter.',
 'Återvinning: Sortera dina sopor hemma. Av gammalt glas, metall och papper kan man göra nya saker. På webbplatsen finns en karta som visar var du kan lämna dina sopor.',
 ], [
  ch('q1', 'detail', 'Varför har kommunen infört bevattningsförbud?', ['Det finns för lite vatten efter en torr sommar.', 'Vattnet är smutsigt.', 'Det regnar för mycket.', 'Rören i staden är trasiga.'],
     'Det har varit en varm och torr sommar, och det finns för lite vatten.', '{暑|あつ}くて{雨|あめ}の{少|すく}ない{夏|なつ}だったので、{水|みず}が{足|た}りません。'),
  ch('q2', 'usage', 'Vad får man göra under bevattningsförbudet?', ['Vattna blommor för hand', 'Vattna gräsmattan med slang', 'Tvätta bilen med slang', 'Vattna grönsakerna med slang'],
     'Blommor får du vattna för hand.', '{花|はな}に{手|て}で{水|みず}をやるのはかまいません。'),
  tf('q3', 'inference', 'Det är dåligt för sjön om man häller olja i en brunn på gatan.', True,
     'Dagvattnet från gatorna går ofta direkt ut i sjön.', '{道路|どうろ}の{雨水|あまみず}はそのまま{湖|みずうみ}に{流|なが}れるので、{油|あぶら}を{流|なが}すと{湖|みずうみ}が{汚|よご}れます。'),
  ch('q4', 'detail', 'Vad tar kommunen bort med lövblåsare?', ['Löv i parkerna', 'Snö på gatorna', 'Skräp på torget', 'Vatten i brunnarna'],
     'Varje morgon kör en sopmaskin genom centrum, och i parkerna tar vi bort löv med lövblåsare.', '{公園|こうえん}では、ブロワーで{落|お}ち{葉|ば}を{取|と}り{除|のぞ}きます。'),
  tf('q5', 'detail', 'Nedskräpning är gratis för kommunen.', False,
     'Nedskräpning kostar kommunen mycket pengar varje år, och man kan få böter.', 'ポイ{捨|す}ては{毎年|まいとし}{市|し}に{多|おお}くのお{金|かね}をかけさせています。'),
 ])
conv = ('Ni pratar om vad kommunen gör och om vad man själv kan göra för gatorna och vattnet.',
 ['Var hittar du samhällsinformation om din kommun?', 'Har du varit med om vattenbrist eller bevattningsförbud?',
  'Är det mycket skräp på gatorna där du bor? Varför tror du det?', 'Hur sorterar man sopor för återvinning i Japan?'])
v2(273, 'gator-vatten-och-skrap', 'Gator, vatten och skräp', '{道路|どうろ}、{水|みず}、ごみ',
   'Lär dig förstå information från kommunen om vatten, avlopp och rena gator och berätta vad du själv kan göra.',
   '{水|みず}や{排水|はいすい}、きれいな{道路|どうろ}についての{自治体|じちたい}のお{知|し}らせを{理解|りかい}し、{自分|じぶん}にできることを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['samhällsservice', 'gator', 'vatten'],
   factSources=[('Nedskräpning är förbjuden enligt miljöbalken, och polisen kan ge en ordningsbot för nedskräpning.', 'Miljöbalken 15 kap. och 29 kap.; Polismyndigheten', 'årligen'),
                ('Dagvatten leds ofta direkt till sjöar och vattendrag utan rening i reningsverk.', 'Svenskt Vatten, ”Dagvatten”', 'aldrig')])
