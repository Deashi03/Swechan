import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('När man inte är nöjd med ett beslut', [
 'Den som får ett beslut från en myndighet och inte är nöjd kan oftast överklaga. Hur man gör står i överklagandehänvisningen, som brukar finnas i slutet av beslutet. Där står att man ska överklaga skriftligt, vart brevet ska skickas och hur lång tid man har på sig.',
 'Brevet skickas först till den myndighet som har fattat beslutet. Myndigheten gör då en omprövning, alltså tittar på sitt eget beslut igen. Om den ser att beslutet var fel ändrar den det. Annars skickar den överklagandet vidare till förvaltningsrätten. Om brevet kommer in för sent kommer myndigheten att avvisa det. Det betyder att ingen tittar på vad det handlar om alls. Ett avslag är något annat: då har man tittat på saken och sagt nej.',
 'Många beslut gäller direkt, även när de har överklagats. Om det kan bli svårt att ändra saker i efterhand, till exempel om någon måste flytta, kan man be domstolen om inhibition. Då väntar man med att genomföra beslutet tills domstolen har bestämt sig. Förvaltningsrättens dom kan i sin tur överklagas till en kammarrätt, och till sist till Högsta förvaltningsdomstolen. Den tar bara upp ett fåtal mål varje år, främst sådana som visar hur lagen ska användas i andra fall.',
 'Den som tycker att en myndighet har behandlat en fel kan också vända sig till Justitieombudsmannen, JO. Sverige var det första landet med en sådan ombudsman, redan 1809. JO kan kritisera en myndighet men kan inte ändra ett beslut.',
 'För att kunna överklaga behöver man ofta veta vad som finns hos myndigheten. Enligt offentlighetsprincipen får alla begära ut allmänna handlingar, utan att säga vem de är. När en handling kommer in ska myndigheten som huvudregel diarieföra den. Det gör att man kan se i myndighetens diarium vilka handlingar som finns, även om själva handlingen är hemlig.'],
 [ch('q1', 'detail', 'Var står det hur man överklagar ett beslut?', ['I överklagandehänvisningen', 'I diariet', 'Hos JO', 'I kammarrätten'],
     'Hur man gör står i överklagandehänvisningen, som brukar finnas i slutet av beslutet.', '{不服|ふふく}の{申|もう}し{立|た}て{方|かた}は、{決定|けってい}の{最後|さいご}にある{不服申立|ふふくもうした}ての{教示|きょうじ}に{書|か}かれています。'),
  tf('q2', 'detail', 'JO kan ändra ett beslut från en myndighet.', False,
     'JO kan kritisera en myndighet men kan inte ändra ett beslut.', 'JOは{役所|やくしょ}を{批判|ひはん}できますが、{決定|けってい}を{変|か}えることはできません。'),
  ch('q3', 'usage', 'Ett överklagande kom in en vecka för sent, och ingen läste vad det handlade om. Vad hände med det?', ['Det avvisades', 'Det fick bifall', 'Det diariefördes inte', 'Det fick inhibition'],
     'Om brevet kommer in för sent kommer myndigheten att avvisa det.', '{期限|きげん}を{過|す}ぎて{届|とど}いた{不服申立|ふふくもうした}ては、{審理|しんり}されずに{却下|きゃっか}されます。'),
  tf('q4', 'inference', 'Man kan få veta att en hemlig handling finns, även om man inte får läsa den.', True,
     'Det gör att man kan se i myndighetens diarium vilka handlingar som finns, även om själva handlingen är hemlig.', '{文書|ぶんしょ}そのものが{秘密|ひみつ}でも、{文書登録簿|ぶんしょとうろくぼ}を{見|み}ればどんな{文書|ぶんしょ}があるかがわかります。'),
  ch('q5', 'inference', 'När kan det vara viktigt att be om inhibition?', ['När ett beslut skulle tvinga någon att flytta', 'När man vill begära ut en handling', 'När JO har kritiserat myndigheten', 'När beslutet är gynnande'],
     'Om det kan bli svårt att ändra saker i efterhand, till exempel om någon måste flytta, kan man be domstolen om inhibition.', '{引|ひ}っ{越|こ}しなど、あとから{元|もと}に{戻|もど}すのが{難|むずか}しい{場合|ばあい}は、{執行停止|しっこうていし}を{求|もと}めることができます。')])
conv = ('Ni pratar om att överklaga beslut och om insyn i myndigheter.',
 ['Har du eller någon du känner överklagat ett beslut? Hur gick det?', 'Vad tycker du om att alla får begära ut allmänna handlingar?',
  'Finns det något som liknar JO i Japan?', 'Varför är det viktigt att ett beslut förklarar hur man överklagar?'])
fd(231, 'overklaga-myndighetsbeslut', 'Överklaga myndighetsbeslut', '{行政|ぎょうせい}の{決定|けってい}への{不服申立|ふふくもうした}て',
   'Lär dig förstå hur du överklagar ett beslut från en svensk myndighet, vad som händer sedan och hur du kan ta del av myndighetens handlingar.',
   'スウェーデンの{役所|やくしょ}の{決定|けってい}に{不服|ふふく}を{申|もう}し{立|た}てる{方法|ほうほう}、その{後|あと}の{流|なが}れ、そして{役所|やくしょ}の{文書|ぶんしょ}を{見|み}る{方法|ほうほう}を{理解|りかい}できるようになります。',
   'C1', reading, conv, tags=['samhälle', 'myndigheter'])
