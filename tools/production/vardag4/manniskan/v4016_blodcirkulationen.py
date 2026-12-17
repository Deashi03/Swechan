import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.blodomlopp.1', explanation={'sv': 'Blodomloppet är den runda vägen som blodet tar genom kroppen: från hjärtat ut i pulsådrorna, genom små blodkärl i hela kroppen och tillbaka till hjärtat. Blodet går runt hela tiden. Man säger att något kommer ut i blodomloppet när det sprids med blodet, till exempel medicin eller alkohol.',
    'ja': '「blodomlopp」は、{血液|けつえき}が{体|からだ}を{巡|めぐ}る{輪|わ}のような{道|みち}です。{心臓|しんぞう}から{動脈|どうみゃく}へ{出|で}て、{全身|ぜんしん}の{細|ほそ}い{血管|けっかん}を{通|とお}り、{心臓|しんぞう}に{戻|もど}ってきます。{血液|けつえき}はたえず{巡|めぐ}っています。{薬|くすり}やアルコールなどが{血液|けつえき}に{乗|の}って{広|ひろ}がることを、「{血液循環|けつえきじゅんかん}に{入|はい}る」と{言|い}います。'})
fix('s.blodplätt.1', explanation={'sv': 'Blodplättar är mycket små delar i blodet. När man skär sig samlas de vid såret och klistrar ihop sig, så att blodet blir tjockt och slutar rinna. Den som har för få blodplättar kan blöda länge och lätt få blåmärken.',
    'ja': '「blodplättar」は{血液|けつえき}の{中|なか}のとても{小|ちい}さな{成分|せいぶん}です。{切|き}り{傷|きず}ができると{傷口|きずぐち}に{集|あつ}まってくっつき{合|あ}い、{血液|けつえき}がどろりとして{流|なが}れなくなります。{血小板|けっしょうばん}が{少|すく}なすぎる{人|ひと}は、{出血|しゅっけつ}が{長引|ながび}いたり、あざができやすかったりします。'})
reading = ('Första gången på blodcentralen', [
 'Yuki har länge tänkt att hon ska ge blod. En dag går hon till blodcentralen på sjukhuset. – Är det första gången? frågar sköterskan Maria. Välkommen! Vi behöver alltid nya blodgivare.',
 'Först mäter Maria hennes blodtryck och vilopuls. – Allt ser bra ut, säger hon. Den som har högt blodtryck får ibland vänta med att ge blod. Hon tar också en liten droppe blod från fingret för att se att Yuki inte har blodbrist.',
 'Sedan får Yuki ligga ner i en bekväm stol. Medan blodet rinner ner i påsen berättar Maria om blodet. – Blodet går hela tiden runt i kroppen, i blodomloppet. Det har röda och vita blodkroppar och små blodplättar. Blodplättarna gör att blodet levrar sig när man får ett sår.',
 '– Hur många behöver blod? frågar Yuki. – Många, säger Maria. Till exempel den som har varit med om en olycka eller ska opereras.',
 'Efteråt får Yuki saft och en kaka. – Sitt kvar en stund, säger Maria. Några svimmar om de reser sig för fort. Yuki sitter lugnt i tio minuter. Sedan går hon hem, glad att hon har hjälpt någon.'],
 [ch('q1', 'detail', 'Vad mäter Maria först?', ['Blodtryck och vilopuls', 'Längd och vikt', 'Hur länge Yuki kan springa', 'Hur mycket Yuki har ätit'],
     'Först mäter Maria hennes blodtryck och vilopuls.', 'まず{血圧|けつあつ}と{安静時|あんせいじ}{心拍数|しんぱくすう}を{測|はか}ります。'),
  tf('q2', 'detail', 'Yuki har gett blod många gånger.', False,
     '– Är det första gången? frågar sköterskan Maria.', 'ユキは{初|はじ}めて{献血|けんけつ}に{来|き}ました。'),
  ch('q3', 'usage', 'Vad gör blodplättarna?', ['De gör att blodet levrar sig när man får ett sår.', 'De gör att hjärtat slår fortare.', 'De gör att man svimmar.', 'De gör att blodtrycket blir högt.'],
     'Blodplättarna gör att blodet levrar sig när man får ett sår.', '{血小板|けっしょうばん}は、{傷|きず}ができたとき{血|ち}を{固|かた}まらせます。'),
  tf('q4', 'inference', 'Maria tar blod från fingret för att se att Yuki har tillräckligt med blod för att ge.', True,
     'Hon tar också en liten droppe blod från fingret för att se att Yuki inte har blodbrist.', '{貧血|ひんけつ}がないことを{確|たし}かめるために、{指|ゆび}から{少|すこ}し{血|ち}を{取|と}ります。'),
  ch('q5', 'inference', 'Varför ska Yuki sitta kvar efteråt?', ['Så att hon inte svimmar.', 'Så att hon kan ge mer blod.', 'Så att Maria kan mäta hennes längd.', 'Så att hon hinner äta lunch.'],
     'Några svimmar om de reser sig för fort.', '{急|きゅう}に{立|た}ち{上|あ}がると{気絶|きぜつ}する{人|ひと}がいるので、しばらく{座|すわ}っているように{言|い}われました。')])
conv = ('Ni pratar om blodet och om att ge blod.',
 ['Har du gett blod någon gång? Hur var det?', 'Varför tror du att många inte ger blod?',
  'Vet du ditt blodtryck eller din vilopuls?', 'Har du eller någon du känner svimmat? Vad hände?'])
v4(16, 'blodcirkulationen', 'Blodcirkulationen', '{血液循環|けつえきじゅんかん}',
   'Lär dig hur blodet går runt i kroppen och vad blodplättarna gör, och prata om blodtryck, puls och om att ge blod.',
   '{血液|けつえき}が{体|からだ}をどう{巡|めぐ}るか、{血小板|けっしょうばん}が{何|なに}をするかを{学|まな}び、{血圧|けつあつ}や{脈拍|みゃくはく}、{献血|けんけつ}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'hälsa', 'kroppen'],
   factSources=[('Innan man ger blod mäter blodcentralen blodtrycket och blodvärdet för att se att man inte har blodbrist.', 'Geblod.nu: Att ge blod', 'årligen'),
                ('Blodplättar får blodet att levra sig.', '1177: Blodet (Så fungerar kroppen)', 'aldrig')])
