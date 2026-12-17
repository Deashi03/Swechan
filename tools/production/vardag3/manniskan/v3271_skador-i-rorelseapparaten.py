import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.stukning.1', synonyms=[{'senseId': 's.svullen.1', 'relation': 'related'}], explanation={
    'sv': 'En stukning är en skada på ledbanden runt en led, oftast i fotleden, när man har vrickat sig. Leden blir tjock, blå och gör ont, men inget ben har gått av. Man ska ofta lägga något kallt på den, ha foten högt och vila. Stukning är ett lite mer formellt ord för att man har vrickat foten.',
    'ja': '「stukning」は、ひねったときに{関節|かんせつ}のまわりの{靭帯|じんたい}をけがすることで、たいていは{足首|あしくび}に{起|お}こります。{関節|かんせつ}が{腫|は}れて{青|あお}くなり{痛|いた}みますが、{骨|ほね}は{折|お}れていません。{冷|つ}やして、{足|あし}を{高|たか}くして{休|やす}むのがよいとされます。「{足|あし}をくじいた」を{少|すこ}しかたく{言|い}う{言葉|ことば}です。'})
reading = ('En vinter med skador', [
 'Markus familj har haft en dålig vinter. I december vrickade Markus foten på isen utanför huset. Det gjorde mycket ont, och han åkte till akutmottagningen. Läkaren ville röntga foten. – Det är ingen fraktur, bara en stukning, sa hon efteråt. Han fick vila foten i två veckor.',
 'I februari var familjen i fjällen. Markus fru Lena bröt benet när hon åkte skidor. Det var ett riktigt benbrott, och hon fick gips på benet i sex veckor. Hon kunde inte jobba och satt hemma och läste böcker.',
 'Sonen Simon spelar fotboll. I mars fick han en sträckning i låret på en match. Två veckor senare var han tillbaka. Men hans kompis Albin fick en muskelbristning, och han får inte spela på flera månader.',
 'När gipset var borta behövde Lena träna benet. Hon gick till en sjukgymnast två gånger i veckan. Sjukgymnasten gav henne övningar som hon skulle göra hemma varje dag.',
 '– Nästa vinter köper vi broddar till hela familjen, säger Markus och skrattar. Och vi stannar hemma från fjällen!',
 ], [
  ch('q1', 'detail', 'Vad sa läkaren om Markus fot?', ['Det var en stukning, inte en fraktur.', 'Foten hade gått av på två ställen.', 'Han behövde gips.', 'Han måste opereras.'],
     '– Det är ingen fraktur, bara en stukning, sa hon efteråt.', '{骨折|こっせつ}ではなく、ねんざでした。'),
  ch('q2', 'detail', 'Hur länge hade Lena gips på benet?', ['Sex veckor', 'Två veckor', 'Tre månader', 'Ett år'],
     'Det var ett riktigt benbrott, och hon fick gips på benet i sex veckor.', '6{週間|しゅうかん}ギプスをしていました。'),
  tf('q3', 'usage', 'En muskelbristning läker snabbare än en sträckning.', False,
     'Men hans kompis Albin fick en muskelbristning, och han får inte spela på flera månader.', '{肉離|にくばな}れは、{軽|かる}い{筋|すじ}のけがより{治|なお}るのに{時間|じかん}がかかります。'),
  tf('q4', 'detail', 'Lena tränade med en sjukgymnast efter gipset.', True,
     'Hon gick till en sjukgymnast två gånger i veckan.', '{週|しゅう}に2{回|かい}、{理学療法士|りがくりょうほうし}のところへ{通|かよ}いました。'),
  ch('q5', 'inference', 'Varför vill Markus köpa broddar?', ['För att inte halka på isen', 'För att åka skidor', 'För att spela fotboll', 'För att gå till sjukgymnasten'],
     'I december vrickade Markus foten på isen utanför huset.', '{氷|こおり}の{上|うえ}で{足|あし}をくじいたので、{滑|すべ}らないようにしたいのです。'),
 ])
conv = ('Ni pratar om skador och om att bli bra igen.',
 ['Har du någon gång brutit armen eller benet? Vad hände?', 'Vad gör man när man har vrickat foten?', 'Hur kan man undvika en sträckning när man tränar?', 'Är det vanligt att halka på isen i Japan?'])
v3(271, 'skador-i-rorelseapparaten', 'Skador i rörelseapparaten', '{運動器|うんどうき}のけが',
   'Lär dig beskriva vanliga skador på ben, leder och muskler, förstå vad läkaren säger och berätta hur man tränar för att bli bra igen.',
   '{骨|ほね}・{関節|かんせつ}・{筋肉|きんにく}のよくあるけがを{説明|せつめい}し、{医師|いし}の{話|はなし}を{理解|りかい}し、{回復|かいふく}するためのトレーニングについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hälsa', 'skador', 'kroppen'])
