import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *

fix('s.etymologi.2', defSv='Den vetenskap som tar reda på var ord kommer ifrån och hur de har förändrats.')

reading = ('Fåtölj, trottoar och mejl', [
 'Yuki och hennes vän Anna besöker ett slott utanför Stockholm. Där kan man se hur adeln levde på 1700-talet. I ett rum står en fin fåtölj, en byrå och ett gammalt paraply. – Alla de här orden kommer från franskan, säger Anna. Det ser man om man slår upp deras etymologi i en stor ordbok.',
 'På 1600- och 1700-talen var franska det fina språket i Europa. Vid hovet och bland adeln talade man gärna franska, eftersom det lät förnämt. Kung Gustav III älskade fransk kultur. Han och hans gäster samlades i salongen, och många franska ord för möbler, kläder och mat kom till svenskan.',
 '– Men på franska stavas orden på ett annat sätt, säger Yuki. – Ja, vi har försvenskat stavningen, förklarar Anna. Vi skriver fåtölj och trottoar som de låter på svenska. Därför ser orden svenska ut i dag.',
 'Efter andra världskriget blev engelska det viktigaste internationella språket. I dag lånar svenskan mest från engelskan, och ett sådant lån kallas anglicism. Vissa anglicismer, som jobb och mejl, har fått svensk stavning. Andra, som feedback, ersätter ibland svenska ord som återkoppling.',
 '– Om man blandar in för många engelska ord kallas det svengelska, säger Anna. Och vissa modeord försvinner efter några år. Yuki skrattar. – I Japan har vi många ord som ser engelska ut men som inte används så på engelska.',
 ], [
  ch('q1', 'detail', 'Var kan man se hur adeln levde på 1700-talet?', ['På ett slott utanför Stockholm', 'I en skola i Uppsala', 'På ett bibliotek i Göteborg', 'I en affär i Malmö'],
     'Yuki och hennes vän Anna besöker ett slott utanför Stockholm.', 'ストックホルム{郊外|こうがい}のお{城|しろ}です。'),
  ch('q2', 'inference', 'Varför talade man gärna franska vid hovet?', ['Det lät förnämt', 'Alla kungar var franska', 'Det var lätt att lära sig', 'Svenskan hade inga ord'],
     'Vid hovet och bland adeln talade man gärna franska, eftersom det lät förnämt.', 'フランス{語|ご}が{上品|じょうひん}に{聞|き}こえたからです。'),
  ch('q3', 'usage', 'Vad betyder det att man har försvenskat stavningen?', ['Att man skriver ordet som det låter på svenska', 'Att man har slutat använda ordet', 'Att man uttalar ordet på franska', 'Att ordet bara finns i ordböcker'],
     'Vi skriver fåtölj och trottoar som de låter på svenska.', 'スウェーデン{語|ご}の{発音|はつおん}どおりにつづるという{意味|いみ}です。'),
  tf('q4', 'detail', 'I dag lånar svenskan flest ord från franskan.', False,
     'I dag lånar svenskan mest från engelskan, och ett sådant lån kallas anglicism.', '{今|いま}は{英語|えいご}からいちばん{多|おお}く{借|か}りています。'),
  tf('q5', 'inference', 'Anna menar att alla modeord stannar kvar i språket.', False,
     'Och vissa modeord försvinner efter några år.', '{流行語|りゅうこうご}の{中|なか}には、{数年|すうねん}で{消|き}えるものもあります。'),
 ])
conv = ('Ni pratar om franska och engelska ord i svenskan och om lånord i era språk.',
 ['Vilka franska ord i svenskan känner du till?', 'Använder du många anglicismer när du pratar svenska eller japanska?', 'Tycker du att svengelska är ett problem eller något naturligt?', 'Vilket modeord hör du ofta just nu?'])
fd(40, 'franska-och-engelska-lanord', 'Franska och engelska lånord', 'フランス{語|ご}と{英語|えいご}からの{外来語|がいらいご}',
   'Lär dig förklara varför svenskan har fått många ord från franskan och engelskan och hur lånorden får svensk stavning.',
   'なぜスウェーデン{語|ご}がフランス{語|ご}と{英語|えいご}から{多|おお}くの{言葉|ことば}を{取|と}り{入|い}れたのか、そして{外来語|がいらいご}がどのようにスウェーデン{語|ご}のつづりになるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['språk', 'språkhistoria'])
