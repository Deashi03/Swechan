import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.borst.1', defSv='De hårda hår som sitter på en pensel eller en borste.')
fix('s.spänna-upp.1', defSv='Dra ett tyg hårt över en ram och sätta fast det, så att det blir slätt.')

reading = ('Johan köper en duk', [
 'Johan har bestämt sig för att börja måla i olja. En lördag går han till en butik för konstnärsmaterial i Göteborg. Där finns hyllor med penslar i alla storlekar, från tunna som en blyertspenna till breda som en hand.',
 '– Vad är skillnaden på de här penslarna? frågar Johan. Expediten Maria visar honom. – Penslar med hårt borst passar för tjock oljefärg. Mjuka penslar är bättre för akvarell. Och ett långt skaft gör att du kan stå en bit från duken när du målar.',
 'Johan köper en duk av linne och ett staffli. Maria berättar att många konstnärer spänner upp duken själva. Man drar tyget över en kilram av trä och sätter fast det på baksidan med en häftpistol. Sedan grunderar man duken med vit färg, så att oljefärgen inte går in i tyget.',
 'Hemma väljer Johan en bred duk, eftersom han vill måla havet. Han doppar penseln i färgen och gör långa, breda penseldrag över duken. Efteråt torkar han av penslarna med papper och tvättar dem sedan i ljummet vatten med tvål.',
 'Efter en månad är målningen klar. Johan köper en enkel ram av trä, och hans dotter hjälper honom att hänga upp tavlan på väggen i hallen.',
 ], [
 ch('q1', 'detail', 'Var köper Johan sitt material?', ['I en butik för konstnärsmaterial', 'På nätet', 'På ett museum', 'I en mataffär'],
    'En lördag går han till en butik för konstnärsmaterial i Göteborg.', '{画材店|がざいてん}で{買|か}います。'),
 ch('q2', 'usage', 'Vilka penslar passar för tjock oljefärg?', ['Penslar med hårt borst', 'Mjuka penslar', 'Penslar med kort skaft', 'Tunna penslar'],
    'Penslar med hårt borst passar för tjock oljefärg.', '{毛|け}の{硬|かた}い{筆|ふで}が{向|む}いています。'),
 ch('q3', 'cause', 'Varför grunderar man duken?', ['Så att oljefärgen inte går in i tyget', 'Så att duken blir mjukare', 'Så att tyget sitter fast på ramen', 'Så att färgen torkar långsammare'],
    'Sedan grunderar man duken med vit färg, så att oljefärgen inte går in i tyget.', '{油絵|あぶらえ}の{具|ぐ}が{布|ぬの}にしみ{込|こ}まないようにするためです。'),
 tf('q4', 'detail', 'Johan väljer en hög och smal duk.', False,
    'Hemma väljer Johan en bred duk, eftersom han vill måla havet.', 'ヨハンは{横長|よこなが}のキャンバスを{選|えら}びました。'),
 tf('q5', 'inference', 'Med ett långt skaft kan man stå längre från duken.', True,
    'Och ett långt skaft gör att du kan stå en bit från duken när du målar.', '{柄|え}が{長|なが}いと、キャンバスから{少|すこ}し{離|はな}れて{描|か}けます。'),
 ])
conv = ('Ni pratar om verktyg och material för att måla.',
 ['Vilka verktyg skulle du köpa om du började måla?', 'Tycker du mer om breda eller höga tavlor? Varför?', 'Har du hängt upp tavlor hemma? Var hänger de?', 'Gör du hellre saker själv, som att spänna upp en duk, eller köper du dem färdiga?'])
v3(176, 'penslar-och-dukar', 'Penslar och dukar', '{筆|ふで}とキャンバス',
   'Att välja och använda verktyg för måleri: hur penslar skiljer sig åt, hur en duk spänns upp och förbereds, hur man tar hand om penslarna, och hur den färdiga tavlan kommer upp på väggen.',
   '{絵|え}を{描|か}く{道具|どうぐ}の{選|えら}び{方|かた}と{使|つか}い{方|かた}：{筆|ふで}の{違|ちが}い、キャンバスの{張|は}り{方|かた}と{準備|じゅんび}、{筆|ふで}の{手入|てい}れ、そしてできあがった{絵|え}を{壁|かべ}に{掛|か}けるまでを{学|まな}びます。',
   'B1', reading, conv, tags=['konst', 'måleri', 'kultur'])
