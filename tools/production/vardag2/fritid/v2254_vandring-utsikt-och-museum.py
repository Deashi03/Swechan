import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.populär.1', examples=[{'sv': 'Det här är en av de mest populära lederna i Sverige.', 'ja': 'これはスウェーデンで{最|もっと}も{人気|にんき}のあるハイキングコースの{一|ひと}つです。'}])
fix('s.krävande.1', examples=[{'sv': 'Den sista delen av leden är lång och krävande.', 'ja': 'コースの{最後|さいご}の{区間|くかん}は{長|なが}くてきついです。'}],
    explanation={'sv': 'Något krävande gör att man måste anstränga sig mycket. En krävande led är lång, brant eller svår, och man blir mycket trött.',
                 'ja': '「krävande」なものは、とてもがんばらなければならないものです。「krävande」なコースは{長|なが}かったり、{急|きゅう}だったり、{難|むずか}しかったりして、とても{疲|つか}れます。'})

reading = ('En vecka på pilgrimsleden', [
 'Lisa och Ali har en vecka ledigt i augusti. Lisa är en van vandrare, men Ali har aldrig gått mer än en dag i taget. De väljer S:t Olavsleden, en gammal pilgrimsled som går från kusten vid Sundsvall till Trondheim i Norge.',
 'Leden har blivit populär de senaste åren, men den är inte full av folk. Många delar är lättvandrade och går på små vägar mellan byar och gårdar. Andra delar går genom skog och upp och ner för backar, och de är mer krävande. – Mina ben gör ont, säger Ali efter tredje dagen.',
 'Därför tar de en dag då de inte går så långt. I en stad längs leden besöker de ett friluftsmuseum. Där står gamla gårdar som har flyttats dit från hela landskapet. Inne i husen finns föremål som människor använde förr: verktyg, kläder och skålar av trä.',
 'På eftermiddagen går de till ett utsiktstorn på en höjd utanför staden. Trappan upp är smal och har många steg, så Ali håller hela tiden i räcket. Högst upp ser de sjön, staden och fjällen långt borta.',
 '– Det här var värt alla steg, säger Ali. I morgon orkar jag gå igen.',
 ], [
  ch('q1', 'detail', 'Vem har vandrat mest förut?', ['Lisa', 'Ali', 'Båda lika mycket', 'Ingen av dem'],
     'Lisa är en van vandrare, men Ali har aldrig gått mer än en dag i taget.', 'リサは{慣|な}れたハイカーですが、アリは{一日|いちにち}より{長|なが}く{歩|ある}いたことがありません。'),
  ch('q2', 'detail', 'Vad finns i husen på friluftsmuseet?', ['Föremål som människor använde förr', 'Nya bilar från staden', 'En butik med mat', 'Rum där vandrare kan sova'],
     'Inne i husen finns föremål som människor använde förr: verktyg, kläder och skålar av trä.', '{家|いえ}の{中|なか}には、{昔|むかし}の{人|ひと}が{使|つか}っていた{道具|どうぐ}や{服|ふく}、{木|き}の{器|うつわ}などがあります。'),
  ch('q3', 'usage', 'Vad betyder det att en del av leden är lättvandrad?', ['Det är lätt att gå där', 'Det går många människor där', 'Den delen är mycket kort', 'Det finns många hus där'],
     'Många delar är lättvandrade och går på små vägar mellan byar och gårdar.', '「lättvandrad」は、{坂|さか}や{石|いし}が{少|すく}なく{歩|ある}きやすいという{意味|いみ}です。'),
  tf('q4', 'inference', 'Ali är trött efter de första dagarna på leden.', True,
     '– Mina ben gör ont, säger Ali efter tredje dagen.', '{三日目|みっかめ}に{足|あし}が{痛|いた}いと{言|い}っているので、{疲|つか}れていることがわかります。'),
  tf('q5', 'detail', 'Från utsiktstornet ser de havet.', False,
     'Högst upp ser de sjön, staden och fjällen långt borta.', '{塔|とう}の{上|うえ}から{見|み}えるのは{湖|みずうみ}と{町|まち}と{遠|とお}くの{山々|やまやま}で、{海|うみ}ではありません。'),
 ])
conv = ('Ni planerar en semester med vandring och några besök på vägen.',
 ['Vill du hellre gå en lättvandrad led eller en krävande led i fjällen?', 'Skulle du vilja gå en pilgrimsled? Varför eller varför inte?', 'Har du varit på ett friluftsmuseum? Vad såg du där?', 'Vilken utsikt i Japan eller Sverige tycker du är finast?'])
v2(254, 'vandring-utsikt-och-museum', 'Vandring, utsikt och museum', 'ハイキングと{展望|てんぼう}と{博物館|はくぶつかん}',
   'Lär dig berätta om en vandring på semestern, säga hur svår en led är och beskriva besök på ett museum och i ett torn längs vägen.',
   '{休暇|きゅうか}のハイキングについて{話|はな}し、コースの{難|むずか}しさを{言|い}ったり、{途中|とちゅう}で{訪|おとず}れた{博物館|はくぶつかん}や{塔|とう}について{説明|せつめい}したりできるようになります。',
   'B1', reading, conv, tags=['resor', 'sevärdheter', 'vandring'])
