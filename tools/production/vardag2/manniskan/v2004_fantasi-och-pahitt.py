import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Ett hus av lådor', [
 'Karin har två barn, Ida och Albin. Ida är sju år och mycket fantasifull. Hon fantiserar ofta om att hon kan flyga eller prata med djur.',
 'En regnig söndag hittar barnen stora lådor i källaren. – Vi bygger ett hus! säger Ida. Hon ser framför sig hur huset ska se ut, med torn och en röd dörr. Albin är påhittig och gör fönster med en sax.',
 'Snart har barnen en hel drömvärld i vardagsrummet. Ida är drottning, och Albin är en drake som bor under bordet. Karin tittar på dem och ler. Hon tycker om att barnen är så kreativa.',
 'På kvällen säger Ida att hon hör en drake i huset. – Det är bara inbillning, säger Karin. Det är regnet mot fönstret. Ida är inte säker. Hon inbillar sig att draken sover under hennes säng.',
 'Nästa dag berättar Karin om lådorna för en kollega. – Det var barnens eget påhitt, säger hon. Man behöver inte köpa dyra leksaker. Barnens kreativitet räcker långt.',
 ], [
  ch('q1', 'detail', 'Vad bygger barnen av lådorna?', ['Ett hus', 'En båt', 'Ett tåg', 'En affär'],
     '– Vi bygger ett hus! säger Ida.', 'イーダは「お{家|うち}を{作|つく}ろう！」と{言|い}います。'),
  tf('q2', 'detail', 'Albin gör fönster i lådorna.', True,
     'Albin är påhittig och gör fönster med en sax.', 'アルビンは{工夫|くふう}して、はさみで{窓|まど}を{作|つく}ります。'),
  ch('q3', 'usage', 'Vad betyder det att Ida ”ser framför sig” huset?', ['Hon har en tydlig bild av det i huvudet.', 'Hon står framför det.', 'Hon ser det på en bild.', 'Hon kan inte se det.'],
     'Hon ser framför sig hur huset ska se ut, med torn och en röd dörr.', 'イーダの{頭|あたま}の{中|なか}には、{家|いえ}のはっきりしたイメージがあります。'),
  ch('q4', 'inference', 'Vad tror Karin om ljudet på kvällen?', ['Det är regnet.', 'Det är en drake.', 'Det är Albin.', 'Det är grannen.'],
     'Det är regnet mot fönstret.', 'カリンは、その{音|おと}は{窓|まど}に{当|あ}たる{雨|あめ}の{音|おと}だと{思|おも}っています。'),
  tf('q5', 'inference', 'Karin tycker att barn behöver dyra leksaker för att leka bra.', False,
     'Man behöver inte köpa dyra leksaker.', 'カリンは、{高|たか}いおもちゃを{買|か}う{必要|ひつよう}はないと{言|い}っています。'),
 ])
conv = ('Ni pratar om fantasi och om hur ni lekte som barn.',
 ['Vad fantiserade du om när du var liten?', 'Vilka lekar hittade du på som barn?', 'Är du en kreativ person? På vilket sätt?', 'Hur kan föräldrar och skolan hjälpa barnens kreativitet?'])
v2(4, 'fantasi-och-pahitt', 'Fantasi och påhitt', '{想像|そうぞう}と{思|おも}いつき',
   'Lär dig beskriva en person som har mycket fantasi och nya idéer, och säga att något bara finns i tankarna.',
   '{想像力|そうぞうりょく}があって{新|あたら}しいアイデアを{思|おも}いつく{人|ひと}を{説明|せつめい}し、{何|なに}かが{頭|あたま}の{中|なか}にしかないと{言|い}えるようになります。',
   'B2', reading, conv, tags=['vardag', 'fantasi', 'barn'])
