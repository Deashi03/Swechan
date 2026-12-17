import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Var laddar man elbilen?', [
 'De flesta som har elbil laddar den hemma. Det vanligaste är normalladdning, alltså att bilen laddas långsamt i flera timmar, ofta över natten. Många sätter upp en laddbox i garaget eller på väggen vid parkeringen. En laddbox är mer säker och snabbare än ett vanligt uttag, och den måste installeras av en elektriker.',
 'På längre resor behöver man snabbladdning. Då stannar man vid en laddstation, en plats med många laddare, ofta vid en stor väg. Där kan man ladda på ungefär tjugo till fyrtio minuter, medan man äter eller dricker kaffe. Snabbladdning kostar mer än att ladda hemma.',
 'Hur snabbt det går beror på laddeffekten, som mäts i kilowatt. Laddaren kan ge en viss effekt, men bilen kan också ta emot en viss effekt. Den lägsta av dem bestämmer. När det är kallt ute, eller när batteriet nästan är fullt, sjunker laddeffekten.',
 'För att alla bilar ska kunna ladda överallt finns det en standard för laddkontakten. I Europa har nästan alla nya elbilar samma sorts kontakt, men i Japan används ofta en annan. Har man en äldre bil med en annan kontakt kan man ibland använda en adapter.',
 'Det finns också regler för hur man beter sig. En laddplats är bara till för bilar som laddar, så man ska inte ställa en bensinbil där. När bilen är färdigladdad ska man koppla ur kabeln och flytta bilen, särskilt om det står en kö av bilar som väntar.'],
 [ch('q1', 'detail', 'Var laddar de flesta elbilsägare sin bil?', ['Hemma', 'På en laddstation vid en stor väg', 'På jobbet', 'Hos en elektriker'],
     'De flesta som har elbil laddar den hemma.', '{電気自動車|でんきじどうしゃ}を{持|も}っている{人|ひと}のほとんどは、{家|いえ}で{充電|じゅうでん}します。'),
  tf('q2', 'detail', 'Snabbladdning är billigare än att ladda hemma.', False,
     'Snabbladdning kostar mer än att ladda hemma.', '{急速充電|きゅうそくじゅうでん}は{家|いえ}での{充電|じゅうでん}より{高|たか}くつきます。'),
  ch('q3', 'usage', 'Vad använder man om kontakten inte passar i laddaren?', ['En adapter', 'En laddplats', 'En kö', 'En laddbox'],
     'Har man en äldre bil med en annan kontakt kan man ibland använda en adapter.', '{古|ふる}い{車|くるま}でプラグの{形|かたち}が{違|ちが}う{場合|ばあい}は、アダプターを{使|つか}えることがあります。'),
  ch('q4', 'inference', 'En laddare ger 300 kilowatt, men bilen klarar bara 100 kilowatt. Vad blir laddeffekten?', ['100 kilowatt', '300 kilowatt', '200 kilowatt', '400 kilowatt'],
     'Den lägsta av dem bestämmer.', '{充電器|じゅうでんき}と{車|くるま}のうち、{低|ひく}いほうで{決|き}まります。'),
  tf('q5', 'inference', 'Det är okej att låta bilen stå kvar vid snabbladdaren länge efter att den är färdigladdad.', False,
     'När bilen är färdigladdad ska man koppla ur kabeln och flytta bilen, särskilt om det står en kö av bilar som väntar.', '{充電|じゅうでん}が{終|お}わったらケーブルを{抜|ぬ}いて、{車|くるま}を{移動|いどう}させなければなりません。')])
conv = ('Ni pratar om att ladda elbilar och andra saker.',
 ['Finns det laddplatser där du bor? Används de?', 'Skulle du vilja stå och vänta tjugo minuter medan bilen laddas? Vad skulle du göra?',
  'Hur ofta laddar du din mobil? Var brukar du göra det?', 'Tycker du att alla länder borde ha samma standard för kontakter? Varför?'])
fd(150, 'ladda-hemma-och-pa-vagen', 'Ladda hemma och på vägen', '{家|いえ}と{道中|どうちゅう}での{充電|じゅうでん}',
   'Lär dig förklara olika sätt att ladda en elbil, vad som avgör hur snabbt det går och vilka regler som gäller vid laddplatser.',
   '{電気自動車|でんきじどうしゃ}のいろいろな{充電|じゅうでん}の{方法|ほうほう}や、{充電|じゅうでん}の{速|はや}さを{決|き}めるもの、{充電|じゅうでん}スペースでのルールを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['fordon', 'energi'])
