import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.gränsfall.1', examples=[{'sv': 'Det här är ett gränsfall som lagen inte säger något tydligt om.', 'ja': 'これは、{法律|ほうりつ}がはっきり{述|の}べていない{境界例|きょうかいれい}です。'},
    {'sv': 'I gränsfall får domaren själv bedöma vad som är rätt.', 'ja': '{境界例|きょうかいれい}では、{裁判官|さいばんかん}が{何|なに}が{正|ただ}しいかを{自分|じぶん}で{判断|はんだん}してよいことになっています。'}])
fix('s.analogi.1', defSv='En jämförelse mellan två saker som liknar varandra. När man talar om lagar: att man använder en regel också i ett liknande fall som regeln inte nämner.',
    examples=[{'sv': 'Man kan dra en analogi mellan de två fallen.', 'ja': '{二|ふた}つの{事件|じけん}の{間|あいだ}で{類推|るいすい}することができます。'},
    {'sv': 'Regeln gäller för bilar, men domstolen använde den genom analogi också för bussar.', 'ja': 'その{規則|きそく}は{車|くるま}についてのものですが、{裁判所|さいばんしょ}は{類推|るいすい}によってバスにも{当|あ}てはめました。'}],
    explanation={'sv': 'En analogi bygger på likhet: om två fall liknar varandra, bör de kanske behandlas på samma sätt. Domstolar använder ibland analogi när lagen inte säger något om ett fall. Men man får aldrig använda analogi för att straffa någon, eftersom man bara får straffas för det som står i lagen.',
    'ja': '「analogi（{類推|るいすい}）」は{似|に}ていることに{基|もと}づきます。{二|ふた}つのケースが{似|に}ていれば、{同|おな}じように{扱|あつか}うべきかもしれません。{法律|ほうりつ}に{何|なに}も{書|か}かれていないとき、{裁判所|さいばんしょ}は{類推|るいすい}を{使|つか}うことがあります。しかし、だれかを{罰|ばっ}するために{類推|るいすい}を{使|つか}うことは{決|けっ}して{許|ゆる}されません。{人|ひと}は{法律|ほうりつ}に{書|か}かれていることでしか{罰|ばっ}せられないからです。'})
fix('s.sokratiskt-samtal.1', defSv='Ett samtal där man tillsammans försöker förstå en fråga genom att ställa frågor till varandra, utan att någon ger det rätta svaret.')

reading = ('Vad är en vän?', [
 'För mer än två tusen år sedan gick Sokrates runt på torget i Aten och filosoferade med alla som ville prata. Han sa att han inte visste svaren själv. I stället ställde han frågor och ifrågasatte det som andra tyckte var självklart. Platon skrev senare att filosofin börjar med förundran.',
 'I dag har Karins klass ett sokratiskt samtal. De sitter i en ring, och Karin är samtalsledare. Hon börjar med en öppen fråga: ”Vad är en vän?” Ingen får bara säga ja eller nej. Alla ska förklara sin tankegång.',
 'Johan svarar direkt: – En vän är någon som alltid håller med en. Det är hans utgångsläge. Karin ställer en följdfråga: – Kan en vän aldrig säga emot? Sara illustrerar med ett exempel: – Om min vän säger att jag sjunger fint fast jag sjunger fel, så hjälper det mig inte. Johan ändrar sin åsikt lite: en vän håller inte alltid med, men vill en väl.',
 'Sedan prövar gruppen ett gränsfall. Är en person som man bara pratar med på nätet en vän? Här tycker de olika. Kenji drar en analogi: – Förr skrev människor brev till varandra i många år utan att träffas, och de kallade sig ändå vänner. Karin påminner gruppen om att lyssna på varandra, även när man inte håller med.',
 'När lektionen är slut har klassen inget enda svar. – Men det är inte målet, säger Karin. I en filosofisk diskussion vill vi lyssna på varandra och förstå frågan bättre än när vi började.',
 ], [
 ch('q1', 'detail', 'Vad gjorde Sokrates på torget i Aten?', ['Han ställde frågor till människor', 'Han sålde böcker', 'Han gav alla de rätta svaren', 'Han skrev lagar'],
    'I stället ställde han frågor och ifrågasatte det som andra tyckte var självklart.', '{人々|ひとびと}に{質問|しつもん}をし、{当|あ}たり{前|まえ}とされていることを{問|と}い{直|なお}しました。'),
 ch('q2', 'usage', 'Vilken roll har Karin i samtalet?', ['Hon är samtalsledare', 'Hon bestämmer vem som har rätt', 'Hon sitter tyst och lyssnar', 'Hon skriver ner alla svar'],
    'De sitter i en ring, och Karin är samtalsledare.', 'カリンは{進行役|しんこうやく}です。'),
 ch('q3', 'inference', 'Vad vill Sara visa med sitt exempel?', ['Att en vän ibland måste säga emot', 'Att hon sjunger fint', 'Att Johan har rätt', 'Att vänner inte ska prata om musik'],
    'Om min vän säger att jag sjunger fint fast jag sjunger fel, så hjälper det mig inte.', '{本当|ほんとう}の{友|とも}だちは、ときには{反対|はんたい}のことも{言|い}うべきだと{示|しめ}しています。'),
 ch('q4', 'usage', 'Vad gör Kenji när han talar om människor som skrev brev till varandra?', ['Han drar en analogi', 'Han ställer en öppen fråga', 'Han leder samtalet', 'Han ändrar sin åsikt'],
    'Kenji drar en analogi: – Förr skrev människor brev till varandra i många år utan att träffas, och de kallade sig ändå vänner.', 'ケンジは、{手紙|てがみ}だけでつながっていた{昔|むかし}の{友|とも}だちと{比|くら}べて{類推|るいすい}しています。'),
 tf('q5', 'inference', 'Målet med samtalet var att hitta ett enda rätt svar.', False,
    'När lektionen är slut har klassen inget enda svar. – Men det är inte målet, säger Karin.', '{目的|もくてき}は{一|ひと}つの{正解|せいかい}を{見|み}つけることではありませんでした。'),
 ])
conv = ('Ni har ett eget sokratiskt samtal om en filosofisk fråga.', ['Vad är en vän? Förklara din tankegång.', 'Vilken följdfråga skulle du vilja ställa till Johan?', 'När har du omprövat en ståndpunkt efter ett samtal?', 'Hur kan man hålla isär personen och åsikten när man är oense?'])
fo(41, 'filosofisk-diskussion', 'Filosofisk diskussion', '{哲学的|てつがくてき}な{議論|ぎろん}',
   'Lär dig hur ett filosofiskt samtal går till, från Sokrates i Aten till ett sokratiskt samtal i klassrummet, och hur man lyssnar, ställer följdfrågor och prövar sina egna tankar.',
   'アテネのソクラテスから{教室|きょうしつ}でのソクラテス{式対話|しきたいわ}まで、{哲学的|てつがくてき}な{対話|たいわ}がどのように{進|すす}むか、そしてどのように{聞|き}き、さらに{質問|しつもん}し、{自分|じぶん}の{考|かんが}えを{確|たし}かめるかを{学|まな}びます。',
   'B2', reading, conv, tags=['filosofi', 'tänkande', 'samtal'])
