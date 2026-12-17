import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Små steg eller allt på en gång', [
 'Ett samhälle kan förändras på två sätt. Vid en revolution ändras allt snabbt, ofta med våld. Genom reformer ändras samhället steg för steg, genom beslut i riksdagen. I Sverige har man till stor del reformerat samhället på det andra sättet.',
 'I Sverige har ett parti sällan egen majoritet i riksdagen. Partierna måste därför samarbeta och kompromissa. En kompromiss betyder att alla ger lite och får lite. Ett känt exempel är krisuppgörelsen 1933, när två partier kom överens om en politik för att fler skulle få jobb.',
 'Stora reformer, som det nya pensionssystemet på 1990-talet, blir ofta blocköverskridande. När ett beslut har brett stöd och är väl förankrat hos väljarna, brukar det hålla länge. En pragmatisk politiker letar efter lösningar som fungerar, medan en mer radikal politiker vill ändra mycket på en gång. Många menar att samförstånd länge har varit en viktig del av svensk politik.',
 'Samförstånd behövs också nära människor. På landsbygden finns det i många byar ett byalag, som arbetar för att byn ska vara en bra plats att bo på, och en hembygdsförening, som tar vara på ortens historia och gamla hus. Föreningarna har ofta sina möten i bygdegården, där man också kan ha fester och kurser.',
 'I städerna kan grannarna i ett bostadsområde ordna en gårdsfest. När man planerar en sådan fest måste man också lyssna på varandra och förankra besluten, precis som i riksdagen.'],
 [ch('q1', 'detail', 'Hur förändras samhället vid en revolution?', ['Snabbt, ofta med våld', 'Steg för steg', 'Genom kompromisser', 'Inte alls'],
     'Vid en revolution ändras allt snabbt, ofta med våld.', '{革命|かくめい}では、{急|きゅう}に、しばしば{暴力|ぼうりょく}によってすべてが{変|か}わります。'),
  ch('q2', 'usage', 'Vilket ord passar? En politiker som vill ändra mycket på en gång är …', ['radikal', 'pragmatisk', 'blocköverskridande', 'förankrad'],
     'En pragmatisk politiker letar efter lösningar som fungerar, medan en mer radikal politiker vill ändra mycket på en gång.', 'たくさんのことを{一度|いちど}に{変|か}えたい{政治家|せいじか}は「radikal（{急進的|きゅうしんてき}）」です。'),
  tf('q3', 'inference', 'Ett beslut med brett stöd ändras ofta så fort det kommer en ny regering.', False,
     'När ett beslut har brett stöd och är väl förankrat hos väljarna, brukar det hålla länge.', '{幅広|はばひろ}い{支持|しじ}がある{決定|けってい}は、{長|なが}く{続|つづ}くことが{多|おお}いです。'),
  ch('q4', 'detail', 'Vad gör en hembygdsförening, enligt texten?', ['Tar vara på ortens historia och gamla hus', 'Bestämmer över riksdagen', 'Ordnar fester bara i städerna', 'Bygger nya vägar'],
     'På landsbygden finns det i många byar ett byalag, som arbetar för att byn ska vara en bra plats att bo på, och en hembygdsförening, som tar vara på ortens historia och gamla hus.', '{郷土史協会|きょうどしきょうかい}は、その{土地|とち}の{歴史|れきし}や{古|ふる}い{建物|たてもの}を{大切|たいせつ}に{守|まも}ります。'),
  tf('q5', 'detail', 'Föreningarna på landsbygden har ofta sina möten i bygdegården.', True,
     'Föreningarna har ofta sina möten i bygdegården, där man också kan ha fester och kurser.', '{地域|ちいき}の{団体|だんたい}は、よく{集会所|しゅうかいじょ}で{会議|かいぎ}を{開|ひら}きます。')])
conv = ('Ni pratar om att komma överens, i politiken och där man bor.',
 ['Är det bättre att förändra samhället steg för steg eller snabbt?', 'När har du själv gjort en kompromiss?',
  'Finns det föreningar som liknar byalag och hembygdsföreningar i Japan?', 'Har du varit på en gårdsfest eller en fest i ditt bostadsområde?'])
fd(103, 'samforstand-i-riksdag-och-forening', 'Samförstånd i riksdag och förening', '{国会|こっかい}と{地域団体|ちいきだんたい}での{合意|ごうい}',
   'Lär dig förklara hur politiska förändringar kan ske genom reformer och kompromisser, och hur människor kommer överens i föreningar där de bor.',
   '{政治|せいじ}の{変化|へんか}が{改革|かいかく}や{妥協|だきょう}によってどう{進|すす}むか、そして{人々|ひとびと}が{住|す}んでいる{地域|ちいき}の{団体|だんたい}でどのように{合意|ごうい}するかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['politik', 'samhälle'])
