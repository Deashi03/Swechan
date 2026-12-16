import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Jordens två kalla ändar', [
 'Arktis och Antarktis är båda kalla och har mycket is, men de är mycket olika. Arktis är ett hav med land omkring. Antarktis är en kontinent med hav omkring.',
 'Mitt i Arktis ligger Norra ishavet. En stor del av det är täckt av is som flyter på vattnet. Runt havet finns de norra delarna av Europa, Asien och Nordamerika, och Grönland, som är världens största ö. Längst i norr i Norge ligger ögruppen Svalbard. Inuit har bott i Arktis i tusentals år, på Grönland och i norra Kanada och Alaska. De har levt av jakt och fiske i ett av jordens hårdaste klimat.',
 'Förr försökte många skepp hitta Nordvästpassagen, en väg från Atlanten till Stilla havet norr om Kanada. Isen gjorde resan nästan omöjlig. I dag smälter isen på sommaren, och fler skepp tar sig igenom. Ofta behövs ändå en isbrytare, ett starkt skepp som bryter sönder isen så att andra kan komma fram. Sverige har en isbrytare som används för forskning i Norra ishavet.',
 'Antarktis ligger runt Sydpolen och omges av Södra ishavet. Nästan hela kontinenten är täckt av en inlandsis som på vissa platser är flera kilometer tjock. Längs kusten glider isen ut över havet och bildar shelfis, som flyter men fortfarande sitter fast i land. Den största shelfisen är ungefär lika stor som Frankrike.',
 'Ingen människa bor fast på Antarktis, men flera länder har forskningsstationer där. Forskarna måste klara mycket hård kyla. Ofta kommer en snöstorm som gör att man inte ser någonting och inte kan gå ut på flera dagar.'],
 [ch('q1', 'detail', 'Vad är den viktigaste skillnaden mellan Arktis och Antarktis?', ['Arktis är ett hav, Antarktis är en kontinent', 'Arktis är mycket varmare', 'Antarktis har inga hav omkring sig', 'Det finns ingen is i Arktis'],
     'Arktis är ett hav med land omkring.', '{北極|ほっきょく}は{陸|りく}に{囲|かこ}まれた{海|うみ}で、{南極|なんきょく}は{海|うみ}に{囲|かこ}まれた{大陸|たいりく}です。'),
  tf('q2', 'detail', 'Inuit har bott i Arktis i tusentals år.', True,
     'Inuit har bott i Arktis i tusentals år, på Grönland och i norra Kanada och Alaska.', 'イヌイットは{何千年|なんぜんねん}も{前|まえ}から{北極|ほっきょく}{地方|ちほう}に{住|す}んでいます。'),
  ch('q3', 'usage', 'Vad gör en isbrytare?', ['Den bryter sönder isen så att andra skepp kan komma fram', 'Den mäter hur tjock isen är', 'Den bär flygplan över isen', 'Den smälter isen med varmt vatten'],
     'Ofta behövs ändå en isbrytare, ett starkt skepp som bryter sönder isen så att andra kan komma fram.', '{砕氷船|さいひょうせん}は{氷|こおり}を{割|わ}って、ほかの{船|ふね}が{進|すす}めるようにする{強|つよ}い{船|ふね}です。'),
  tf('q4', 'inference', 'Det är lättare att ta sig genom Nordvästpassagen i dag än förr.', True,
     'I dag smälter isen på sommaren, och fler skepp tar sig igenom.', '{今|いま}は{夏|なつ}に{氷|こおり}がとけるので、{通|とお}り{抜|ぬ}ける{船|ふね}が{増|ふ}えています。'),
  ch('q5', 'detail', 'Vad är shelfis?', ['Is som flyter på havet men sitter fast i land', 'Is som har fallit från himlen', 'Is på toppen av ett berg', 'Is som flyter fritt i havet'],
     'Längs kusten glider isen ut över havet och bildar shelfis, som flyter men fortfarande sitter fast i land.', '{棚氷|たなごおり}は{海|うみ}に{浮|う}いていますが、まだ{陸|りく}とつながっている{氷|こおり}です。')])
conv = ('Ni pratar om livet och forskningen i Arktis och Antarktis.',
 ['Skulle du vilja arbeta ett år på en forskningsstation i Antarktis? Varför?', 'Vad vet du om hur inuit lever i dag?',
  'Är det bra eller dåligt att fler skepp kan åka genom Nordvästpassagen?', 'Har du varit med om en snöstorm? Hur var det?'])
fd(519, 'arktis-och-antarktis', 'Arktis och Antarktis', '{北極|ほっきょく}と{南極|なんきょく}',
   'Lär dig jämföra jordens två polarområden och beskriva hur människor har levt, rest och forskat där.',
   '{地球|ちきゅう}の{二|ふた}つの{極地|きょくち}を{比|くら}べ、{人|ひと}びとがそこでどのように{暮|く}らし、{旅|たび}をし、{研究|けんきゅう}してきたかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['geografi', 'polarområden'])
