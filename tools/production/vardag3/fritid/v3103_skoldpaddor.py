import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.simfot.1', defSv='En platt fot som ett havslevande djur, till exempel en havssköldpadda, använder när det simmar.',
    defJa='ウミガメなど、{海|うみ}にすむ{動物|どうぶつ}が{泳|およ}ぐときに{使|つか}う{平|ひら}たい{足|あし}。',
    examples=[{'sv': 'Havssköldpaddan har stora simfötter och simmar långt.', 'ja': 'ウミガメには{大|おお}きなひれ{足|あし}があり、{遠|とお}くまで{泳|およ}ぎます。'}])

reading = ('En natt på stranden', [
 'Elin är på semester i Grekland med sin mamma. En kväll går de till en stor sandstrand med en guide. Guiden berättar att havssköldpaddor kommer upp på stranden på sommaren. Man får inte ha lampor på, för då blir djuren rädda.',
 'Efter en timme kommer en stor havssköldpadda upp ur vattnet. Hon kryper långsamt upp på sanden med sina simfötter. Sedan gräver hon ett djupt hål och lägger ägg i det, ungefär hundra stycken. Till sist ska hon gräva ner äggen. Sedan går hon tillbaka till havet.',
 '– Hon har vandrat långt för att komma hit, säger guiden. Många honor kommer tillbaka till stranden där de själva föddes. I havet äter olika havssköldpaddor till exempel sjögräs och maneter. Om ungefär två månader kommer de nykläckta ungarna upp ur sanden och springer mot vattnet. Det finns inte många havssköldpaddor kvar i världen, så stranden är skyddad.',
 'När Elin kommer hem till Sverige hälsar hon på sin morfar Per. Han har ett husdjur som heter Lilla Gröna. Det är en landsköldpadda som han har haft i fyrtio år. Hon är en växtätare och äter sallad, gräs och blommor. – Sköldpaddor är mycket långlivade, säger morfar. Hon kan bli äldre än jag!',
 'Elin tittar på det hårda skalet. Ryggskölden har ett vackert brunt och gult mönster. Lilla Gröna drar in huvudet när Elin kommer för nära. – En havssköldpadda kan inte göra så, säger Elin. Det berättade guiden. Morfar blir förvånad. Det visste han inte.',
 ], [
 ch('q1', 'detail', 'Varför får man inte ha lampor på stranden?', ['Djuren blir rädda', 'Det är för dyrt', 'Guiden vill sova', 'Det är inte mörkt'],
    'Man får inte ha lampor på, för då blir djuren rädda.', '{明|あ}かりがあると{動物|どうぶつ}がこわがるからです。'),
 ch('q2', 'detail', 'Vad gör havssköldpaddan med äggen till sist?', ['Hon gräver ner dem', 'Hon äter dem', 'Hon tar dem till havet', 'Hon lägger dem på en sten'],
    'Till sist ska hon gräva ner äggen. Sedan går hon tillbaka till havet.', '{最後|さいご}に{卵|たまご}を{砂|すな}に{埋|う}めます。'),
 ch('q3', 'usage', 'Vad menar morfar när han säger att sköldpaddor är långlivade?', ['Att de kan leva mycket länge', 'Att de är mycket stora', 'Att de äter mycket', 'Att de går långsamt'],
    '– Sköldpaddor är mycket långlivade, säger morfar.', '「långlivad」は{長生|ながい}きするという{意味|いみ}です。カメはとても{長|なが}く{生|い}きられます。'),
 tf('q4', 'detail', 'Stranden är skyddad eftersom det finns få havssköldpaddor kvar.', True,
    'Det finns inte många havssköldpaddor kvar i världen, så stranden är skyddad.', 'ウミガメが{少|すく}なくなったので、{砂浜|すなはま}は{守|まも}られています。'),
 tf('q5', 'inference', 'En havssköldpadda kan dra in huvudet under skalet.', False,
    '– En havssköldpadda kan inte göra så, säger Elin.', 'ウミガメは{首|くび}を{引|ひ}っ{込|こ}めることができません。'),
 ])
conv = ('Ni pratar om sköldpaddor och om att skydda djur.',
 ['Har du sett en sköldpadda i verkligheten?', 'Skulle du vilja ha en sköldpadda som husdjur? Varför eller varför inte?', 'Vad kan man göra för att skydda havssköldpaddor?', 'Vilka djur behöver vi skydda mest i dag?'])
v3(103, 'skoldpaddor', 'Sköldpaddor', 'カメ',
   'Du lär dig hur landsköldpaddor och havssköldpaddor lever, hur skalet skyddar dem och varför havssköldpaddornas stränder behöver skyddas.',
   'リクガメとウミガメの{暮|く}らし、{甲羅|こうら}がどのように{体|からだ}を{守|まも}るか、そしてウミガメが{卵|たまご}を{産|う}む{砂浜|すなはま}を{守|まも}る{必要|ひつよう}がある{理由|りゆう}を{学|まな}びます。',
   'B1', reading, conv, tags=['natur', 'djur', 'kräldjur'])
