import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
reading = ('Vem bestämmer i EU?', [
 'EU har flera institutioner som delar på arbetet. EU-kommissionen lägger fram förslag till nya lagar. Där finns en kommissionär från varje medlemsland, och varje kommissionär har ansvar för ett område, till exempel handel eller miljö.',
 'Förslagen beslutas sedan av Europaparlamentet och ministerrådet tillsammans. Ledamöterna i Europaparlamentet väljs av medborgarna i ett EU-val vart femte år. Det senaste valet var 2024. I ministerrådet möts ministrar från alla medlemsländer, och vilka ministrar som kommer beror på frågan.',
 'Ett medlemsland i taget har ordförandeskapet i ministerrådet under sex månader. Landet leder då mötena och försöker få alla att komma överens. Sverige hade ordförandeskapet senast våren 2023.',
 'Ofta beslutar EU om ett direktiv. Det säger vilket mål länderna ska nå, men varje land måste själv skriva in reglerna i sina egna lagar. EU-domstolen ser till att EU:s lagar betyder samma sak i alla länder.',
 'De stora frågorna om vilken väg EU ska gå diskuteras i Europeiska rådet, där stats- och regeringscheferna möts. En viktig del av EU är den inre marknaden. Där kan varor, tjänster, pengar och människor röra sig fritt mellan länderna.'],
 [ch('q1', 'detail', 'Vem lägger fram förslag till nya lagar i EU?', ['EU-kommissionen', 'Europaparlamentet', 'EU-domstolen', 'Europeiska rådet'],
     'EU-kommissionen lägger fram förslag till nya lagar.', '{新|あたら}しい{法律|ほうりつ}の{案|あん}を{出|だ}すのは{欧州委員会|おうしゅういいんかい}です。'),
  ch('q2', 'detail', 'Hur ofta är det EU-val?', ['Vart femte år', 'Varje år', 'Vart fjärde år', 'Var sjätte månad'],
     'Ledamöterna i Europaparlamentet väljs av medborgarna i ett EU-val vart femte år.', '{欧州議会選挙|おうしゅうぎかいせんきょ}は5{年|ねん}ごとに{行|おこな}われます。'),
  tf('q3', 'detail', 'Sverige har ordförandeskapet i ministerrådet hela tiden.', False,
     'Ett medlemsland i taget har ordförandeskapet i ministerrådet under sex månader.', '{議長国|ぎちょうこく}は{一国|いっこく}ずつ{六|ろく}か{月|げつ}{務|つと}めます。'),
  ch('q4', 'usage', 'Vad måste ett land göra efter ett direktiv från EU?', ['Skriva in reglerna i sina egna lagar', 'Ingenting, det gäller direkt', 'Ordna ett nytt EU-val', 'Fråga EU-domstolen'],
     'Det säger vilket mål länderna ska nå, men varje land måste själv skriva in reglerna i sina egna lagar.', '{指令|しれい}を{受|う}けた{国|くに}は、その{規則|きそく}を{自国|じこく}の{法律|ほうりつ}に{取|と}り{入|い}れなければなりません。'),
  tf('q5', 'inference', 'Tack vare den inre marknaden kan en svensk arbeta i ett annat medlemsland.', True,
     'Där kan varor, tjänster, pengar och människor röra sig fritt mellan länderna.', '{単一市場|たんいつしじょう}では{人|ひと}も{自由|じゆう}に{移動|いどう}できるので、ほかの{加盟国|かめいこく}で{働|はたら}けます。')])
conv = ('Det är snart EU-val, och du pratar med en vän som inte vet om hon ska rösta.',
 ['Varför är det viktigt att rösta i EU-valet?', 'Vilka frågor tycker du att EU ska bestämma om?',
  'Vad är bra och dåligt med den inre marknaden?', 'Skulle du vilja arbeta eller studera i ett annat land i EU?'])
fo(261, 'sa-beslutar-eu', 'Så beslutar EU', 'EUの{決定|けってい}のしくみ',
   'Lär dig förklara vad EU:s institutioner gör och hur en ny lag i EU blir till, från förslag till direktiv.',
   'EUの{各機関|かくきかん}が{何|なに}をしているか、そして{新|あたら}しい{法律|ほうりつ}が{提案|ていあん}から{指令|しれい}になるまでの{流|なが}れを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['politik', 'EU', 'internationellt'],
   factSources=[('Senaste valet till Europaparlamentet hölls 2024; val vart femte år', 'Europaparlamentet / Valmyndigheten', 'årligen'),
                ('Sverige hade ordförandeskapet i EU:s ministerråd första halvåret 2023', 'Regeringskansliet', 'aldrig')])
