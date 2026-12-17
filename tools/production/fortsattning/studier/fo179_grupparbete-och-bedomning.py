import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.rekvisita.1', defSv='Saker som används i en film, på tv eller på en teater, till exempel möbler, telefoner och koppar.',
    defJa='{映画|えいが}・テレビ・{劇|げき}で{使|つか}われる{物|もの}。たとえば{家具|かぐ}、{電話|でんわ}、カップなど。',
    explanation={'sv': 'Rekvisita är alla saker som används eller står i bild i en film, på tv eller på en teater: allt från en kopp och en tidning till en bil. Den som ansvarar för rekvisitan väljer saker som passar historien. Ibland betalar företag för att deras varor ska synas i en film. Ordet har ingen pluralform.',
    'ja': '「rekvisita」は、{映画|えいが}・テレビ・{劇|げき}で{使|つか}われたり{画面|がめん}に{映|うつ}ったりするすべての{物|もの}です。カップや{新聞|しんぶん}から{車|くるま}まであります。{小道具|こどうぐ}の{担当者|たんとうしゃ}は、{物語|ものがたり}に{合|あ}う{物|もの}を{選|えら}びます。{企業|きぎょう}がお{金|かね}を{払|はら}って、{自社|じしゃ}の{商品|しょうひん}を{映画|えいが}に{映|うつ}してもらうこともあります。{複数形|ふくすうけい}はありません。'})

reading = ('Ett grupparbete från början till slut', [
 'På universitetet är grupparbete ett vanligt sätt att arbeta. Ibland ska studenterna arbeta i par, och ibland är de fyra eller fem gruppmedlemmar. I en kurs på lärarutbildningen ska Ida, Oskar, Simon och Elin göra en kort teater om skolan och sedan hålla en presentation om hur de har arbetat.',
 'Det första de gör är en rollfördelning. Ida leder mötena, Simon skriver texten, Elin håller koll på tiden och Oskar ansvarar för rekvisitan: en kateder, några böcker och en gammal skolväska. Gruppen träffas oftast i köket i Elins studentkorridor, där det finns ett stort bord.',
 'Efter två veckor märker de att Oskar inte har gjort något. – Han åker snålskjuts på oss, säger Simon. Gruppen pratar med Oskar, och det visar sig att han inte förstod sin uppgift. Nu lovar han att dra sitt strå till stacken, och Elin hjälper honom att komma igång.',
 'Under arbetet träffar gruppen sin lärare två gånger. Läraren tittar på vad de har gjort och ger råd om nästa steg. Det kallas formativ bedömning: syftet är att hjälpa gruppen att bli bättre medan de arbetar, inte att sätta betyg.',
 'I slutet av kursen kommer den summativa bedömningen. Läraren ser teatern och lyssnar på presentationen, och sedan får varje student ett betyg. Eftersom alla ska bedömas för sig, måste varje gruppmedlem kunna berätta vad hen själv har gjort.',
 ], [
 ch('q1', 'detail', 'Var träffas gruppen oftast?', ['I köket i Elins studentkorridor', 'I ett klassrum', 'Hemma hos Oskar', 'På ett kafé'],
    'Gruppen träffas oftast i köket i Elins studentkorridor, där det finns ett stort bord.',
    'たいていエリンの{学生寮|がくせいりょう}の{台所|だいどころ}で{集|あつ}まります。'),
 ch('q2', 'detail', 'Vad ansvarar Oskar för?', ['Rekvisitan', 'Mötena', 'Tiden', 'Texten'],
    'Ida leder mötena, Simon skriver texten, Elin håller koll på tiden och Oskar ansvarar för rekvisitan: en kateder, några böcker och en gammal skolväska.',
    'オスカルは{小道具|こどうぐ}の{担当|たんとう}です。'),
 ch('q3', 'usage', 'Vad menar Simon när han säger att Oskar åker snålskjuts?', ['Att Oskar låter de andra göra jobbet', 'Att Oskar åker buss till mötena', 'Att Oskar jobbar mest av alla', 'Att Oskar är sjuk'],
    'Efter två veckor märker de att Oskar inte har gjort något.',
    'オスカルが{何|なに}もせず、ほかのメンバーの{努力|どりょく}にただ{乗|の}りしているという{意味|いみ}です。'),
 tf('q4', 'usage', 'När läraren ger råd medan gruppen arbetar är det en summativ bedömning.', False,
    'Det kallas formativ bedömning: syftet är att hjälpa gruppen att bli bättre medan de arbetar, inte att sätta betyg.',
    '{作業中|さぎょうちゅう}の{助言|じょげん}は{形成的評価|けいせいてきひょうか}です。'),
 tf('q5', 'inference', 'Alla i gruppen får automatiskt samma betyg.', False,
    'Eftersom alla ska bedömas för sig, måste varje gruppmedlem kunna berätta vad hen själv har gjort.',
    '{一人|ひとり}ずつ{評価|ひょうか}されるので、{全員|ぜんいん}が{同|おな}じ{成績|せいせき}になるとはかぎりません。'),
 ])
conv = ('Ni pratar om att arbeta i grupp.', ['Tycker du om grupparbeten? Varför eller varför inte?', 'Vilken roll tar du oftast i en grupp?', 'Vad gör man om någon åker snålskjuts?', 'Vilken sorts bedömning hjälper dig mest att lära dig?'])
fo(179, 'grupparbete-och-bedomning', 'Grupparbete och bedömning', 'グループワークと{評価|ひょうか}',
   'Du lär dig beskriva hur ett grupparbete går till, från rollfördelningen till presentationen, hur man löser problem när någon inte gör sin del och hur lärare bedömer arbetet under och efter kursen.',
   '{役割分担|やくわりぶんたん}から{発表|はっぴょう}まで、グループワークの{進|すす}め{方|かた}、{自分|じぶん}の{役割|やくわり}を{果|は}たさない{人|ひと}がいるときの{問題|もんだい}の{解決|かいけつ}、そして{先生|せんせい}がコースの{途中|とちゅう}と{最後|さいご}にどう{評価|ひょうか}するかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['utbildning', 'pedagogik', 'samarbete'])
