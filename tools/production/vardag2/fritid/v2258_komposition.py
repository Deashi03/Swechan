import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.asymmetrisk.2', explanation={
    'sv': 'Något asymmetriskt har olika form eller vikt på höger och vänster sida, till exempel en tavla där det stora motivet står till vänster och himlen tar resten av bilden. En asymmetrisk bild kan ändå ha balans, om de olika delarna väger upp varandra. I japanska bilder och trädgårdar är asymmetriska former vanliga, medan många klassiska byggnader i Europa är symmetriska. Motsatsen är symmetrisk.',
    'ja': '「asymmetrisk」なものは、{左右|さゆう}で{形|かたち}や{重|おも}さがちがいます。たとえば、{大|おお}きな{題材|だいざい}が{左|ひだり}にあり、{残|のこ}りを{空|そら}が{占|し}めている{絵|え}です。{非対称|ひたいしょう}の{絵|え}でも、{各部分|かくぶぶん}がつり{合|あ}っていればバランスがとれます。{日本|にほん}の{絵|え}や{庭|にわ}では{非対称|ひたいしょう}の{形|かたち}がよく{見|み}られますが、ヨーロッパの{古典的|こてんてき}な{建物|たてもの}の{多|おお}くは{左右|さゆう}{対称|たいしょう}です。{反対|はんたい}の{言葉|ことば}は「symmetrisk」です。'})
fix('s.krita.1', explanation={
    'sv': 'Det finns olika slags kritor: mjuka kritor i många färger som barn ritar med, vit krita till svarta tavlor och mjuka kritor som konstnärer använder. På japanska har de ofta olika namn, men på svenska kallas alla krita.',
    'ja': 'クレヨンには{子|こ}どもが{使|つか}うたくさんの{色|いろ}のやわらかいもの、{黒板|こくばん}{用|よう}の{白|しろ}いチョーク、{画家|がか}が{使|つか}うやわらかいパステルなど、いろいろな{種類|しゅるい}があります。{日本語|にほんご}ではそれぞれ{名前|なまえ}がちがうことが{多|おお}いですが、スウェーデン{語|ご}ではどれも「krita」と{言|い}います。'})

reading = ('Kvällskurs i att rita', [
 'Yuki och Sara går på en kvällskurs i att rita varje tisdag. Läraren Lars har lagt fram kritor, tuschpennor och papper i olika format på borden. – I dag ska vi prata om komposition, säger han, alltså hur saker är placerade i en bild.',
 'Han visar en tavla med en röd båt i en hamn. – Båten är tavlans blickfång, säger Lars. Den står inte mitt i bilden, utan ungefär i gyllene snittet. Om båten stod i mitten skulle bilden bli lugnare men också lite tråkig.',
 '– Men bilden är ju asymmetrisk, säger Sara. Känns den inte tung på ena sidan? – Nej, svarar Lars. Den stora båten får balans av de små husen till höger. Och färgskalan är ganska mörk, så den röda båten syns ännu mer.',
 'Sedan får alla rita själva. Sara ritar först med tuschpenna och lägger sedan till färg med kritor. Yuki ritar ett träd och en sten och lämnar mycket av papperet vitt. – I Japan säger vi att det tomma är lika viktigt som det som är ritat, förklarar hon.',
 'Lars tittar länge på hennes bild. – Här finns en fin harmoni, säger han. Allt passar ihop, fast det är så lite på papperet.',
 ], [
  ch('q1', 'detail', 'Vad är blickfånget i tavlan som Lars visar?', ['En röd båt', 'Små hus till höger', 'Ett träd och en sten', 'En mörk himmel'],
     '– Båten är tavlans blickfång, säger Lars.', '{赤|あか}い{船|ふね}が、その{絵|え}の{目|め}を{引|ひ}くポイントです。'),
  ch('q2', 'inference', 'Varför syns den röda båten så tydligt?', ['Färgerna runt den är mörka', 'Den står mitt i bilden', 'Den är ritad med krita', 'Den är mycket liten'],
     'Och färgskalan är ganska mörk, så den röda båten syns ännu mer.', '{絵|え}の{色|いろ}が{全体|ぜんたい}に{暗|くら}いので、{赤|あか}い{船|ふね}がもっと{目立|めだ}ちます。'),
  ch('q3', 'usage', 'Vad menar Lars när han säger att bilden har balans?', ['Ingen sida känns för tung', 'Bilden är symmetrisk', 'Bilden är mycket stor', 'Bilden har bara en färg'],
     'Den stora båten får balans av de små husen till höger.', '{大|おお}きな{船|ふね}と{右|みぎ}の{小|ちい}さな{家々|いえいえ}がつり{合|あ}っていて、どちらの{側|がわ}も{重|おも}すぎません。'),
  tf('q4', 'detail', 'Sara ritar bara med kritor.', False,
     'Sara ritar först med tuschpenna och lägger sedan till färg med kritor.', 'サラはまずサインペンで{描|か}き、それからクレヨンで{色|いろ}をつけます。'),
  tf('q5', 'inference', 'Lars tycker om Yukis bild.', True,
     '– Här finns en fin harmoni, säger han.', 'ラーシュはユキの{絵|え}に{調和|ちょうわ}があるとほめています。'),
 ])
conv = ('Ni pratar om hur bilder är uppbyggda och om vad ni tittar på först i en bild.',
 ['Vad brukar du titta på först när du ser en tavla eller ett foto?', 'Tycker du bäst om symmetriska eller asymmetriska bilder?', 'Ritar du själv? Med vad: penna, krita eller tusch?', 'Vad tycker du om tanken på tomrum, ma, i japansk konst?'])
v2(258, 'komposition', 'Komposition', '{構図|こうず}',
   'Lär dig prata om hur en bild är uppbyggd: vad som syns först, var saker står och hur bilden får balans.',
   '{絵|え}がどのように{組|く}み{立|た}てられているか、{何|なに}が{最初|さいしょ}に{目|め}に{入|はい}るか、{物|もの}がどこにあり、どうやってバランスがとれるかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['konst', 'kultur', 'fritid'])
