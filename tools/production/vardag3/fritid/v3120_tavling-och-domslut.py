import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.varning.2', defSv='När domaren säger till någon som har brutit mot en regel. Nästa gång kan det bli ett straff.',
    defJa='ルールを{破|やぶ}った{人|ひと}に{審判|しんぱん}が{注意|ちゅうい}すること。{次|つぎ}は{罰|ばつ}になることがある。')

reading = ('Kenjis första tävling', [
 'Ett år efter judokursen är Kenji med i sin första tävling. Kvällen före är det invägning. Kenji väger 72 kilo och är med i klassen under 73 kilo.',
 'Den första matchen blir kort. Efter en minut gör Kenji ett höftkast, och motståndaren landar på rygg. Domaren räcker upp handen högt: ippon! Då är matchen slut direkt, och Kenji är segrare.',
 'I den andra matchen får Kenji en varning, för att han inte anfaller. Det är ett litet regelbrott. Den som gör allvarliga regelbrott kan bli diskvalificerad. Kenji förlorar matchen men lär sig mycket.',
 'På kvällen tittar Kenji på boxning på tv. Där finns en ringdomare i ringen och flera poängdomare runt den. Om ingen boxare vinner på knockout, räknar poängdomarna ihop sina poäng och bestämmer vem som vann. I kväll blir det ett enhälligt domslut: alla domare tycker att den blå boxaren var bäst. Det blir en poängseger.',
 'Efter boxningen visar de brottning. Där kan man vinna på fall: man håller motståndarens båda axlar mot mattan, och domaren avbryter matchen. – Varje sport har sina egna regler, men domaren har alltid sista ordet, tänker Kenji.',
 ], [
 ch('q1', 'detail', 'Vad händer kvällen före tävlingen?', ['Invägning', 'En boxningsmatch', 'En gradering', 'En fest'],
    'Kvällen före är det invägning.', '{試合|しあい}の{前|まえ}の{晩|ばん}に{計量|けいりょう}があります。'),
 ch('q2', 'detail', 'Varför får Kenji en varning?', ['För att han inte anfaller', 'För att han kommer för sent', 'För att han slår motståndaren', 'För att han har fel dräkt'],
    'I den andra matchen får Kenji en varning, för att han inte anfaller.', '{攻|せ}めなかったからです。'),
 ch('q3', 'usage', 'Vad betyder ett enhälligt domslut?', ['Att alla domare tycker samma sak', 'Att ingen vinner matchen', 'Att en boxare blir diskvalificerad', 'Att publiken bestämmer'],
    'I kväll blir det ett enhälligt domslut: alla domare tycker att den blå boxaren var bäst.', '{審判|しんぱん}{全員|ぜんいん}の{意見|いけん}が{同|おな}じということです。'),
 tf('q4', 'detail', 'Kenji vinner sin första match på ippon.', True,
    'Domaren räcker upp handen högt: ippon! Då är matchen slut direkt, och Kenji är segrare.', '{一本勝|いっぽんが}ちでした。'),
 tf('q5', 'inference', 'I boxningsmatchen på tv blir det knockout.', False,
    'Det blir en poängseger.', 'KOではなく、{判定勝|はんていが}ちでした。'),
 ])
conv = ('Ni pratar om tävlingar, domare och regler i kampsport och andra sporter.',
 ['Har du tävlat i någon sport? Hur kändes det före och efter?', 'Är det rättvist att domare avgör en match med poäng? Varför eller varför inte?', 'Vilken regel i en sport tycker du är konstig eller onödig?', 'Har du sett en domare göra fel? Vad hände?'])
v3(120, 'tavling-och-domslut', 'Tävling och domslut', '{試合|しあい}と{判定|はんてい}',
   'Hur en tävling i kampsport går till: invägning och klasser, vilka domare som finns och vad de gör, hur man vinner med ippon, fall, knockout eller poäng, och vad som händer vid regelbrott.',
   '{格闘技|かくとうぎ}の{試合|しあい}の{流|なが}れ：{計量|けいりょう}と{階級|かいきゅう}、{審判|しんぱん}の{種類|しゅるい}と{役割|やくわり}、{一本|いっぽん}・フォール・ノックアウト・{判定|はんてい}による{勝|か}ち{方|かた}、そして{反則|はんそく}をしたときに{起|お}こることを{学|まな}びます。',
   'B1', reading, conv, tags=['sport', 'kampsport', 'tävling'])
