import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Att läsa jorden', [
 'När schakten var klara visade Karin hur man läser en profil. – Jorden är som en bok, sa hon. Varje jordlager är en sida, och stratigrafi är konsten att läsa sidorna i rätt ordning.',
 'Överst låg matjorden, där bönderna hade odlat i hundratals år. Under den kom ett mörkt kulturlager med aska, kol och bitar av ben. Underst låg alven, gul sand som ingen människa hade rört. – Här tar spåren slut, sa Karin.',
 'Sedan förklarade hon superpositionsprincipen: ett lager som ligger ovanpå ett annat är nästan alltid yngre. Om lagerföljden är orörd kan man alltså säga vad som är äldst och vad som är yngst.',
 'Men människor har alltid grävt. I profilen syntes ett mörkt stolphål, där en stolpe hade stått i husets vägg. Själva stolpen hade ruttnat för länge sedan. Bredvid fanns en stor avfallsgrop full av ben och skärvor.',
 'Längre bort, vid en gammal sjö, var marken blöt och mörk av gamla växter. – Där finns nästan inget syre, sa Karin. Där kan till och med trä och läder finnas kvar.',
 ], [
  ch('q1', 'detail', 'Vad låg underst i profilen?', ['Alven, gul sand som ingen hade rört', 'Matjorden', 'Ett mörkt kulturlager', 'En avfallsgrop'],
     'Underst låg alven, gul sand som ingen människa hade rört.', '{一番下|いちばんした}にあったのは、{誰|だれ}も{触|さわ}っていない{黄色|きいろ}い{砂|すな}、つまり{地山|じやま}です。', correct=2),
  ch('q2', 'usage', 'Vad säger superpositionsprincipen?', ['Ett lager som ligger ovanpå ett annat är oftast yngre', 'Lagret längst ner är alltid yngst', 'Alla lager är lika gamla', 'Matjorden är det äldsta lagret'],
     'Sedan förklarade hon superpositionsprincipen: ett lager som ligger ovanpå ett annat är nästan alltid yngre.', '{上|うえ}にある{層|そう}はたいてい{下|した}の{層|そう}より{新|あたら}しい、という{法則|ほうそく}です。', correct=0),
  ch('q3', 'inference', 'Varför fanns bara ett hål kvar där stolpen hade stått?', ['Stolpen hade ruttnat', 'Arkeologerna hade tagit bort den', 'Bönderna hade sålt den', 'Den hade brunnit upp'],
     'Själva stolpen hade ruttnat för länge sedan.', '{柱|はしら}はずっと{前|まえ}に{朽|く}ちてしまったからです。', correct=3),
  tf('q4', 'detail', 'Kulturlagret låg under alven.', False,
     'Underst låg alven, gul sand som ingen människa hade rört.', '{遺物包含層|いぶつほうがんそう}は{地山|じやま}の{上|うえ}にありました。'),
  tf('q5', 'inference', 'Trä kan finnas kvar längre i blöt mark med lite syre.', True,
     'Där kan till och med trä och läder finnas kvar.', '{湿|しめ}った{土|つち}の{中|なか}は{酸素|さんそ}がほとんどないので、{木|き}が{残|のこ}りやすいです。'),
 ])
conv = ('Ni pratar om jordlager och om vad marken kan berätta.',
 ['Vad tror du finns i kulturlagren under din stad?', 'Vilka saker ruttnar snabbt, och vilka finns kvar länge?', 'Varför är det viktigt att lagren är orörda?', 'Om någon gräver i din trädgård om tusen år, vad hittar de?'])
fd(132, 'stratigrafi-och-jordlager', 'Stratigrafi och jordlager', '{層位|そうい}と{地層|ちそう}',
   'Lär dig läsa jordlagren i en profil: vad matjord, kulturlager och alv är, hur superpositionsprincipen visar vad som är äldst och hur stolphål och gropar syns i jorden.',
   '{断面|だんめん}の{地層|ちそう}の{読|よ}み{方|かた}を{学|まな}びます。{表土|ひょうど}、{遺物包含層|いぶつほうがんそう}、{地山|じやま}とは{何|なに}か、{地層|ちそう}{累重|るいじゅう}の{法則|ほうそく}で{何|なに}が{一番|いちばん}{古|ふる}いかがどうわかるか、そして{柱穴|はしらあな}や{穴|あな}が{土|つち}の{中|なか}でどう{見|み}えるかを{学|まな}びます。',
   'B2', reading, conv, tags=['arkeologi', 'kulturarv', 'stratigrafi'])
