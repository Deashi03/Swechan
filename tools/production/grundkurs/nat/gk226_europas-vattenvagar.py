import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.segelbar.1',
    examples=[{'sv': 'Floden är segelbar ända upp till staden.', 'ja': 'その{川|かわ}は、{町|まち}まで{船|ふね}で{上|のぼ}ることができます。'},
              {'sv': 'Längre upp är floden för smal för att vara segelbar.', 'ja': 'もっと{上流|じょうりゅう}では、{川|かわ}は{狭|せま}すぎて{船|ふね}が{通|とお}れません。'}],
    explanation={'sv': 'En flod som är segelbar är så djup och bred att fartyg och stora båtar kan åka på den. Många floder är segelbara bara en bit från mynningen, eftersom de blir för smala eller för grunda längre upp. Ordet används mest i fakta och nyheter; man kan också säga att det går att åka båt på floden.',
                 'ja': '「segelbar」は、{川|かわ}が{深|ふか}くて{広|ひろ}く、{船|ふね}や{大|おお}きなボートが{通|とお}れることを{表|あらわ}します。{上流|じょうりゅう}では{川幅|かわはば}が{狭|せま}くなったり{浅|あさ}くなったりするので、{河口|かこう}から{一部|いちぶ}だけ{航行|こうこう}できる{川|かわ}も{多|おお}いです。{主|おも}に{解説|かいせつ}やニュースで{使|つか}う{言葉|ことば}で、「det går att åka båt på floden」とも{言|い}えます。'})
fix('s.pråm.1',
    defSv='En lång och platt båt som man använder för att flytta tunga varor på floder.',
    defJa='{川|かわ}で{重|おも}い{荷物|にもつ}を{運|はこ}ぶための、{細長|ほそなが}くて{平|たい}らな{船|ふね}。',
    examples=[{'sv': 'En lång pråm med sand åkte långsamt förbi.', 'ja': '{砂|すな}を{積|つ}んだ{長|なが}いはしけが、ゆっくりと{通|とお}り{過|す}ぎました。'},
              {'sv': 'En stor pråm på Rhen kan flytta lika mycket varor som ett långt tåg.', 'ja': 'ライン{川|がわ}の{大|おお}きなはしけは、{長|なが}い{貨物列車|かもつれっしゃ}と{同|おな}じくらいの{荷物|にもつ}を{運|はこ}べます。'}],
    explanation={'sv': 'En pråm är en lång båt med platt botten. Den kan ta mycket, till exempel sand, kol eller bilar, men den behöver inte djupt vatten. Därför används pråmar mycket på floder i Europa. Ofta har pråmen en egen motor, men ibland drar eller skjuter en annan båt den.',
                 'ja': '「pråm」は、{底|そこ}が{平|たい}らな{細長|ほそなが}い{船|ふね}です。{砂|すな}、{石炭|せきたん}、{車|くるま}などたくさんの{荷物|にもつ}を{積|つ}めますが、{深|ふか}い{水|みず}を{必要|ひつよう}としません。そのため、ヨーロッパの{川|かわ}でよく{使|つか}われます。{自分|じぶん}のエンジンを{持|も}つものが{多|おお}いですが、ほかの{船|ふね}に{引|ひ}かれたり{押|お}されたりすることもあります。'})
fix('s.kanal.1', defSv='En plats på tv eller på nätet där någon regelbundet visar filmer eller annat.',
    defJa='テレビやネットで、{誰|だれ}かが{定期的|ていきてき}に{動画|どうが}などを{見|み}せる{場所|ばしょ}。',
    examples=[{'sv': 'Han har en kanal om matlagning.', 'ja': '{彼|かれ}は{料理|りょうり}のチャンネルを{持|も}っています。'}])
fix('s.flodhamn.1',
    examples=[{'sv': 'I flodhamnen flyttar man varor från pråmar till tåg.', 'ja': '{河港|かこう}では、はしけから{列車|れっしゃ}に{荷物|にもつ}を{積|つ}み{替|か}えます。'},
              {'sv': 'Duisburg har en av världens största flodhamnar.', 'ja': 'デュイスブルクには、{世界|せかい}{最大級|さいだいきゅう}の{河港|かこう}があります。'}],
    explanation={'sv': 'En flodhamn är en hamn vid en flod, ofta långt inne i landet. Där kommer pråmar och andra båtar med varor, och varorna flyttas sedan till tåg och bilar. Flodhamnar är viktiga för länder och städer som ligger långt från havet.',
                 'ja': '「flodhamn」は、{川|かわ}に{面|めん}した{港|みなと}で、{内陸|ないりく}の{奥|おく}にあることも{多|おお}いです。はしけなどの{船|ふね}が{荷物|にもつ}を{運|はこ}んできて、そこから{列車|れっしゃ}や{車|くるま}に{積|つ}み{替|か}えられます。{海|うみ}から{遠|とお}い{国|くに}や{町|まち}にとって{大切|たいせつ}な{港|みなと}です。'})
fix('s.översvämning.1', defSv='När vatten från ett hav, en sjö, en å eller mycket regn täcker mark som brukar vara torr.')
reading = ('Floder som vägar', [
 'Förr var det svårt att resa på land, eftersom vägarna var dåliga. Därför var floderna viktiga vattenvägar. Många storstäder i Europa ligger vid en flod, till exempel Paris, London och Wien.',
 'En flod är segelbar om den är så djup och bred att stora båtar kan åka på den. Rhen är segelbar från Nordsjön ända in i Schweiz. Att åka uppströms tar längre tid, eftersom båten måste åka mot strömmen.',
 'På Rhen åker långa pråmar med tunga varor, till exempel sand, kol och bilar. I en flodhamn flyttar man varorna från båten till tåg. Duisburg i Tyskland har en av världens största flodhamnar.',
 'Där det inte finns någon flod kan man gräva en kanal. Om landet är högre på vissa ställen, behöver kanalen slussar. I en sluss kan man göra vattnet högre eller lägre, så att båtarna kan åka uppför och nedför. Sedan 1992 kan en båt åka på floder och kanaler hela vägen från Nordsjön till Svarta havet.',
 'I dag är flodkryssningar populära. Turisterna bor på båten och ser städer och små byar. Men floderna kan också vara farliga. Efter mycket regn kan det bli översvämning, och då kan vattnet täcka gator och hus.'],
 [ch('q1', 'detail', 'Varför var floderna viktiga vattenvägar förr?', ['Vägarna på land var dåliga', 'Det fanns inga båtar', 'Floderna var korta', 'Det fanns inga städer'],
     'Förr var det svårt att resa på land, eftersom vägarna var dåliga.', '{昔|むかし}は{陸|りく}の{道|みち}が{悪|わる}かったので、{川|かわ}が{大切|たいせつ}な{交通路|こうつうろ}でした。'),
  tf('q2', 'inference', 'Det går fortare att åka uppströms än nedströms.', False,
     'Att åka uppströms tar längre tid, eftersom båten måste åka mot strömmen.', '{上流|じょうりゅう}へ{行|い}くときは{流|なが}れに{逆|さか}らうので、{時間|じかん}がかかります。'),
  ch('q3', 'detail', 'Vad gör man i en flodhamn?', ['Flyttar varor från båten till tåg', 'Bygger nya pråmar', 'Gräver kanaler', 'Gör vattnet högre'],
     'I en flodhamn flyttar man varorna från båten till tåg.', '{河港|かこう}では、{船|ふね}から{列車|れっしゃ}に{荷物|にもつ}を{積|つ}み{替|か}えます。'),
  ch('q4', 'usage', 'Vilket ord passar? ”I en … kan man göra vattnet högre eller lägre.”', ['sluss', 'pråm', 'storstad', 'flodkryssning'],
     'I en sluss kan man göra vattnet högre eller lägre, så att båtarna kan åka uppför och nedför.', '{水位|すいい}を{上|あ}げ{下|さ}げする{設備|せつび}は「sluss（{閘門|こうもん}）」です。'),
  tf('q5', 'inference', 'En kanal genom ett land som är högre på vissa ställen fungerar inte utan slussar.', True,
     'Om landet är högre på vissa ställen, behöver kanalen slussar.', '{土地|とち}の{高|たか}さが{変|か}わる{所|ところ}を{通|とお}る{運河|うんが}には、{閘門|こうもん}が{必要|ひつよう}です。')])
conv = ('Ni pratar om floder, kanaler och resor på vatten.',
 ['Ligger staden där du bor vid en flod eller vid havet?', 'Har du sett en sluss eller en kanal? Var då?',
  'Skulle du vilja åka på en flodkryssning? Vilken flod skulle du välja?', 'Har det varit översvämning där du bor? Vad hände?'])
facts = [
 ('Rhen är segelbar för större fartyg från Nordsjön upp till Basel i Schweiz. Duisburg räknas som en av världens största inlandshamnar.', 'Encyclopaedia Britannica, ”Rhine River”; duisport', 'aldrig'),
 {'text': 'Main–Donau-kanalen öppnade 1992 och förbinder Rhen, via Main, med Donau, så att fartyg kan gå från Nordsjön till Svarta havet.', 'source': 'Encyclopaedia Britannica, ”Main-Danube Canal”', 'checked': '2026-12-09', 'recheck': 'aldrig'},
 ('Paris ligger vid Seine, London vid Themsen och Wien vid Donau.', 'Encyclopaedia Britannica, ”Paris”, ”London”, ”Vienna”', 'aldrig'),
]
gk(226, 'europas-vattenvagar', 'Europas vattenvägar', 'ヨーロッパの{水路|すいろ}',
   'Lär dig hur floder och kanaler används som vägar för båtar och varor, och vad slussar, flodhamnar och pråmar är.',
   '{川|かわ}や{運河|うんが}が{船|ふね}や{荷物|にもつ}の{通|とお}り{道|みち}としてどう{使|つか}われているか、そして{閘門|こうもん}・{河港|かこう}・はしけとは{何|なに}かを{学|まな}びます。',
   'B1', reading, conv, tags=['natur', 'geografi', 'europa'], factSources=facts)
