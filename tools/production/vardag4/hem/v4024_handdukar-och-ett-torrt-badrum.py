import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Vatten på golvet', [
 'Emma och Daniel bor i en tvåa med sin son Albin, som är två år. Albin har just börjat använda en potta, och den står i ett hörn i badrummet. Det är ett litet rum, så allt måste ha sin plats.',
 'En kväll när Daniel duschar rinner vattnet inte bort. Snart står det vatten på hela golvet. – Det är hår i golvbrunnen, säger Emma. Daniel tar på sig handskar och börjar rensa den. Efter en stund rinner vattnet bort igen.',
 'Golvet är fortfarande blött. Emma lägger några gamla handdukar på det, för de kan suga upp vattnet. Daniel öppnar fönstret och sätter på fläkten. – Vi måste torka ut rummet ordentligt, annars kan det bli mögel, säger han.',
 'Sedan ska han torka sig, men hans handduk ligger i tvätten. Emma hämtar en nytvättad handduk från torktumlaren. Den är fortfarande varm.',
 'Innan de går och lägger sig hänger Daniel de blöta handdukarna på handdukstorken. Den egna handduken hänger han på sin handdukskrok bakom dörren. Emma fyller på torkpapper vid handfatet till morgonen.'],
 [ch('q1', 'detail', 'Varför rinner vattnet inte bort?', ['Det är hår i golvbrunnen.', 'Fönstret är stängt.', 'Pottan står i vägen.', 'Duschen är trasig.'],
     '– Det är hår i golvbrunnen, säger Emma.', '{排水口|はいすいこう}に{髪|かみ}の{毛|け}がつまっているからです。'),
  ch('q2', 'usage', 'Varför lägger Emma handdukar på golvet?', ['De kan ta upp vattnet.', 'Golvet är kallt.', 'Albin ska leka där.', 'Hon ska tvätta dem.'],
     'Emma lägger några gamla handdukar på det, för de kan suga upp vattnet.', 'タオルは{水|みず}を{吸|す}い{取|と}る（suga upp）ので、{床|ゆか}に{置|お}きます。'),
  tf('q3', 'inference', 'Daniel vill inte att det blir fuktigt länge i badrummet.', True,
     '– Vi måste torka ut rummet ordentligt, annars kan det bli mögel, säger han.', 'かびが{生|は}えないように、{部屋|へや}をしっかり{乾|かわ}かしたいと{思|おも}っています。'),
  tf('q4', 'detail', 'Daniel torkar sig med sin vanliga handduk.', False,
     'Sedan ska han torka sig, men hans handduk ligger i tvätten.', 'いつものタオルは{洗濯|せんたく}に{出|だ}してあるので、エマが{洗|あら}いたてのタオルを{持|も}ってきます。'),
  ch('q5', 'detail', 'Var hänger Daniel de blöta handdukarna?', ['På handdukstorken', 'På kroken bakom dörren', 'I torktumlaren', 'Vid fönstret'],
     'Innan de går och lägger sig hänger Daniel de blöta handdukarna på handdukstorken.', 'ぬれたタオルはタオルウォーマーにかけます。')])
conv = ('Ni pratar om badrummet och om handdukar.',
 ['Hur många handdukar använder du i veckan?', 'Har ni en handdukstork eller en torktumlare hemma?',
  'Vad gör du när vattnet inte rinner bort i duschen?', 'Hur ser badrummen ut i Japan jämfört med Sverige?'])
v4(24, 'handdukar-och-ett-torrt-badrum', 'Handdukar och ett torrt badrum', 'タオルと{乾|かわ}いた{浴室|よくしつ}',
   'Lär dig berätta hur du håller badrummet torrt och rent och vad du gör när vattnet inte rinner bort.',
   '{浴室|よくしつ}を{乾|かわ}いた{清潔|せいけつ}な{状態|じょうたい}に{保|たも}つ{方法|ほうほう}や、{水|みず}が{流|なが}れないときにすることを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'badrum', 'hemmet'])
