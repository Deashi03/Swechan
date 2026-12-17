import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
reading = ('Hur människor lär sig', [
 'Inlärning är det som händer när en människa lär sig något nytt, till exempel ord, regler eller rörelser. Forskare som studerar inlärning frågar sig varför vissa saker stannar i minnet och andra inte. Ett svar är att det är lättare att ta till sig ny kunskap om man har förkunskaper. Den som redan kan lite om ett ämne har något att bygga vidare på.',
 'Viljan att lära sig spelar också roll. En lärare kan motivera eleverna genom att ge dem uppgifter som känns viktiga. Men den starkaste kraften är ofta nyfikenhet, alltså viljan att veta mer. Ett barn som frågar varför himlen är blå lär sig för att det själv vill veta.',
 'I den svenska skolan syns detta på många sätt. Eleverna räcker upp handen i klassrummet när de vill fråga eller svara. Efter lektionerna har många skolor läxhjälp, där elever kan få stöd med det som var svårt. Även lunchrasten är viktig, eftersom hjärnan behöver mat och vila för att orka lära sig mer på eftermiddagen.',
 'När eleverna slutar nian får de sina slutbetyg. Med dem söker de till gymnasiet. Betygen visar vad eleven kan vid ett visst tillfälle, men de säger inte allt om hur hon kommer att lära sig i framtiden.',
 'Inlärningen tar nämligen inte slut när skolan är över. Tanken om livslångt lärande betyder att man fortsätter att lära sig hela livet, på jobbet, på kvällskurser eller på egen hand. I ett samhälle som förändras snabbt behöver många vuxna lära sig nya saker flera gånger.'],
 [ch('q1', 'detail', 'När räcker eleverna upp handen i klassrummet?', ['När de vill fråga eller svara', 'När lunchrasten börjar', 'När de vill gå hem', 'När de har fått sina betyg'],
     'Eleverna räcker upp handen i klassrummet när de vill fråga eller svara.', '{教室|きょうしつ}では、{生徒|せいと}は{質問|しつもん}したり{答|こた}えたりしたいときに{手|て}を{挙|あ}げます。'),
  tf('q2', 'detail', 'Eleverna använder sina slutbetyg när de söker till gymnasiet.', True,
     'Med dem söker de till gymnasiet.', '{生徒|せいと}は{卒業時|そつぎょうじ}の{成績|せいせき}を{使|つか}って{高校|こうこう}に{出願|しゅつがん}します。'),
  ch('q3', 'usage', 'Vilket ord passar? Det är lättare att lära sig om man har … i ämnet.', ['förkunskaper', 'lunchraster', 'slutbetyg', 'läxhjälp'],
     'Ett svar är att det är lättare att ta till sig ny kunskap om man har förkunskaper.', 'すでに{予備知識|よびちしき}（förkunskaper）があると、{新|あたら}しい{知識|ちしき}を{吸収|きゅうしゅう}しやすくなります。'),
  tf('q4', 'inference', 'Enligt texten visar slutbetygen exakt hur en elev kommer att lära sig senare i livet.', False,
     'Betygen visar vad eleven kan vid ett visst tillfälle, men de säger inte allt om hur hon kommer att lära sig i framtiden.', '{成績|せいせき}はある{時点|じてん}でできることを{示|しめ}すだけで、{将来|しょうらい}どう{学|まな}ぶかまではわかりません。'),
  ch('q5', 'inference', 'Varför behöver många vuxna lära sig nya saker flera gånger?', ['Eftersom samhället förändras snabbt', 'Eftersom de fick låga slutbetyg', 'Eftersom de saknar nyfikenhet', 'Eftersom skolan inte har läxhjälp'],
     'I ett samhälle som förändras snabbt behöver många vuxna lära sig nya saker flera gånger.', '{社会|しゃかい}が{速|はや}く{変|か}わるので、{多|おお}くの{大人|おとな}は{何度|なんど}も{新|あたら}しいことを{学|まな}ぶ{必要|ひつよう}があります。')])
conv = ('Ni pratar om hur ni själva har lärt er saker, i skolan och senare i livet.',
 ['Vad gjorde ni på lunchrasten när du gick i skolan?', 'Vad motiverar dig mest när du lär dig svenska?',
  'Räcker elever i Japan upp handen på samma sätt som i Sverige?', 'Vad vill du lära dig om tio år?'])
fo(2, 'att-lara-sig-i-skolan-och-hela-livet', 'Att lära sig i skolan och hela livet', '{学校|がっこう}で、そして{一生|いっしょう}{学|まな}ぶ',
   'Lär dig tala om hur människor lär sig, vad som gör det lättare och hur lärandet fortsätter efter skolan.',
   '{人|ひと}がどのように{学|まな}ぶか、{何|なに}が{学|まな}びを{助|たす}けるか、そして{学校|がっこう}の{後|あと}も{学|まな}びが{続|つづ}くことについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['studier', 'lärande'])
