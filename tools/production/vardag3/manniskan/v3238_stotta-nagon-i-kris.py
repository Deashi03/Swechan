import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Olyckan utanför skolan', [
 'Albin är tio år och nyckelbarn. Hans mamma Maria jobbar till fem, så han går hem själv efter skolan. En tisdag hoppade han hopprep med sina kompisar utanför skolan. Plötsligt körde en bil på en man på cykel.',
 'Mannen klarade sig, men alla barnen var chockade. Albin sprang hem och ringde till sin mamma. Han grät så mycket att han nästan inte kunde prata.',
 'Maria kom hem direkt. Först blev hon helt handfallen. Hon visste inte vad hon skulle säga. Sedan satte hon sig bredvid Albin, höll om honom och lyssnade. Hon förstod att det viktigaste var att vara närvarande.',
 'De följande nätterna sov Albin dåligt och ville inte gå till skolan. – Det är en vanlig krisreaktion, sa skolsköterskan. Skolan erbjöd krisstöd till alla barn som hade sett olyckan, och Albin fick prata med en kurator två gånger.',
 'Maria pratade också med sina nära och kära. Hennes syster sa några tröstande ord och lovade att hämta Albin efter skolan resten av veckan. – Han behöver känslomässigt stöd, men du behöver det också, sa systern. Efter en månad mådde Albin mycket bättre.',
 ], [
  ch('q1', 'detail', 'Vad gjorde Albin och kompisarna när olyckan hände?', ['De hoppade hopprep.', 'De cyklade hem.', 'De spelade fotboll.', 'De åt mellanmål.'],
     'En tisdag hoppade han hopprep med sina kompisar utanför skolan.', '{学校|がっこう}の{外|そと}で{縄跳|なわと}びをしていました。'),
  ch('q2', 'usage', 'Varför kallas Albin nyckelbarn?', ['Han går hem själv och är ensam hemma efter skolan.', 'Han har tappat sin nyckel.', 'Han bor på en skola.', 'Han har många nycklar.'],
     'Hans mamma Maria jobbar till fem, så han går hem själv efter skolan.', 'お{母|かあ}さんが{働|はたら}いているので、{放課後|ほうかご}は{一人|ひとり}で{家|いえ}に{帰|かえ}ります。'),
  tf('q3', 'detail', 'Maria visste genast vad hon skulle säga.', False,
     'Först blev hon helt handfallen.', '{最初|さいしょ}は、どうしていいかまったくわかりませんでした。'),
  tf('q4', 'detail', 'Skolan erbjöd hjälp till barnen som hade sett olyckan.', True,
     'Skolan erbjöd krisstöd till alla barn som hade sett olyckan, och Albin fick prata med en kurator två gånger.', '{事故|じこ}を{見|み}た{子|こ}どもたちに{心|こころ}のケアが{提供|ていきょう}されました。'),
  ch('q5', 'inference', 'Vad menar systern med att Maria också behöver stöd?', ['Det är tungt även för den som hjälper.', 'Maria är sjuk.', 'Maria har också sett olyckan.', 'Maria måste byta jobb.'],
     '– Han behöver känslomässigt stöd, men du behöver det också, sa systern.', '{子|こ}どもを{支|ささ}える{親|おや}にとっても{大変|たいへん}なので、マリアにも{支|ささ}えが{必要|ひつよう}だという{意味|いみ}です。'),
 ])
conv = ('Ni pratar om hur man kan stötta någon som har varit med om något svårt.',
 ['Vad gör du när en vän är ledsen?', 'Har du någon gång känt dig handfallen? När?', 'Vilka är dina nära och kära?', 'Är det vanligt med nyckelbarn i Japan?'])
v3(238, 'stotta-nagon-i-kris', 'Stötta någon i kris', '{危機|きき}にある{人|ひと}を{支|ささ}える',
   'Lär dig prata om hur människor reagerar efter något mycket svårt, och om hur man själv och samhället kan stötta någon i kris.',
   'とてもつらい{出来事|できごと}の{後|あと}に{人|ひと}がどう{反応|はんのう}するか、また{自分|じぶん}や{社会|しゃかい}が{危機|きき}にある{人|ひと}をどう{支|ささ}えられるかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['kris', 'stöd', 'människan'])
