import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Ett sekel av förändring', [
 'Det osmanska riket hade länge varit starkt. Sultanens janitsjarer var bland de första soldaterna i Europa som hade gevär. Men under 1800-talet blev riket allt svagare, och efter första världskriget kom dess upplösning. Nationernas förbund gav Storbritannien och Frankrike mandat att styra de arabiska områdena. Frankrike fick Syrien och Libanon, och Storbritannien fick bland annat Irak och Palestina. Gränserna drogs ofta av politiker i Europa, utan att man frågade folken.',
 'Sionismen ville skapa ett land för judarna i Palestina, och många judar flyttade dit, särskilt efter Förintelsen. Den arabiska befolkningen i Palestina ville också ha ett eget land. År 1948 bildades staten Israel, och det blev krig med grannländerna. Omkring 700 000 människor från den arabiska befolkningen flydde eller tvingades bort, och många av dem och deras barn bor fortfarande i flyktingläger. Efter avtalen i Oslo år 1993 började en fredsprocess, men konflikten fortsätter.',
 'Under 1900-talet hittade man mycket olja i Mellanöstern. Oljan gav stora inkomster men också konflikter. Under en oljekris år 1973 blev oljan fyra gånger dyrare, och det märktes i hela världen.',
 'Egypten byggde på 1960-talet en stor damm i Nilen. Vattnet bakom dammen täckte stora delar av Nubien, och tiotusentals människor fick flytta. Gamla tempel flyttades till högre platser med hjälp av länder från hela världen.',
 'År 1979 kom en revolution i Iran. Kungen lämnade landet, och ayatollan Khomeini blev ledare för en republik som skulle styras enligt islam. År 2010 och 2011 krävde människor i flera arabiska länder frihet under arabiska våren. I Syrien blev det ett långt inbördeskrig, och miljontals människor flydde. En del av dem kom till Sverige.',
 ], [
  ch('q1', 'usage', 'Vad betydde det att Frankrike fick mandat över Syrien?', ['Frankrike fick styra landet under en tid', 'Frankrike köpte landet', 'Syrien blev en del av Frankrike för alltid', 'Syrien fick ett eget parlament i Paris'],
     'Nationernas förbund gav Storbritannien och Frankrike mandat att styra de arabiska områdena.', '{国際連盟|こくさいれんめい}は、イギリスとフランスにアラブの{地域|ちいき}を{統治|とうち}する{権利|けんり}を{与|あた}えました。'),
  tf('q2', 'inference', 'Folken i de arabiska områdena fick själva bestämma de nya gränserna.', False,
     'Gränserna drogs ofta av politiker i Europa, utan att man frågade folken.', '{国境|こっきょう}は、たいていそこに{住|す}む{人々|ひとびと}に{聞|き}かずに、ヨーロッパの{政治家|せいじか}によって{引|ひ}かれました。'),
  ch('q3', 'detail', 'Var bor många av flyktingarna från 1948 och deras barn i dag?', ['I flyktingläger', 'I Europa', 'I Nubien', 'I Oslo'],
     'Omkring 700 000 människor från den arabiska befolkningen flydde eller tvingades bort, och många av dem och deras barn bor fortfarande i flyktingläger.', '{約|やく}70{万人|まんにん}のアラブ{系|けい}の{住民|じゅうみん}が{逃|に}げたり{追|お}われたりし、その{多|おお}くと{子|こ}どもたちは{今|いま}も{難民|なんみん}キャンプで{暮|く}らしています。'),
  ch('q4', 'inference', 'Varför fick tiotusentals människor i Nubien flytta?', ['Vattnet bakom en ny damm täckte deras land', 'Det blev krig i området', 'Oljan tog slut', 'De ville bo i städerna'],
     'Vattnet bakom dammen täckte stora delar av Nubien, och tiotusentals människor fick flytta.', 'ダムの{水|みず}がヌビアの{広|ひろ}い{地域|ちいき}をおおい、{何万人|なんまんにん}もの{人々|ひとびと}が{移住|いじゅう}しなければなりませんでした。'),
  tf('q5', 'detail', 'Under oljekrisen år 1973 blev oljan billigare.', False,
     'Under en oljekris år 1973 blev oljan fyra gånger dyrare, och det märktes i hela världen.', '1973{年|ねん}の{石油危機|せきゆきき}では{石油|せきゆ}の{値段|ねだん}が{四倍|よんばい}になり、{世界中|せかいじゅう}に{影響|えいきょう}が{出|で}ました。'),
 ])
conv = ('Ni pratar om viktiga händelser i Mellanöstern under 1900-talet.',
 ['Vilka problem tror du att gränser som dragits utifrån kan skapa?', 'Vad tycker du är viktigast i en fredsprocess?', 'Hur påverkade oljekrisen Japan, tror du?', 'Är det rätt att flytta människor för att bygga en stor damm? Varför?'])
fd(401, 'mellanostern-under-1900-talet', 'Mellanöstern under 1900-talet', '20{世紀|せいき}の{中東|ちゅうとう}',
   'Lär dig om viktiga händelser i Mellanöstern under 1900-talet: de nya gränserna efter första världskriget, konflikten om Palestina, oljan och revolutionen i Iran.',
   '20{世紀|せいき}の{中東|ちゅうとう}での{重要|じゅうよう}な{出来事|できごと}、つまり{第一次世界大戦後|だいいちじせかいたいせんご}の{新|あたら}しい{国境|こっきょう}、パレスチナをめぐる{紛争|ふんそう}、{石油|せきゆ}、イラン{革命|かくめい}について{学|まな}びます。',
   'B2', reading, conv, tags=['historia', '1900-talet', 'Mellanöstern'])
