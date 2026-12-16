import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.matris.1', defSv='En tabell av tal som står i rader och kolumner, ofta inom stora parenteser.',
 defJa='{数|かず}を{行|ぎょう}と{列|れつ}に{並|なら}べた{表|ひょう}。ふつう{大|おお}きなかっこで{囲|かこ}む。')
reading = ('Pilar med storlek och riktning', [
 'Vissa storheter kan man beskriva med ett enda tal, till exempel temperatur. Andra behöver både en storlek och en riktning. Ett flygplan som flyger 200 meter per sekund mot norr har en hastighet som är en vektor. Man ritar en vektor som en pil.',
 'I ett koordinatsystem skriver man en vektor med två komponenter. Vektorn (3, 4) går 3 steg åt sidan och 4 steg uppåt. Dess belopp, alltså pilens längd, är 5, enligt Pythagoras sats. En vektor med beloppet 1 kallas en enhetsvektor. Vektorerna (1, 0) och (0, 1) är enhetsvektorer längs axlarna.',
 'Man adderar vektorer komponent för komponent: (3, 4) + (−1, 0) = (2, 4). Om vinden blåser från öster ändras alltså flygplanets väg. Därför är vindriktningen viktig när man räknar ut en resa. Om två vektorer är lika långa men har motsatt riktning blir summan nollvektorn, (0, 0).',
 'En vektor kan också beskriva en förskjutning. Vektorn (4, 0) flyttar en figur fyra rutor åt höger, utan att vrida den eller ändra dess storlek.',
 'När man har många vektorer på en gång kan man ställa upp talen i en matris, en tabell med rader och kolumner. Matriser används till exempel i datorer för att flytta och vrida bilder på en skärm.'],
 [ch('q1', 'detail', 'Vad behöver en vektor, enligt texten?', ['En storlek och en riktning', 'Bara en storlek', 'Bara en riktning', 'Rader och kolumner'],
     'Andra behöver både en storlek och en riktning.', 'ベクトルには{大|おお}きさと{向|む}きの{両方|りょうほう}が{必要|ひつよう}です。'),
  ch('q2', 'detail', 'Hur långt är beloppet av vektorn (3, 4)?', ['5', '3', '4', '7'],
     'Dess belopp, alltså pilens längd, är 5, enligt Pythagoras sats.', 'ピタゴラスの{定理|ていり}により、ベクトル(3, 4)の{大|おお}きさは5です。'),
  tf('q3', 'usage', 'Vektorn (0, 1) är en enhetsvektor.', True,
     'Vektorerna (1, 0) och (0, 1) är enhetsvektorer längs axlarna.', '(0, 1) は{長|なが}さが1なので{単位|たんい}ベクトルです。'),
  tf('q4', 'inference', 'Två lika långa vektorer med motsatt riktning ger en lång vektor tillsammans.', False,
     'Om två vektorer är lika långa men har motsatt riktning blir summan nollvektorn, (0, 0).', '{同|おな}じ{長|なが}さで{逆向|ぎゃくむ}きのベクトルを{足|た}すと、ゼロベクトルになります。'),
  ch('q5', 'detail', 'Vad gör förskjutningen (4, 0)?', ['Flyttar en figur fyra rutor åt höger', 'Vrider en figur', 'Gör en figur fyra gånger större', 'Flyttar en figur fyra rutor uppåt'],
     'Vektorn (4, 0) flyttar en figur fyra rutor åt höger, utan att vrida den eller ändra dess storlek.', '(4, 0) は{図形|ずけい}を{右|みぎ}へ4マス{動|うご}かします。')])
conv = ('Ni pratar om saker som har både storlek och riktning.',
 ['Vilka saker i vardagen har en riktning, och vilka har det inte?', 'Hur påverkar vindriktningen dig när du cyklar eller går?',
  'Hur skulle du beskriva vägen från ditt hem till skolan med några vektorer?', 'Var tror du att datorer använder matriser?'])
fo(68, 'vektorer', 'Vektorer', 'ベクトル',
   'Lär dig beskriva storheter som har både storlek och riktning, räkna med dem och använda dem för att beskriva hur något flyttas.',
   '{大|おお}きさと{向|む}きをもつ{量|りょう}を{説明|せつめい}し、それを{使|つか}って{計算|けいさん}したり、ものの{移動|いどう}を{表|あらわ}したりできるようになります。',
   'B2', reading, conv, tags=['matematik', 'geometri'])
