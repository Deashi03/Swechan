import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.utlokalisera.1',
    defSv='Flytta en del av ett företags arbete, till exempel en fabrik, till en annan plats eller ett annat land.',
    defJa='{会社|かいしゃ}の{仕事|しごと}の{一部|いちぶ}、たとえば{工場|こうじょう}を、ほかの{場所|ばしょ}や{国|くに}に{移|うつ}す。',
    examples=[{'sv': 'Företaget utlokaliserade sina fabriker till Asien.', 'ja': 'その{会社|かいしゃ}は{工場|こうじょう}をアジアに{移転|いてん}しました。'},
              {'sv': 'Många jobb försvann när fabriken utlokaliserades.', 'ja': '{工場|こうじょう}が{移転|いてん}されると、{多|おお}くの{仕事|しごと}がなくなりました。'}],
    frame={'subject': 'Företaget', 'complement': 'sina fabriker'})
reading = ('Välfärd och världshandel', [
 'Efter andra världskriget gick det bra för Sverige. Landets fabriker hade inte förstörts i kriget, och industrin behövde många arbetare. Levnadsstandarden steg snabbt, och staten fick pengar att bygga upp ett välfärdssamhälle.',
 'Staten byggde ut socialförsäkringen. År 1948 kom en högre folkpension och ett barnbidrag för alla barn, och år 1955 kom en sjukförsäkring för alla.',
 'Ett stort problem var bostäderna. Det var bostadsbrist, och trångboddheten var stor. Många familjer bodde i ett rum och kök utan badrum. Mellan 1965 och 1974 byggdes en miljon bostäder i det så kallade miljonprogrammet. När fler kvinnor började arbeta behövdes också daghem för barnen.',
 'Samtidigt växte världshandeln. Många svenska företag blev multinationella, med fabriker och kontor i många länder. Från 1970-talet började många företag utlokalisera sina fabriker till låglöneländer i Asien, där lönerna var mycket lägre. Många jobb i svenska fabriker försvann.',
 'I dag finns det ett ömsesidigt beroende mellan länderna. Sverige köper kläder och telefoner från andra länder, och andra länder köper svenska bilar och maskiner. När handeln går bra får staten mer skatt till skola, vård och pensioner.',
 ], [
  ch('q1', 'detail', 'Vad var miljonprogrammet?', ['Ett program där man byggde en miljon bostäder', 'Ett program för en miljon arbetare', 'En ny skola för alla barn', 'En ny försäkring'],
     'Mellan 1965 och 1974 byggdes en miljon bostäder i det så kallade miljonprogrammet.', '1965{年|ねん}から1974{年|ねん}までに、100{万戸|まんこ}の{住宅|じゅうたく}が{建|た}てられました。', correct=2),
  tf('q2', 'detail', 'Sjukförsäkringen kom före barnbidraget.', False,
     'År 1948 kom en högre folkpension och ett barnbidrag för alla barn, och år 1955 kom en sjukförsäkring för alla.', '{児童手当|じどうてあて}は1948{年|ねん}、{健康保険|けんこうほけん}は1955{年|ねん}です。'),
  tf('q3', 'inference', 'Många familjer hade för lite plats hemma.', True,
     'Det var bostadsbrist, och trångboddheten var stor.', '{住宅不足|じゅうたくぶそく}で、{狭|せま}い{家|いえ}に{大勢|おおぜい}で{住|す}んでいました。'),
  ch('q4', 'inference', 'Varför flyttade många företag sina fabriker till Asien?', ['Lönerna var lägre där', 'Det fanns mer plats där', 'Staten förbjöd fabriker i Sverige', 'Alla kunder bodde där'],
     'Från 1970-talet började många företag utlokalisera sina fabriker till låglöneländer i Asien, där lönerna var mycket lägre.', 'アジアの{低賃金国|ていちんぎんこく}では、{給料|きゅうりょう}がずっと{安|やす}かったからです。', correct=0),
  tf('q5', 'usage', 'Sverige klarar sig i dag helt utan handel med andra länder.', False,
     'I dag finns det ett ömsesidigt beroende mellan länderna.', '{今|いま}は、{国々|くにぐに}がお{互|たが}いに{依存|いぞん}し{合|あ}っています。'),
 ])
conv = ('Ni pratar om välfärden och om hur världshandeln påverkar den.',
 ['Vilken del av välfärden tycker du är viktigast?', 'Hur skiljer sig välfärden i Sverige från välfärden i ditt hemland?', 'Vilka saker hemma hos dig kommer från ett annat land?', 'Är det bra eller dåligt att företag flyttar sina fabriker till andra länder?'])
fd(152, 'valfardssamhallets-utveckling', 'Välfärd och världshandel', '{福祉|ふくし}と{世界貿易|せかいぼうえき}',
   'Lär dig berätta om hur Sverige byggde upp välfärden efter andra världskriget, med pensioner, försäkringar och nya bostäder, och om hur världshandeln och de multinationella företagen förändrade arbetet.',
   '{第二次世界大戦後|だいにじせかいたいせんご}、スウェーデンが{年金|ねんきん}、{保険|ほけん}、{新|あたら}しい{住宅|じゅうたく}などでどのように{福祉|ふくし}を{築|きず}いたか、そして{世界貿易|せかいぼうえき}と{多国籍企業|たこくせききぎょう}が{仕事|しごと}をどう{変|か}えたかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', '1900-talet', 'samhälle', 'ekonomi'])
