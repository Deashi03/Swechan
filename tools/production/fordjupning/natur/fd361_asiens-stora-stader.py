import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Städer som aldrig sover', [
 'Mer än hälften av världens människor bor i dag i städer, och många av de största städerna ligger i Asien. En stad med över tio miljoner invånare kallas megastad. År 1950 fanns det bara två megastäder i världen, New York och Tokyo. I dag finns det över 30, och mer än hälften av dem ligger i Asien.',
 'I städer som Shanghai, Singapore och Tokyo reser sig skyskrapor som är flera hundra meter höga. Där finns banker och stora företag, och städerna är viktiga finanscentrum. Shanghai har också världens största containerhamn. Därifrån går fartyg med varor till hela världen.',
 'När en stad växer så snabbt, uppstår också problem. Bilar, fabriker och kolkraftverk ger avgaser och rök. När det inte blåser, kan en grå smog ligga kvar över staden i flera dagar. Då uppmanas människor att stanna inne, och många bär munskydd ute.',
 'Trafiken är ett annat problem. I många städer i Indien och Bangladesh tar folk sig fram i en riksha, en liten vagn som dras av en cykel eller har en liten motor. En riksha kan ofta ta sig fram snabbare än en bil på de trånga gatorna.',
 'På kvällen tänds neonskyltarna, och gatorna fylls av ljus i alla färger. Då öppnar nattmarknaderna, till exempel i Taipei och Bangkok. Där kan man köpa billig och god mat och träffa vänner sent på kvällen. På marknaden hörs många språk. Där kan man möta en indier som säljer kryddor, en korean på semester och turister från hela världen.'],
 [ch('q1', 'detail', 'Hur många megastäder fanns det i världen år 1950?', ['Två', 'Tio', 'Över 30', 'Ingen'],
     'År 1950 fanns det bara två megastäder i världen, New York och Tokyo.', '1950{年|ねん}には、メガシティはニューヨークと{東京|とうきょう}の{二|ふた}つだけでした。'),
  ch('q2', 'usage', 'Vad är ett finanscentrum?', ['En stad med många banker och stora företag', 'En stor hamn', 'En marknad på kvällen', 'Ett mycket högt hus'],
     'Där finns banker och stora företag, och städerna är viktiga finanscentrum.', '{銀行|ぎんこう}や{大企業|だいきぎょう}が{集|あつ}まる{都市|とし}は、{金融|きんゆう}センターと{呼|よ}ばれます。'),
  tf('q3', 'detail', 'Smog bildas oftast när det blåser mycket.', False,
     'När det inte blåser, kan en grå smog ligga kvar över staden i flera dagar.', 'スモッグは、{風|かぜ}が{吹|ふ}かないときに{町|まち}の{上|うえ}にたまります。'),
  ch('q4', 'inference', 'Varför tar många en riksha i stället för en bil?', ['Den tar sig fram snabbare på trånga gator', 'Den är större än en bil', 'Den ger ingen smog alls', 'Den kan köra på natten'],
     'En riksha kan ofta ta sig fram snabbare än en bil på de trånga gatorna.', 'リキシャは、{狭|せま}い{道|みち}では{車|くるま}より{速|はや}く{進|すす}めることが{多|おお}いからです。'),
  tf('q5', 'detail', 'Nattmarknaderna öppnar när neonskyltarna tänds.', True,
     'På kvällen tänds neonskyltarna, och gatorna fylls av ljus i alla färger. Då öppnar nattmarknaderna, till exempel i Taipei och Bangkok.', 'ネオンサインがつく{夜|よる}になると、{夜市|よいち}が{開|ひら}きます。')])
conv = ('Ni pratar om livet i Asiens stora städer.',
 ['Vilken stor stad i Asien tycker du bäst om? Varför?', 'Har du varit på en nattmarknad? Vad åt du där?',
  'Skulle du vilja bo högt upp i en skyskrapa?', 'Vad är bra och dåligt med att bo i en megastad som Tokyo?'])
fd(361, 'asiens-stora-stader', 'Asiens stora städer', 'アジアの{大都市|だいとし}',
   'Lär dig beskriva livet i Asiens stora städer och förklara vilka möjligheter och problem som följer när städer växer snabbt.',
   'アジアの{大都市|だいとし}の{暮|く}らしを{説明|せつめい}し、{都市|とし}が{急|きゅう}に{大|おお}きくなるとどんな{可能性|かのうせい}や{問題|もんだい}が{生|う}まれるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['geografi', 'Asien', 'städer'])
