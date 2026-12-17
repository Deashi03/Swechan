import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.kåda.1', defSv='En klibbig vätska som kommer ut ur ett barrträd, till exempel när stammen har skadats.',
    defJa='{幹|みき}が{傷|きず}ついたときなどに、{針葉樹|しんようじゅ}から{出|で}てくるべたべたした{液体|えきたい}。')
fix('s.enbuske.1', defSv='Ett lågt barrträd med vassa barr. Det växer ofta på torr mark.',
    defJa='{先|さき}のとがった{針葉|しんよう}をもつ{背|せ}の{低|ひく}い{針葉樹|しんようじゅ}。{乾|かわ}いた{土地|とち}によく{生|は}える。')
fix('s.ädellövträd.1', defSv='Vissa lövträd som är värdefulla och växer mest i södra Sverige, till exempel ek, bok, ask, lönn och alm.',
    defJa='ナラ、ブナ、トネリコ、カエデ、ニレなど、おもにスウェーデン{南部|なんぶ}に{生|は}える{価値|かち}の{高|たか}い{広葉樹|こうようじゅ}。',
    examples=[{'sv': 'Ek och bok är två vanliga ädellövträd.', 'ja': 'ナラとブナは、よくある{貴重|きちょう}な{広葉樹|こうようじゅ}です。'},
              {'sv': 'Lönn och alm räknas också till ädellövträden.', 'ja': 'カエデとニレも{貴重|きちょう}な{広葉樹|こうようじゅ}に{数|かぞ}えられます。'}],
    explanation={'sv': 'Ädellövträd är ett ord som används i Sverige om vissa lövträd: ek, bok, ask, alm, lönn och några till. De kräver ett ganska varmt klimat och växer därför mest i södra Sverige. Träet är hårt och fint, och skogar med ädellövträd har ofta många ovanliga djur och växter. Därför har de ett särskilt skydd i lagen.',
     'ja': '「ädellövträd」は、スウェーデンで{特定|とくてい}の{広葉樹|こうようじゅ}をまとめて{呼|よ}ぶ{言葉|ことば}です。ナラ、ブナ、トネリコ、ニレ、カエデなどがふくまれます。わりと{暖|あたた}かい{気候|きこう}が{必要|ひつよう}なので、おもにスウェーデン{南部|なんぶ}に{生|は}えています。{木材|もくざい}は{固|かた}くて{上質|じょうしつ}で、こうした{木|き}の{森|もり}には{珍|めずら}しい{動物|どうぶつ}や{植物|しょくぶつ}が{多|おお}くいます。そのため、{法律|ほうりつ}で{特別|とくべつ}に{保護|ほご}されています。'})

reading = ('En vinterpromenad bland barrträden', [
 'Det är december, och Kenji hälsar på sin kollega Anna i Dalarna. De går ut i skogen. Marken är vit av snö, men träden är gröna. – De flesta barrträd är vintergröna, förklarar Anna. Därför ser skogen grön ut även på vintern.',
 'Anna visar skillnaden mellan granen och tallen. Granen har korta barr och ser ut som en triangel. Tallen har längre barr, och högt upp är stammen nästan röd. Kenji tar i en gren på granen. – Barren är vassa! säger han.',
 'På tallens stam ser Kenji en gul och klibbig vätska. – Det är kåda, säger Anna. Den kommer ut när trädet har skadats. Vid vägen växer några enbuskar, och Anna berättar att hon använder enbär när hon lagar mat.',
 'Vid sjön står några träd utan barr. – Det är lärkar, säger Anna. De fäller barren på hösten, och en sort kommer faktiskt från Japan. Hon visar också en idegran i sin trädgård och höga tujor vid grannens hus. – Idegranen är vacker men giftig, säger hon. Ädellövträd som ek och bok växer mest i södra Sverige. Här i Dalarna är det mest barrträd.',
 'På vägen hem köper de en julgran. Anna tar också med några gröna grenar till trappan. – Ställ julgranen i vatten, annars börjar den barra snabbt, säger hon.',
 ], [
 ch('q1', 'cause', 'Varför ser skogen grön ut även på vintern?', ['Barrträden är vintergröna', 'Det har inte snöat än', 'Anna har planterat nya träd', 'Lövträden har kvar sina löv'],
    'De flesta barrträd är vintergröna, förklarar Anna.', 'ほとんどの{針葉樹|しんようじゅ}は{常緑|じょうりょく}だからです。'),
 ch('q2', 'detail', 'Hur ser granen ut, enligt Anna?', ['Den ser ut som en triangel', 'Den har långa barr två och två', 'Den har en röd stam högt upp', 'Den har platta, mjuka barr'],
    'Granen har korta barr och ser ut som en triangel.', 'トウヒは{三角形|さんかくけい}のような{形|かたち}をしています。'),
 ch('q3', 'usage', 'Vad är kåda?', ['En klibbig vätska från trädet', 'En sorts barr', 'Ett bär som man lagar mat med', 'En sjukdom i trädet'],
    'På stammen ser Kenji en gul och klibbig vätska. – Det är kåda.', 'やにとは、{木|き}から{出|で}るべたべたした{液体|えきたい}です。'),
 tf('q4', 'detail', 'Lärkarna behåller sina barr hela vintern.', False,
    'De fäller barren på hösten.', 'カラマツは{秋|あき}に{針葉|しんよう}を{落|お}とします。'),
 tf('q5', 'inference', 'Om julgranen inte står i vatten tappar den snabbare sina barr.', True,
    'Ställ julgranen i vatten, annars börjar den barra snabbt.', '{水|みず}につけないと、ツリーは{早|はや}く{葉|は}を{落|お}とします。'),
 ])
conv = ('Ni pratar om barrträd och om träd i olika länder.',
 ['Vilka barrträd finns där du kommer ifrån?', 'Har du haft en julgran någon gång?', 'Vad tycker du om doften av gran och tall?', 'Vilka träd är gröna hela året i Japan?'])
v3(150, 'barrtrad', 'Barrträd', '{針葉樹|しんようじゅ}',
   'Lär dig skilja gran, tall och andra barrträd åt, varför de flesta barrträd är gröna på vintern och vilka som är giftiga eller används till jul och i matlagning.',
   'トウヒやマツなどの{針葉樹|しんようじゅ}の{見分|みわ}け{方|かた}、ほとんどの{針葉樹|しんようじゅ}が{冬|ふゆ}も{緑|みどり}である{理由|りゆう}、そして{毒|どく}のある{木|き}や、クリスマスや{料理|りょうり}に{使|つか}われる{木|き}について{学|まな}びます。',
   'B1', reading, conv, tags=['natur', 'växter', 'träd'])
