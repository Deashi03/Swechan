import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Arbetarna och rättvisan', [
 'Socialism är en ideologi som växte fram under 1800-talet, när många människor började arbeta i fabriker. De hade låga löner, långa arbetsdagar och dåliga bostäder. Socialismen kritiserar kapitalismen, där några få äger företagen och bestämmer över dem som arbetar. Samhället var ett klassamhälle: arbetarna hade lite makt, medan de som ägde fabrikerna hade mycket.',
 'I Sverige växte arbetarrörelsen fram i slutet av 1800-talet. Arbetarna gick med i fackföreningar för att tillsammans kräva bättre löner. Ibland gick de ut i strejk. År 1909 var det en mycket stor strejk i Sverige, och flera hundra tusen människor var med.',
 'Målet med socialismen är ett mer jämlikt och rättvist samhälle. Därför vill socialistiska partier att de som har höga löner ska betala mer i skatt, och att pengarna ska gå till dem som har mindre. I en välfärdsstat betalar staten med pengar från skatter för till exempel skola, vård och pensioner. En del socialistiska partier vill också förstatliga stora företag, så att staten äger dem.',
 'Socialismen var från början internationell: arbetare i alla länder skulle hålla ihop. Men i många länder blev arbetarrörelsen också nationell. I Sverige sa arbetarrörelsens ledare att hela landet skulle vara som ett gott hem för alla. Det var ett sätt att förena socialistiska idéer med patriotism: kärlek till fosterlandet skulle betyda att man tog hand om alla som bodde där.',
 'Synen på landet och nationen har ändrats över tid. I dag firar många svenskar nationaldagen den 6 juni, men den blev en ledig dag först 2005.'],
 [ch('q1', 'detail', 'Vad skulle Sverige vara, enligt arbetarrörelsens ledare?', ['Som ett gott hem för alla', 'Som en stor fabrik', 'Som en fackförening', 'Som ett klassamhälle'],
     'I Sverige sa arbetarrörelsens ledare att hela landet skulle vara som ett gott hem för alla.', '{労働運動|ろうどううんどう}の{指導者|しどうしゃ}たちは、{国全体|くにぜんたい}がすべての{人|ひと}にとってよい{家|いえ}のようであるべきだと{言|い}いました。'),
  ch('q2', 'detail', 'Varför gick arbetarna med i fackföreningar?', ['För att tillsammans kräva bättre löner', 'För att starta egna företag', 'För att sluta arbeta', 'För att flytta från Sverige'],
     'Arbetarna gick med i fackföreningar för att tillsammans kräva bättre löner.', '{一緒|いっしょ}によりよい{給料|きゅうりょう}を{求|もと}めるためです。'),
  ch('q3', 'usage', 'Vilket ord passar? Staten tar över ett privat företag och äger det. Staten … företaget.', ['förstatligar', 'privatiserar', 'firar', 'kritiserar'],
     'En del socialistiska partier vill också förstatliga stora företag, så att staten äger dem.', '{国|くに}が{民間|みんかん}の{会社|かいしゃ}を{引|ひ}き{継|つ}いで{所有|しょゆう}することを「förstatliga（{国有化|こくゆうか}する）」と{言|い}います。'),
  tf('q4', 'detail', 'Det var en mycket stor strejk i Sverige år 1909.', True,
     'År 1909 var det en mycket stor strejk i Sverige, och flera hundra tusen människor var med.', '1909{年|ねん}にスウェーデンで{大|おお}きなストライキがあり、{何十万人|なんじゅうまんにん}もの{人|ひと}が{参加|さんか}しました。'),
  tf('q5', 'inference', 'I en välfärdsstat måste varje familj själv betala hela skolan.', False,
     'I en välfärdsstat betalar staten med pengar från skatter för till exempel skola, vård och pensioner.', '{福祉国家|ふくしこっか}では、{学校|がっこう}などは{税金|ぜいきん}でまかなわれます。')])
conv = ('Ni pratar om arbete, rättvisa och om kärlek till sitt land.',
 ['Är du med i en fackförening, eller vill du vara det?', 'Är Japan ett klassamhälle, tycker du?',
  'Vad ska en välfärdsstat betala för?', 'Har Japan en nationaldag? Hur firar man den, jämfört med den 6 juni i Sverige?'])
fd(65, 'socialism', 'Socialism', '{社会主義|しゃかいしゅぎ}',
   'Lär dig förklara socialismens viktigaste idéer, hur arbetarrörelsen växte fram i Sverige och hur tankarna om jämlikhet möttes med kärleken till landet.',
   '{社会主義|しゃかいしゅぎ}の{大切|たいせつ}な{考|かんが}え{方|かた}、スウェーデンで{労働運動|ろうどううんどう}がどう{生|う}まれたか、そして{平等|びょうどう}の{考|かんが}えと{国|くに}を{愛|あい}する{気持|きも}ちがどう{結|むす}びついたかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['politik', 'ideologi'],
   factSources=[('Nationaldagen den 6 juni blev allmän helgdag i Sverige 2005.', 'Sveriges riksdag, riksdagen.se', 'aldrig'),
                ('Storstrejken 1909 omfattade omkring 300 000 arbetare.', 'Nationalencyklopedin, ne.se', 'aldrig')])
