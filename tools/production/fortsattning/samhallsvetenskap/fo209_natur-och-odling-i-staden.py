import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.rekreation.1', usageNote={'sv': 'Rekreation är formellt och används ofta om parker och natur. I vardagen säger man hellre att man vill ladda batterierna. En rofylld plats passar bra för rekreation.',
    'ja': 'rekreation は{改|あらた}まった{言葉|ことば}で、{公園|こうえん}や{自然|しぜん}についてよく{使|つか}われます。{日常|にちじょう}では ladda batterierna（エネルギーを{充電|じゅうでん}する）と{言|い}うことが{多|おお}いです。rofylld な{場所|ばしょ}は rekreation に{向|む}いています。'},
    synonyms=[{'senseId': 's.återhämtningstid.1', 'relation': 'related'}])
fix('s.grönt-tak.1', defSv='Ett tak som är täckt med växter, till exempel gräs eller små växter som klarar torka.',
    defJa='{草|くさ}や、{乾燥|かんそう}に{強|つよ}い{小|ちい}さな{植物|しょくぶつ}で{覆|おお}われた{屋根|やね}。',
    explanation={'sv': 'Ett grönt tak tar upp regnvatten, så att det inte rinner ner på gatan på en gång. Det håller också huset svalare på sommaren och ger mat åt bin och andra insekter. Man ser gröna tak på nya hus, men också på hållplatser och cykelgarage.',
    'ja': '{緑化屋根|りょっかやね}は{雨水|あまみず}を{吸|す}い{込|こ}むので、{水|みず}が{一度|いちど}に{通|とお}りに{流|なが}れ{出|だ}しません。{夏|なつ}は{建物|たてもの}を{涼|すず}しく{保|たも}ち、ハチなどの{虫|むし}にえさを{与|あた}えます。{新|あたら}しい{建物|たてもの}だけでなく、バス{停|てい}や{自転車置|じてんしゃお}き{場|ば}にも{見|み}られます。'})
reading = ('Grönt i en växande stad', [
 'När en stad växer behövs nya bostäder. Men ofta finns den lediga marken i ett naturområde, till exempel en skog eller en äng nära ett bostadsområde. Då måste kommunen väga behovet av bostäder mot människornas behov av natur.',
 'Naturen i och nära staden är viktig för rekreation, alltså för vila och aktiviteter som ger ny energi. Många kommuner har ett friluftsområde med motionsspår och badplats. Den natur som är mest värdefull kan kommunen göra till ett naturreservat. Då är naturen skyddad enligt lag, och ingen får bygga där.',
 'Grönt behövs också mitt i staden. I en stadsodling odlar grannarna grönsaker och blommor på en gård eller ett tak. Den som vill ha mer plats kan hyra en kolonilott. I ett koloniområde finns många kolonilotter, ofta med små stugor, och i de stora städerna kan det vara lång kö.',
 'Naturen hjälper också staden att klara mycket regn. En våtmark kan ta emot regnvatten, och den är bra för fåglar och insekter. Ett grönt tak tar upp vatten, så att det inte rinner ner på gatan på en gång.',
 'Många kommuner försöker därför bevara så mycket natur som möjligt när de bygger nytt.'],
 [ch('q1', 'detail', 'Vad gäller för ett naturreservat?', ['Naturen är skyddad enligt lag', 'Man får bygga hus där', 'Det ligger alltid på ett tak', 'Man måste hyra det'],
     'Då är naturen skyddad enligt lag, och ingen får bygga där.', '{自然保護区|しぜんほごく}の{自然|しぜん}は{法律|ほうりつ}で{守|まも}られています。'),
  tf('q2', 'usage', 'Rekreation betyder vila och aktiviteter som ger ny energi.', True,
     'Naturen i och nära staden är viktig för rekreation, alltså för vila och aktiviteter som ger ny energi.', '「rekreation」は、{新|あたら}しいエネルギーをくれる{休養|きゅうよう}や{活動|かつどう}のことです。'),
  ch('q3', 'detail', 'Vad finns ofta på en kolonilott?', ['En liten stuga', 'Ett motionsspår', 'Ett naturreservat', 'En badplats'],
     'I ett koloniområde finns många kolonilotter, ofta med små stugor, och i de stora städerna kan det vara lång kö.', '{市民農園|しみんのうえん}の{区画|くかく}には、{小|ちい}さな{小屋|こや}があることが{多|おお}いです。'),
  ch('q4', 'inference', 'Varför bygger kommuner våtmarker och gröna tak?', ['De tar emot regnvatten', 'De ger fler bostäder', 'De gör gatorna bredare', 'De ersätter alla parker'],
     'En våtmark kan ta emot regnvatten, och den är bra för fåglar och insekter.', '{湿地|しっち}や{緑化屋根|りょっかやね}は{雨水|あまみず}を{受|う}け{止|と}めるからです。'),
  tf('q5', 'inference', 'Enligt texten är det alltid lätt för kommunen att välja mellan bostäder och natur.', False,
     'Då måste kommunen väga behovet av bostäder mot människornas behov av natur.', '{住宅|じゅうたく}の{必要性|ひつようせい}と{自然|しぜん}の{必要性|ひつようせい}を{比|くら}べなければならないので、{簡単|かんたん}ではありません。')])
conv = ('Kommunen vill bygga nya bostäder i ett naturområde nära där ni bor, och ni diskuterar planen.',
 ['Vad är viktigast: nya bostäder eller naturen? Varför?', 'Skulle du vilja ha en kolonilott? Vad skulle du odla?',
  'Var brukar du vara ute i naturen?', 'Finns det stadsodlingar eller gröna tak där du kommer ifrån?'])
fo(209, 'natur-och-odling-i-staden', 'Natur och odling i staden', '{町|まち}の{自然|しぜん}と{菜園|さいえん}',
   'Lär dig beskriva hur städer skyddar och skapar natur och diskutera hur man väger bostäder mot grönt.',
   '{町|まち}がどのように{自然|しぜん}を{守|まも}り、{作|つく}っているかを{説明|せつめい}し、{住宅|じゅうたく}と{緑|みどり}のどちらを{優先|ゆうせん}するかを{話|はな}し{合|あ}えるようになります。',
   'B2', reading, conv, tags=['kommun', 'stad', 'natur'])
