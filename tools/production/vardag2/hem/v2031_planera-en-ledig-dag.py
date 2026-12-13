import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('En ledig fredag', [
 'Aiko och Erik har tagit ledigt på fredag. Barnen är i skolan, så de har en hel ledig dag för sig själva.',
 '– Vad ska vi hitta på? frågar Erik. Har du något förslag? Aiko vill ta det lugnt, men Erik vill ha en aktivitet.',
 'Erik föreslår en dagstur till skärgården. – Det är ett populärt utflyktsmål, säger han. Men Aiko vill hellre lata sig hemma eller gå till badplatsen.',
 'Till slut gör de något spontant: de köper smörgåsar och har picknick i parken med en termos kaffe.',
 'Sedan går de på bio mitt på dagen. När filmen är slut tittar Aiko på den stora urtavlan på torget. Klockan är redan tre.',
 'Erik är nöjd. En oplanerad dag kan bli den bästa, tycker han. – Nästa gång ska vi inte planera något alls, säger han.',
 ], [
  ch('q1', 'inference', 'Varför har Aiko och Erik en dag för sig själva?', ['Barnen är i skolan.', 'Barnen är hos farmor.', 'Barnen är på läger.', 'Barnen är sjuka.'],
     'Barnen är i skolan, så de har en hel ledig dag för sig själva.', '{子|こ}どもたちが{学校|がっこう}にいるので、{二人|ふたり}だけで{過|す}ごせます。'),
  ch('q2', 'usage', 'Aiko vill ”ta det lugnt”. Vad vill hon göra?', ['Vila och inte ha bråttom', 'Åka långt bort', 'Träna mycket', 'Städa hela huset'],
     'Aiko vill ta det lugnt, men Erik vill ha en aktivitet.', '「ta det lugnt」は、{急|いそ}がずにのんびり{休|やす}むという{意味|いみ}です。'),
  tf('q3', 'detail', 'De åker till skärgården.', False,
     'Till slut gör de något spontant: de köper smörgåsar och har picknick i parken med en termos kaffe.', '{群島|ぐんとう}には{行|い}かず、{公園|こうえん}でピクニックをします。'),
  ch('q4', 'detail', 'Vad gör de mitt på dagen?', ['Går på bio', 'Åker hem', 'Hämtar barnen', 'Handlar'],
     'Sedan går de på bio mitt på dagen.', 'お{昼|ひる}ごろ、{二人|ふたり}は{映画|えいが}を{見|み}に{行|い}きます。'),
  tf('q5', 'inference', 'Erik tyckte om den oplanerade dagen.', True,
     'En oplanerad dag kan bli den bästa, tycker han.', 'エリックは{満足|まんぞく}していて、{予定|よてい}のない{日|ひ}が{一番|いちばん}いい{日|ひ}になることもあると{思|おも}っています。'),
 ])
conv = ('Ni pratar om lediga dagar: om ni planerar eller gör saker spontant.',
 ['Vad gör du på en ledig dag?', 'Planerar du dina lediga dagar eller är du spontan?', 'Vilket utflyktsmål tycker du om?', 'Tittar du på klockan när du är ledig?'])
v2(31, 'planera-en-ledig-dag', 'Planera en ledig dag', '{休|やす}みの{日|ひ}の{計画|けいかく}',
   'Lär dig prata om vad du vill göra på en ledig dag, ge förslag och säga om du vill ha en plan eller hellre bara vila.',
   '{休|やす}みの{日|ひ}に{何|なに}をしたいかを{話|はな}し、{提案|ていあん}をして、{計画|けいかく}を{立|た}てたいか、ただ{休|やす}みたいかを{言|い}えるようになります。',
   'A2', reading, conv, tags=['vardag', 'planering'])
