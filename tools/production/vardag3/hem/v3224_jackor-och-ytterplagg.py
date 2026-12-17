import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Hallen i november', [
 'Det är början av november, och det har blivit kallt. En kväll går Karin igenom alla ytterkläder i hallen tillsammans med sina barn, Ida och Albin.',
 'Vårjackorna är för tunna nu, så de får åka upp på vinden. I stället tar Karin fram vinterjackorna. Albin har vuxit, och hans gamla täckjacka är för kort i ärmarna. – Vi får köpa en ny i helgen, säger Karin.',
 'Albin går på förskolan och leker ute varje dag, även när det regnar. Hans galonbyxor har ett hål på knät. Ida är tolv och vill inte ha galonbyxor längre, bara ett par vanliga regnbyxor.',
 '– Och jag vill ha en jacka med huva, säger Ida. Mössan blir alltid blöt. Karin håller med. En huva som man kan dra upp när det regnar är bra i ett land med mycket regn och blåst.',
 'När de är klara byter alla om. Karin tar på sig sina mysbyxor och en gammal collegetröja, och barnen får varsin munkjacka. Sedan dricker de varm choklad i soffan.',
 ], [
  ch('q1', 'detail', 'Vad gör de med vårjackorna?', ['De lägger dem på vinden.', 'De ger bort dem.', 'De tvättar dem.', 'De hänger dem i hallen.'],
     'Vårjackorna är för tunna nu, så de får åka upp på vinden.', '{春|はる}のジャケットは{今|いま}は{薄|うす}すぎるので、{屋根裏|やねうら}にしまいます。'),
  ch('q2', 'inference', 'Varför behöver Albin en ny täckjacka?', ['Den gamla är för liten.', 'Den gamla är smutsig.', 'Han har tappat den.', 'Den gamla har inget hål.'],
     'Albin har vuxit, och hans gamla täckjacka är för kort i ärmarna.', 'アルビンは{大|おお}きくなって、{古|ふる}い{中綿|なかわた}ジャケットの{袖|そで}が{短|みじか}くなりました。'),
  tf('q3', 'detail', 'Ida vill ha galonbyxor.', False,
     'Ida är tolv och vill inte ha galonbyxor längre, bara ett par vanliga regnbyxor.', 'イーダはもう{子|こ}ども{用|よう}の{防水|ぼうすい}ズボンではなく、ふつうのレインパンツがいいと{言|い}っています。'),
  ch('q4', 'usage', 'Varför vill Ida ha en jacka med huva?', ['Mössan blir alltid blöt.', 'Hon har ingen mössa.', 'Den är varmare än en täckjacka.', 'Alla i klassen har en.'],
     'Mössan blir alltid blöt.', '{帽子|ぼうし}がいつも{濡|ぬ}れてしまうので、フードがあるジャケットがほしいのです。'),
  tf('q5', 'detail', 'Karin har mysbyxor och en collegetröja på sig i soffan.', True,
     'Karin tar på sig sina mysbyxor och en gammal collegetröja, och barnen får varsin munkjacka.', 'カリンはルームパンツと{古|ふる}いトレーナーに{着替|きが}えます。'),
 ])
conv = ('Ni pratar om kläder för olika årstider.',
 ['Vilka ytterkläder behöver man en vinter i Sverige?', 'Hade du galonbyxor eller regnbyxor när du var barn?', 'Vad har du på dig när du är hemma en kväll?', 'När byter man från vårjacka till vinterjacka i Japan?'])
v3(224, 'jackor-och-ytterplagg', 'Jackor och ytterplagg', 'ジャケットとアウター',
   'Lär dig berätta vilka jackor och ytterkläder du behöver under året och vad du har på dig hemma.',
   '{一年|いちねん}を{通|とお}して{必要|ひつよう}なジャケットやアウターと、{家|いえ}で{着|き}る{服|ふく}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'kläder', 'årstider'])
