import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Kenji lär sig läsa noter', [
 'Kenji har spelat piano i ett halvår. Hittills har han spelat allt på gehör, men nu vill han kunna läsa noter. Han anmäler sig till en kvällskurs på studieförbundet.',
 'Den första kvällen delar läraren ut ett notblad till alla. – Ställ det på notstället, säger hon. Hon förklarar att noterna skrivs på fem notlinjer. Längst till vänster står en klav. En not högt upp på linjerna är en ljus ton, en not långt ner en mörk.',
 'Sedan visar läraren taktstrecken, som delar upp musiken i takter. Mitt i en takt står ett litet tecken utan ton. – Det är en paus, säger läraren. Då ska du inte spela. Tystnaden är också musik. Den som sjunger i kör kan andas i pausen. Kenji ser också ett kryss framför en not och får veta att tonen ska vara en halvton högre.',
 'I slutet av stycket finns en repris. Det betyder att man ska spela samma del en gång till. Kenji spelar långsamt och tittar hela tiden på bladet. Ibland glömmer han att bläddra till nästa sida.',
 'Efter kursen går Kenji på allsång med Yuki. Alla får en sångbok med texter och noter. Yuki sjunger refrängen utantill med sin klara röst, men Kenji läser noterna och spelar med på ett piano. – Nu förstår jag vad som står i boken, säger han stolt.',
 ], [
  ch('q1', 'detail', 'Hur har Kenji spelat hittills?', ['På gehör, utan noter', 'Med vanliga noter', 'Från en lärare i Japan', 'Genom att sjunga i kör'],
     'Hittills har han spelat allt på gehör, men nu vill han kunna läsa noter.', 'これまでは{何|なん}でも{耳|みみ}で{聞|き}いて{弾|ひ}いてきました。'),
  ch('q2', 'usage', 'Vad betyder en paus i noterna?', ['Att man inte ska spela', 'Att man ska spela starkare', 'Att man ska byta sida', 'Att man ska börja om'],
     '– Det är en paus, säger läraren. Då ska du inte spela.', '{休符|きゅうふ}のところでは{演奏|えんそう}しません。'),
  ch('q3', 'detail', 'Vad betyder kryss framför en not?', ['Att tonen ska vara en halvton högre', 'Att noten är fel', 'Att man ska vara tyst', 'Att stycket är slut'],
     'Kenji ser också ett kryss framför en not och får veta att tonen ska vara en halvton högre.', '{音|おと}を{半音|はんおん}{高|たか}くするという{意味|いみ}です。'),
  tf('q4', 'detail', 'En repris betyder att man ska spela samma del en gång till.', True,
     'I slutet av stycket finns en repris. Det betyder att man ska spela samma del en gång till.', 'リピート{記号|きごう}は、{同|おな}じ{部分|ぶぶん}をもう{一度|いちど}{演奏|えんそう}することを{示|しめ}します。'),
  tf('q5', 'inference', 'Kenji behöver fortfarande lyssna på andra för att kunna spela med på allsången.', False,
     'Yuki sjunger refrängen utantill med sin klara röst, men Kenji läser noterna och spelar med på ett piano.', 'ケンジは{自分|じぶん}で{楽譜|がくふ}を{読|よ}んで{弾|ひ}いています。'),
 ])
conv = ('Ni pratar om att läsa noter och lära sig musik.',
 ['Kan du läsa noter? Var lärde du dig det?', 'Lär du dig hellre låtar utantill eller med noter?', 'Har du sjungit ur en sångbok, till exempel på en fest eller i skolan?', 'Varför tror du att pauser är viktiga i musik?'])
v3(74, 'noter-och-pauser', 'Noter och pauser', '{音符|おんぷ}と{休符|きゅうふ}',
   'Lär dig berätta hur man läser enkel musik på papper: vad de olika tecknen på raden visar, när man ska vara tyst och andas, när en del ska spelas igen, och hur det skiljer sig att spela efter papper eller utantill.',
   '{楽譜|がくふ}を{読|よ}むことについて{話|はな}す{言葉|ことば}：{音符|おんぷ}、{五線|ごせん}、{音部記号|おんぶきごう}、{小節線|しょうせつせん}が{何|なに}を{示|しめ}すか、{休符|きゅうふ}やリピート{記号|きごう}の{意味|いみ}、そして{楽譜|がくふ}を{見|み}て{演奏|えんそう}することと{暗譜|あんぷ}で{演奏|えんそう}することの{違|ちが}いを{学|まな}びます。',
   'B1', reading, conv, tags=['musik', 'kultur', 'fritid'])
