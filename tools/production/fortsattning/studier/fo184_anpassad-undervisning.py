import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.anpassning.2', defSv='En egenskap hos ett djur eller en växt som gör att den klarar sig bra där den lever, till exempel långa rötter i ett torrt land.',
    defJa='{動物|どうぶつ}や{植物|しょくぶつ}が、すんでいる{場所|ばしょ}でうまく{生|い}きられるようにする{特徴|とくちょう}。たとえば、{乾燥|かんそう}した{土地|とち}での{長|なが}い{根|ね}。',
    examples=[{'sv': 'De långa rötterna är en anpassning till det torra klimatet.', 'ja': '{長|なが}い{根|ね}は{乾燥|かんそう}した{気候|きこう}への{適応|てきおう}です。'},
    {'sv': 'Djurens färger är ofta en anpassning till miljön där de lever.', 'ja': '{動物|どうぶつ}の{色|いろ}は、すんでいる{環境|かんきょう}への{適応|てきおう}であることが{多|おお}いです。'}])

reading = ('En klass, många behov', [
 'Vid skolstarten i augusti har Sara en ny klass med 25 elever. Alla är i samma skolålder, men de har olika förutsättningar och olika behov. Därför måste hon anpassa undervisningen, så att alla kan lära sig.',
 'När en ny elev börjar tar Sara först reda på vad eleven redan kan. Kenji kom från Japan i somras. Han får individanpassade uppgifter och bildstöd på sitt schema. Det hjälper honom att förstå vad som ska hända under dagen.',
 'Johan har dyslexi och får lyssna på texterna. Maja har svårt att koncentrera sig, så Sara ger henne en tydlig plan för varje lektion. Simon blir ofta klar först, och Sara vill utmana honom med svårare frågor. Små anpassningar kan göra stor skillnad, säger hon.',
 'Sara tror på inkludering. En elev i klassen sitter i rullstol, men är med på allt, även på utflykterna. Ingen ska lämnas utanför.',
 'När eleverna skriver texter använder Sara en bedömningsmatris. Där ser eleverna redan innan de börjar vad som krävs för olika nivåer. Ibland har klassen kamratbedömning: eleverna jämför varandras texter med matrisen. Det är inte de som sätter betyget, men de lär sig se vad som är bra och vad som saknas.',
 ], [
 ch('q1', 'detail', 'Vad gör Sara först när en ny elev börjar?', ['Hon tar reda på vad eleven redan kan', 'Hon ger ett prov med betyg', 'Hon ringer rektorn', 'Hon byter klassrum'],
    'När en ny elev börjar tar Sara först reda på vad eleven redan kan.',
    'まず、その{生徒|せいと}がすでに{何|なに}ができるかを{調|しら}べます。'),
 ch('q2', 'detail', 'Vad har Kenji på sitt schema?', ['Bildstöd', 'En bedömningsmatris', 'Svårare frågor', 'Inga lektioner'],
    'Han får individanpassade uppgifter och bildstöd på sitt schema.',
    '{時間割|じかんわり}に{絵|え}がついています。'),
 ch('q3', 'usage', 'Vad betyder det att Sara vill utmana Simon?', ['Hon ger honom uppgifter som är lite svåra', 'Hon vill spela fotboll mot honom', 'Hon säger att han har fel', 'Hon låter honom gå hem tidigt'],
    'Simon blir ofta klar först, och Sara vill utmana honom med svårare frågor.',
    '{少|すこ}し{難|むずか}しい{課題|かだい}を{与|あた}えて、{力|ちから}を{引|ひ}き{出|だ}すということです。'),
 tf('q4', 'detail', 'Vid kamratbedömning sätter eleverna betyg på varandras texter.', False,
    'Det är inte de som sätter betyget, men de lär sig se vad som är bra och vad som saknas.',
    '{生徒|せいと}は{成績|せいせき}をつけませんが、よい{点|てん}と{足|た}りない{点|てん}を{見|み}る{力|ちから}がつきます。'),
 tf('q5', 'inference', 'Sara tycker att alla elever ska få exakt samma uppgifter.', False,
    'Därför måste hon anpassa undervisningen, så att alla kan lära sig.',
    'サラは、{生徒|せいと}に{合|あ}わせて{授業|じゅぎょう}を{調整|ちょうせい}すべきだと{考|かんが}えています。'),
 ])
conv = ('Ni pratar om hur skolan kan passa alla elever.', ['Vilka anpassningar har du själv haft nytta av?', 'Hur kan en lärare utmana elever som är snabba?', 'Vad betyder inkludering för dig?', 'Är bildstöd bra för vuxna som lär sig svenska?'])
fo(184, 'anpassad-undervisning', 'Anpassad undervisning', '{個人|こじん}に{合|あ}わせた{授業|じゅぎょう}',
   'Du lär dig beskriva hur en lärare anpassar undervisningen efter elevernas olika förutsättningar och behov, och hur eleverna kan se vad som krävs och bedöma varandras arbeten.',
   '{先生|せんせい}が{生徒|せいと}それぞれの{条件|じょうけん}や{必要|ひつよう}に{合|あ}わせてどう{授業|じゅぎょう}を{調整|ちょうせい}するか、そして{生徒|せいと}が{求|もと}められていることを{確|たし}かめ、お{互|たが}いの{作品|さくひん}を{評価|ひょうか}するしくみを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['utbildning', 'pedagogik', 'stöd'])
