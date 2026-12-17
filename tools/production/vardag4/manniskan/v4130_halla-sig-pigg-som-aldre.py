import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Ingrid går en kurs', [
 'Ingrid är sjuttiofyra år och bor sedan två år på ett seniorboende i Lund. Hon har en egen lägenhet, men i huset finns också ett stort rum där de som bor där kan träffas och dricka kaffe.',
 'I höstas började Ingrid läsa en kurs i historia. – Ålder är bara en siffra, säger hon och skrattar. Första veckan fick alla lära sig studieteknik: hur man antecknar, hur man repeterar och hur man planerar sin tid. Nu brukar hon läsa på varje kväll innan lektionen.',
 'Ingrid vill hålla sig i form. Hon promenerar varje morgon och tränar i en grupp två gånger i veckan. Ledaren säger att det är bra att stå på ett ben, för då tränar man balanssinnet.',
 'Hennes granne Per är äldre och mer skröplig. Han har ramlat två gånger i vinter och kan inte längre gå till bussen. Därför åker han färdtjänst när han ska till vårdcentralen.',
 'Per har också svårt att minnas. Han har en stor kalender på väggen och lappar på kylskåpet som minnesstöd. Varje fredag löser han och Ingrid korsord tillsammans. – Det är min minnesträning, säger Per.'],
 [ch('q1', 'detail', 'Var bor Ingrid?', ['På ett seniorboende', 'Hos sin dotter', 'I ett stort hus på landet', 'På ett sjukhus'],
     'Ingrid är sjuttiofyra år och bor sedan två år på ett seniorboende i Lund.', 'イングリッドは2{年前|ねんまえ}からルンドのシニア{向|む}け{住宅|じゅうたく}に{住|す}んでいます。'),
  ch('q2', 'usage', 'Vad menar Ingrid med ”Ålder är bara en siffra”?', ['Man kan lära sig nya saker hur gammal man än är.', 'Hon vet inte hur gammal hon är.', 'Hon tycker om matematik.', 'Det är svårt att studera när man är gammal.'],
     '– Ålder är bara en siffra, säger hon och skrattar.', '{何歳|なんさい}でも{新|あたら}しいことを{学|まな}べる、という{意味|いみ}で{言|い}っています。'),
  tf('q3', 'detail', 'Ingrid förbereder sig inför varje lektion.', True,
     'Nu brukar hon läsa på varje kväll innan lektionen.', '{毎晩|まいばん}、{授業|じゅぎょう}の{前|まえ}によく{予習|よしゅう}しています。'),
  tf('q4', 'inference', 'Per åker buss till vårdcentralen.', False,
     'Därför åker han färdtjänst när han ska till vårdcentralen.', 'ペールはバス{停|てい}まで{歩|ある}けないので、{移送|いそう}サービスを{使|つか}います。'),
  ch('q5', 'detail', 'Vad gör Per för att komma ihåg saker?', ['Han har en kalender och lappar.', 'Han tränar i en grupp.', 'Han läser en kurs.', 'Han ringer Ingrid varje dag.'],
     'Han har en stor kalender på väggen och lappar på kylskåpet som minnesstöd.', '{壁|かべ}の{大|おお}きなカレンダーと{冷蔵庫|れいぞうこ}のメモを、{記憶|きおく}を{助|たす}けるものとして{使|つか}っています。')])
conv = ('Ni pratar om att bli äldre och om att fortsätta lära sig nya saker.',
 ['Vad gör du för att hålla dig i form?', 'Vilken studieteknik fungerar bäst för dig?',
  'Hur bor äldre människor i Japan?', 'Vad skulle du vilja lära dig när du blir pensionär?'])
v4(130, 'halla-sig-pigg-som-aldre', 'Hålla sig pigg som äldre', '{年|とし}をとっても{元気|げんき}でいること',
   'Lär dig prata om hur äldre människor bor, tränar och lär sig nya saker och om hjälp som finns för den som behöver det.',
   '{高齢者|こうれいしゃ}の{住|す}まい、{運動|うんどう}、{新|あたら}しいことを{学|まな}ぶこと、そして{必要|ひつよう}な{人|ひと}のための{支援|しえん}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'äldre', 'hälsa'])
