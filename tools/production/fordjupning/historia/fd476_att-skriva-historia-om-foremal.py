import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från föremål till framställning', [
 'En historisk framställning är en längre text där man beskriver och förklarar något i det förflutna. Många tror att den bara bygger på gamla papper. Men också föremål kan vara viktiga källor, särskilt om vanliga människors liv.',
 'Tänk dig att du ska skriva om livet i en svensk stad på 1700-talet. På ett museum finns en kanna av tenn, ett par skor och några textilier, till exempel en duk och en kjol. Kannan visar hur man serverade öl och vatten. Skorna är gjorda av läder som har garvats, alltså gjorts hårt och starkt. Att garva läder var ett eget yrke, och det luktade så illa att man ofta gjorde det utanför staden.',
 'Textilierna ser i dag ganska grå ut. Det betyder inte att människor då klädde sig i grått. Färgerna har bleknat av ljus och tid, och från början kunde kjolen vara röd eller blå. Här måste den som skriver vara försiktig: det vi ser i dag är inte alltid det som människor såg då.',
 'Föremålen kan också leda vidare. Skorna och duken köptes troligen på torget, som var stadens viktigaste samlingsplats. Där möttes bönder, hantverkare och köpmän. En god framställning försöker problematisera, alltså visa att frågan är svårare än den ser ut. Vem hade råd med en kanna av tenn? Och vilka föremål har aldrig sparats, eftersom de ägdes av fattiga?',
 'Den som skriver ska också se upp med efterhandsklokhet, att efteråt tycka att det var lätt att se hur det skulle gå. Och man måste tänka på historiebruk. Ett museum vill ibland visa en fin bild av det förflutna. Om man bara visar de finaste sakerna kan man glorifiera en tid som för de flesta var hård.'],
 [ch('q1', 'usage', 'Vad är en historisk framställning?', ['En längre text som beskriver och förklarar något i det förflutna', 'En utställning på ett museum', 'Ett gammalt föremål', 'En lista med årtal'],
     'En historisk framställning är en längre text där man beskriver och förklarar något i det förflutna.', '{歴史|れきし}の{叙述|じょじゅつ}とは、{過去|かこ}のことを{描|えが}き、{説明|せつめい}する{長|なが}い{文章|ぶんしょう}です。'),
  ch('q2', 'inference', 'Varför garvade man ofta läder utanför staden?', ['Det luktade mycket illa', 'Det fanns mer vatten där', 'Läder var förbjudet i staden', 'Garvarna ville bo på landet'],
     'Att garva läder var ett eget yrke, och det luktade så illa att man ofta gjorde det utanför staden.', '{革|かわ}をなめす{仕事|しごと}はにおいがひどかったので、よく{町|まち}の{外|そと}で{行|おこな}われました。'),
  tf('q3', 'inference', 'Textilierna visar att människor på 1700-talet klädde sig i grått.', False,
     'Det betyder inte att människor då klädde sig i grått.', 'それは、{当時|とうじ}の{人々|ひとびと}が{灰色|はいいろ}の{服|ふく}を{着|き}ていたという{意味|いみ}ではありません。'),
  ch('q4', 'detail', 'Vad var stadens viktigaste samlingsplats?', ['Torget', 'Museet', 'Kyrkan', 'Verkstaden'],
     'Skorna och duken köptes troligen på torget, som var stadens viktigaste samlingsplats.', '{靴|くつ}と{布|ぬの}はおそらく、{町|まち}のいちばん{大切|たいせつ}な{集|あつ}まりの{場所|ばしょ}だった{広場|ひろば}で{買|か}われました。'),
  tf('q5', 'detail', 'Om ett museum bara visar de finaste sakerna, kan det ge en för fin bild av en tid.', True,
     'Om man bara visar de finaste sakerna kan man glorifiera en tid som för de flesta var hård.', 'いちばん{美|うつく}しいものだけを{見|み}せると、{多|おお}くの{人|ひと}にとって{厳|きび}しかった{時代|じだい}を{美化|びか}してしまうことがあります。')])
conv = ('Ni pratar om föremål från förr och om hur man skriver om dem.',
 ['Vilket gammalt föremål i din familj skulle du kunna skriva om?', 'Varför tror du att fattiga människors saker sällan har sparats?',
  'Har du sett en utställning som gav en för fin bild av historien?', 'Vad vill du veta om livet för vanliga människor i Japan förr?'])
fd(476, 'att-skriva-historia-om-foremal', 'Att skriva historia om föremål', 'ものから{歴史|れきし}を{書|か}く',
   'Lär dig förklara hur gamla föremål kan bli källor i en historisk text och vad man måste tänka på när man tolkar dem. Du kan också beskriva hur man undviker att ge en för enkel eller för fin bild av det förflutna.',
   '{古|ふる}いものが{歴史|れきし}の{文章|ぶんしょう}の{史料|しりょう}になる{方法|ほうほう}と、それを{解釈|かいしゃく}するときに{注意|ちゅうい}すべきことを{説明|せつめい}できるようになります。また、{過去|かこ}を{単純|たんじゅん}すぎたり{美|うつく}しすぎたりする{形|かたち}で{描|えが}かないための{方法|ほうほう}も{説明|せつめい}できます。',
   'C1', reading, conv, tags=['historia', 'metod', 'skrivande'])
