import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.dimbank.1', explanation={'sv': 'En dimbank är dimma som ligger samlad på ett ställe, ofta lågt över vatten, ett fält eller en dal. Runt omkring kan det vara klart. När man kör bil kan man plötsligt komma in i en dimbank och inte se något alls.',
    'ja': '「dimbank」は、{水|みず}の{上|うえ}や{野原|のはら}、{谷|たに}などに{低|ひく}く{集|あつ}まっている{霧|きり}のことです。そのまわりは{晴|は}れていることもあります。{車|くるま}を{運転|うんてん}していると、{急|きゅう}にこの{霧|きり}の{中|なか}に{入|はい}って{何|なに}も{見|み}えなくなることがあります。'})
fix('s.sikt.1', explanation={'sv': 'Man talar om god sikt och dålig sikt. I dimma, snö eller mörker blir sikten sämre, och då måste man köra långsamt. De som flyger plan och de som kör båt tänker mycket på sikten.',
    'ja': '「god sikt（{視界|しかい}が{良|よ}い）」「dålig sikt（{視界|しかい}が{悪|わる}い）」と{言|い}います。{霧|きり}や{雪|ゆき}、{暗|くら}さの{中|なか}では{視界|しかい}が{悪|わる}くなるので、ゆっくり{運転|うんてん}しなければなりません。{飛行機|ひこうき}や{船|ふね}を{操縦|そうじゅう}する{人|ひと}は、{視界|しかい}をとても{気|き}にします。'})

reading = ('En morgon i dimma', [
 'Det är oktober, och Erik ska köra från landet in till stan. När han går ut till bilen är det dimmigt. Luften är fuktig, och det ligger dagg på gräset. Bilens fönster är immiga. Han får torka bort imman först.',
 'Vid sjön ligger en tjock dimbank. Sikten är bara trettio meter. Erik tänder dimljuset och kör långsamt. Dimman skymmer allt: han ser varken träden eller husen vid vägen. Från hamnen hörs en mistlur.',
 '– Dålig sikt i morse, säger han till sin kollega Lena när han kommer fram. – Ja, svarar hon. På hösten är det ofta dimma när luften är kall och fuktig.',
 'Vid tio börjar dimman lätta. Efter en stund ser Erik att solen bryter igenom, och det blir en fin dag. Men det är fortfarande lite disigt, och man ser inte bergen långt bort.',
 'På eftermiddagen försvinner diset helt. När Erik kör hem är himlen klar och sikten är god. – Det är svårt att tro att det var så dimmigt i morse, tänker han.',
 ], [
  ch('q1', 'detail', 'Varför får Erik torka bilens fönster?', ['De är immiga.', 'De är smutsiga.', 'Det ligger snö på dem.', 'Det regnar.'],
     'Bilens fönster är immiga.', '{車|くるま}の{窓|まど}が{曇|くも}っていたからです。'),
  ch('q2', 'detail', 'Hur långt kan Erik se vid sjön?', ['Trettio meter', 'Femtio meter', 'Tre kilometer', 'Hur långt som helst'],
     'Sikten är bara trettio meter.', '{視界|しかい}は30メートルだけでした。'),
  ch('q3', 'usage', 'Vad betyder det att dimman lättar?', ['Att den blir tunnare och försvinner', 'Att den blir tjockare', 'Att den börjar lukta', 'Att den blir kall'],
     'Vid tio börjar dimman lätta.', '{霧|きり}が{薄|うす}くなって{晴|は}れることです。'),
  tf('q4', 'detail', 'Erik tänder dimljuset när han kör förbi sjön.', True,
     'Erik tänder dimljuset och kör långsamt.', '{湖|みずうみ}のそばで、エリックはフォグランプをつけました。'),
  tf('q5', 'inference', 'Det är disigt hela dagen, även när Erik kör hem.', False,
     'På eftermiddagen försvinner diset helt.', '{午後|ごご}にはもやがすっかり{消|き}えました。'),
 ])
conv = ('Ni pratar om dimma, dis och om att se dåligt ute.',
 ['Har du kört bil, cyklat eller gått ute i tät dimma?', 'Vad gör man när sikten är dålig?', 'Tycker du om dimmiga morgnar?', 'Vad gör du när dina glasögon eller fönster blir immiga?'])
v2(229, 'dimma-och-dis', 'Dimma och dis', '{霧|きり}ともや',
   'Lär dig beskriva dimma och dis, hur de gör att man ser sämre när man kör bil, och hur dimman lättar när solen kommer fram.',
   '{霧|きり}やもやの{様子|ようす}、{車|くるま}を{運転|うんてん}するときに{見|み}えにくくなること、そして{日|ひ}が{差|さ}して{霧|きり}が{晴|は}れていく{様子|ようす}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['fritid', 'natur', 'väder'],
   factSources=[('Dimma bildas när fuktig luft kyls av så att vattenångan blir till mycket små vattendroppar nära marken. Dimma är vanlig på hösten.', 'SMHI, ”Dimma under året och dygnet”, ”Olika sorters dimma”', 'aldrig')])
