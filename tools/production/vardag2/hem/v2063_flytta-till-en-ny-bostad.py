import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Lådor överallt', [
 'Anna och Per ska flytta från en liten tvåa i Uppsala till ett radhus utanför stan. Om en vecka kommer flyttfirman och bär alla tunga saker.',
 'Varje kväll packar de några lådor. De har köpt fyrtio flyttkartonger, och de har redan använt hälften. Per lägger böcker och kläder i kartongerna, och Anna tejpar dem.',
 '– Vi behöver mer tejp, säger Anna. Och glöm inte att märka lådorna med namnet på rummet. Annars vet ingen var de ska stå.',
 'Det svåraste är köket. Glasen och tallrikarna är ömtåliga, så Per lägger bubbelplast runt varje sak. På lådorna skriver han ”Ömtåligt” med stora bokstäver.',
 'På flyttdagen går allt bra. Flyttfirman bär in lådorna, och ingenting går sönder.',
 'Sedan börjar nästa jobb: att packa upp. – Det tog en vecka att packa, säger Per. Hur lång tid tar det att packa upp? – Minst lika länge, skrattar Anna.',
 ], [
  ch('q1', 'detail', 'Vem bär de tunga sakerna?', ['Flyttfirman', 'Anna och Per', 'Grannarna', 'Pers pappa'],
     'Om en vecka kommer flyttfirman och bär alla tunga saker.', '{重|おも}いものは{全部|ぜんぶ}、{引|ひ}っ{越|こ}し{業者|ぎょうしゃ}が{運|はこ}びます。'),
  ch('q2', 'usage', 'Varför ska de märka lådorna?', ['Så att man vet var de ska stå', 'Så att de blir starkare', 'Så att de blir billigare', 'Så att de går att tejpa'],
     'Annars vet ingen var de ska stå.', '{箱|はこ}に{部屋|へや}の{名前|なまえ}を{書|か}いておかないと、どこに{置|お}けばいいか{誰|だれ}にもわからないからです。'),
  tf('q3', 'detail', 'Per lägger bubbelplast runt glasen.', True,
     'Glasen och tallrikarna är ömtåliga, så Per lägger bubbelplast runt varje sak.', 'グラスやお{皿|さら}は{壊|こわ}れやすいので、ペールは{一|ひと}つずつプチプチで{包|つつ}みます。'),
  tf('q4', 'detail', 'Några glas går sönder på flyttdagen.', False,
     'Flyttfirman bär in lådorna, och ingenting går sönder.', '{何|なに}も{壊|こわ}れませんでした。'),
  ch('q5', 'inference', 'Vad tror Anna om att packa upp?', ['Att det tar minst en vecka', 'Att det går på en dag', 'Att flyttfirman gör det', 'Att det är roligare än att packa'],
     '– Minst lika länge, skrattar Anna.', 'アンナは、{荷解|にほど}きにも{少|すく}なくとも{荷造|にづく}りと{同|おな}じくらい、つまり1{週間|しゅうかん}はかかると{思|おも}っています。'),
 ])
conv = ('Ni pratar om att flytta och packa.',
 ['När flyttade du senast? Hur gick det?', 'Vad är svårast att packa, tycker du?', 'Skulle du anlita en flyttfirma eller be vänner om hjälp?', 'Hur lång tid tar det för dig att packa upp efter en flytt?'])
v2(63, 'flytta-till-en-ny-bostad', 'Flytta till ny bostad', '{新|あたら}しい{住|す}まいに{引|ひ}っ{越|こ}す',
   'Lär dig prata om att flytta: packa och märka lådor, skydda saker som lätt går sönder och packa upp i det nya hemmet.',
   '{引|ひ}っ{越|こ}しについて{話|はな}せるようになります。{箱|はこ}に{詰|つ}めて{印|しるし}をつけること、{壊|こわ}れやすいものを{守|まも}ること、{新|あたら}しい{家|いえ}で{荷解|にほど}きすることなどです。',
   'B1', reading, conv, tags=['hemmet', 'flytt', 'boende'])
