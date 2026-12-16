import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.dragkraft.1', explanation={'sv': 'Dragkraft är ett ord från tekniken. Ju mer gas motorn blåser ut, och ju snabbare gasen går, desto större blir dragkraften. När en raket ska lyfta måste dragkraften vara större än raketens tyngd, annars kommer raketen inte upp från marken. I vardagen kan dragkraft också betyda att något lockar många människor.',
 'ja': '「dragkraft」は{技術|ぎじゅつ}の{言葉|ことば}です。エンジンが{噴|ふ}き{出|だ}すガスが{多|おお}く、{速|はや}いほど、{推力|すいりょく}は{大|おお}きくなります。ロケットが{飛|と}び{立|た}つときは、{推力|すいりょく}がロケットの{重|おも}さより{大|おお}きくないと、ロケットは{地面|じめん}から{上|あ}がりません。ふだんの{言葉|ことば}では「{人|ひと}を{引|ひ}きつける{力|ちから}」という{意味|いみ}にもなります。'})
reading = ('Jetmotorn från start till landning', [
 'Nästan alla stora passagerarplan i dag är jetplan. Under varje vinge hänger en jetmotor, och den arbetar på samma sätt under hela resan: luft in fram, eld i mitten och heta gaser ut bak.',
 'Längst fram sitter luftintaget, en stor rund öppning med en fläkt. Den suger in enorma mängder luft varje sekund. Luften trycks ihop och leds in i brännkammaren. Där sprutas bränsle in, och blandningen brinner hela tiden vid en temperatur på över tusen grader.',
 'De heta gaserna rusar sedan ut bakåt som en kraftig avgasstråle. Det är den som ger dragkraften. Därför får ingen stå bakom ett jetplan när motorerna går. Vid starten ger motorerna nästan full dragkraft, och när farten är tillräckligt hög lyfter planet. Sedan fortsätter det att stiga tills det når sin höjd.',
 'Inför landningen drar piloten ner motorerna nästan helt. Planet kan då glidflyga en lång sträcka mot flygplatsen, eftersom vingarna fortfarande ger lyftkraft. Det sparar mycket bränsle. Det har till och med hänt att stora jetplan har fått slut på bränsle och ändå kunnat glidflyga ända fram till en bana.',
 'Stridsflygplan har ofta en efterbrännare längst bak i motorn. Där sprutas extra bränsle in i avgasstrålen, och en lång eld syns bakom planet. Dragkraften ökar kraftigt, men bränslet tar slut fort. Därför används efterbrännaren bara korta stunder, till exempel vid en snabb start.'],
 [ch('q1', 'detail', 'Var brinner bränslet i en jetmotor?', ['I brännkammaren', 'I luftintaget', 'I vingen', 'I avgasstrålen'],
     'Luften trycks ihop och leds in i brännkammaren.', '{空気|くうき}は{圧縮|あっしゅく}されて、{燃焼室|ねんしょうしつ}に{送|おく}られます。'),
  tf('q2', 'detail', 'Det är farligt att stå bakom ett jetplan när motorerna går.', True,
     'Därför får ingen stå bakom ett jetplan när motorerna går.', 'そのため、エンジンが{動|うご}いているときは、だれもジェット{機|き}の{後|うし}ろに{立|た}ってはいけません。'),
  ch('q3', 'usage', 'Vad gör planet efter att det har lyft?', ['Det stiger tills det når sin höjd', 'Det glidflyger mot marken', 'Det stänger av motorerna', 'Det slår på efterbrännaren'],
     'Sedan fortsätter det att stiga tills det når sin höjd.', 'その{後|あと}、{予定|よてい}の{高度|こうど}に{達|たっ}するまで{上昇|じょうしょう}を{続|つづ}けます。'),
  ch('q4', 'inference', 'Varför kan ett plan glidflyga utan full dragkraft?', ['Vingarna ger fortfarande lyftkraft', 'Avgasstrålen blir starkare', 'Luftintaget stängs', 'Brännkammaren blir varmare'],
     'Planet kan då glidflyga en lång sträcka mot flygplatsen, eftersom vingarna fortfarande ger lyftkraft.', '{翼|つばさ}がまだ{揚力|ようりょく}を{生|う}んでいるので、{飛行機|ひこうき}は{空港|くうこう}に{向|む}かって{長|なが}い{距離|きょり}を{滑空|かっくう}できます。'),
  tf('q5', 'inference', 'En efterbrännare används oftast under hela resan.', False,
     'Därför används efterbrännaren bara korta stunder, till exempel vid en snabb start.', 'そのため、アフターバーナーはたとえば{急|いそ}いで{離陸|りりく}するときなど、{短|みじか}い{間|あいだ}しか{使|つか}われません。')])
conv = ('Ni sitter vid fönstret på ett jetplan som just ska starta.',
 ['Vad tycker du är mest spännande med en flygresa: när planet lyfter eller när det landar?', 'Märker du när motorerna ger mer dragkraft?',
  'Har du sett ett stridsflygplan flyga, till exempel på en flyguppvisning?', 'Tycker du att vi borde flyga mindre för miljöns skull?'])
fd(306, 'jetmotorn-fran-start-till-landning', 'Jetmotorn från start till landning', 'ジェットエンジン：{離陸|りりく}から{着陸|ちゃくりく}まで',
   'Lär dig förklara hur en jetmotor fungerar och vad motorerna gör när ett flygplan lyfter, flyger och landar.',
   'ジェットエンジンのしくみと、{飛行機|ひこうき}が{離陸|りりく}し、{飛|と}び、{着陸|ちゃくりく}するときにエンジンが{何|なに}をしているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'transport'])
