import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Skorna i hallen', [
 'Hiroshi och Sara har bott ihop i ett år. En kväll i oktober kan Hiroshi inte öppna ytterdörren ordentligt. Det står skor överallt på golvet i hallen.',
 '– Vi måste göra något, säger Sara. De tar fram alla skor och lägger dem på golvet. Där finns gympaskor, promenadskor, två par stövlar, flera par kängor och Saras sandaler från sommaren.',
 'Sandalerna får åka in i garderoben tills det blir sommar igen. Hiroshis gamla vandringskängor har ett stort hål i sulan. – Dem kan du slänga, säger Sara. Du köper nya innan vi ska till fjällen.',
 'Sedan bygger de ett nytt skoställ med tre hyllor. Kängorna och stövlarna ställs längst ner, och de lätta skorna högre upp. På en krok bredvid hänger de ett långt skohorn, så att man inte behöver sätta sig ner för att ta på skorna.',
 'Till sist ställer Sara fram två par tofflor vid dörren. – Ett par till dig och ett par till gäster, säger hon. – I Japan har man alltid tofflor hemma, säger Hiroshi och ler. – Nu känns det som hemma.',
 ], [
  ch('q1', 'detail', 'Varför kan Hiroshi inte öppna dörren ordentligt?', ['Det står skor på golvet i hallen.', 'Dörren är trasig.', 'Han har tappat nyckeln.', 'Skostället står framför dörren.'],
     'Det står skor överallt på golvet i hallen.', '{玄関|げんかん}の{床|ゆか}のあちこちに{靴|くつ}が{置|お}いてあるからです。'),
  tf('q2', 'detail', 'Saras sandaler får stå kvar i hallen.', False,
     'Sandalerna får åka in i garderoben tills det blir sommar igen.', 'サンダルは{夏|なつ}になるまでクローゼットにしまいます。'),
  ch('q3', 'inference', 'Varför ska Hiroshi slänga sina vandringskängor?', ['Det är ett hål i sulan.', 'De är för små.', 'De är för gamla för fjällen.', 'Sara tycker inte om färgen.'],
     'Hiroshis gamla vandringskängor har ett stort hål i sulan.', '{登山靴|とざんぐつ}の{底|そこ}に{大|おお}きな{穴|あな}があいているからです。'),
  ch('q4', 'usage', 'Vad är skohornet till för?', ['Att ta på skorna utan att sätta sig ner', 'Att göra rent skorna', 'Att hänga upp skorna', 'Att laga sulan'],
     'På en krok bredvid hänger de ett långt skohorn, så att man inte behöver sätta sig ner för att ta på skorna.', '{長|なが}い{靴|くつ}べらがあれば、{座|すわ}らずに{靴|くつ}をはけます。'),
  tf('q5', 'detail', 'Sara ställer fram tofflor även för gäster.', True,
     '– Ett par till dig och ett par till gäster, säger hon.', 'サラはヒロシ{用|よう}とお{客|きゃく}さん{用|よう}のスリッパを{置|お}きます。'),
 ])
conv = ('Ni pratar om skor och om ordning i hallen.',
 ['Hur många par skor har du? Vilka använder du mest?', 'Vilka skor behöver man en vinter i Sverige?', 'Har du tofflor hemma? Har du tofflor till gäster?', 'Hur ser en hall ut i Japan, jämfört med i Sverige?'])
v3(254, 'vardagsskor-och-kangor', 'Vardagsskor och kängor', '{普段|ふだん}の{靴|くつ}とブーツ',
   'Lär dig berätta vilka skor du har och använder, och prata om ordning med skorna hemma.',
   '{持|も}っている{靴|くつ}やよくはく{靴|くつ}について{話|はな}し、{家|いえ}での{靴|くつ}の{整理|せいり}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'kläder', 'skor'])
