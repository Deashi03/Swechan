import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.valla.3', defSv='Driva kor, får eller getter och se efter dem när de är ute och äter.',
    defJa='{牛|うし}や{羊|ひつじ}、ヤギを{追|お}って、{外|そと}で{草|くさ}を{食|た}べている{間|あいだ}{見守|みまも}る。')

reading = ('Kenji och Vasaloppet', [
 'Kenji har bott i Falun i två år. Hans kollegor pratar hela vintern om Vasaloppet, ett lopp på nio mil från Berga by till Mora. Loppet går första söndagen i mars. I år vill Kenji också vara med, fast han aldrig har hållit på med längdskidåkning.',
 'Han köper längdskidor och börjar träna i elljusspåret tre kvällar i veckan. I början glider han nästan inte alls. En kollega visar hur man stakar med båda stavarna och hur man saxar i branta motlut.',
 'Vasaloppet åker man i klassisk stil. Kenji tycker att fristil ser roligare ut, men den är inte tillåten i Vasaloppet. På kvällarna lär han sig valla. Det svåraste är fästvallan: med fel valla glider skidorna bakåt i uppförsbackarna.',
 'På morgonen den första söndagen i mars står Kenji i Berga by bland tusentals andra åkare. Alla startar samtidigt. Det är trångt i spåren, och i den första backen går alla långsamt.',
 'Längs vägen dricker Kenji varm blåbärssoppa. Efter mer än tio timmar kommer han i mål i Mora. – Det var det svåraste jag har gjort, säger han. – Men nästa år åker jag igen.',
 ], [
  ch('q1', 'detail', 'Hur långt är Vasaloppet?', ['Nio mil', 'Fem mil', 'Tre mil', 'Tolv mil'],
     'Hans kollegor pratar hela vintern om Vasaloppet, ett lopp på nio mil från Berga by till Mora.', '90キロのレースです。'),
  ch('q2', 'detail', 'Var tränar Kenji på kvällarna?', ['I elljusspåret', 'På gymmet', 'I simhallen', 'I skidbacken'],
     'Han köper längdskidor och börjar träna i elljusspåret tre kvällar i veckan.', '{照明|しょうめい}{付|つ}きのコースで{練習|れんしゅう}します。'),
  ch('q3', 'usage', 'Varför åker Kenji inte fristil i loppet?', ['Fristil är inte tillåten i Vasaloppet.', 'Han tycker att fristil är tråkig.', 'Han har inga stavar.', 'Spåren är för smala.'],
     'Kenji tycker att fristil ser roligare ut, men den är inte tillåten i Vasaloppet.', 'ヴァーサロッペットではフリー{走法|そうほう}が{認|みと}められていないからです。'),
  tf('q4', 'usage', 'Fästvallan gör att skidorna inte glider bakåt i uppförsbackarna.', True,
     'Det svåraste är fästvallan: med fel valla glider skidorna bakåt i uppförsbackarna.', 'グリップワックスが{正|ただ}しくないと、{上|のぼ}り{坂|ざか}でスキーが{後|うし}ろに{滑|すべ}ってしまいます。'),
  tf('q5', 'inference', 'Kenji tyckte att loppet var lätt.', False,
     '– Det var det svåraste jag har gjort, säger han.', 'ケンジは{今|いま}までで{一番|いちばん}きつかったと{言|い}っています。'),
 ])
conv = ('Ni pratar om längdskidåkning och om långa lopp.',
 ['Har du åkt längdskidor? Hur var det?', 'Finns det elljusspår där du bor?', 'Skulle du vilja åka Vasaloppet? Varför eller varför inte?', 'Vilka långa lopp eller tävlingar finns det i Japan, till exempel ekiden?'])
v2(179, 'langdskidakning-och-vasaloppet', 'Längdskidåkning och Vasaloppet', 'クロスカントリースキーとヴァーサロッペット',
   'Lär dig prata om längdskidåkning: var man tränar, hur man tar sig fram i spåret och uppför backar, hur man vallar och hur Vasaloppet går till.',
   'クロスカントリースキーについて、どこで{練習|れんしゅう}するか、コースや{上|のぼ}り{坂|ざか}での{進|すす}み{方|かた}、ワックスの{塗|ぬ}り{方|かた}、ヴァーサロッペットの{様子|ようす}を{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'sport', 'vintersport'],
   factSources=[('Vasaloppet är nio mil (90 km) långt och går från Berga by nära Sälen till Mora.', 'Vasaloppet (vasaloppet.se), om loppet', 'årligen'),
                ('Vasaloppet åks första söndagen i mars.', 'Vasaloppet (vasaloppet.se), tävlingsdatum', 'årligen'),
                ('Vasaloppet åks i klassisk stil; fristil (skate) är inte tillåten.', 'Vasaloppet (vasaloppet.se), regler för skidloppen', 'årligen'),
                ('Vasaloppet börjar med en masstart, och vid kontrollerna serveras bland annat blåbärssoppa.', 'Vasaloppet (vasaloppet.se), kontroller och servering', 'årligen')])
