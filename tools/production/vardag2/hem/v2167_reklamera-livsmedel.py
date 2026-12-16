import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.möglig.1', defSv='Om mat: som har något grönt eller vitt som växer på den, ofta när maten är för gammal.',
    defJa='{食|た}べ{物|もの}について：よく{古|ふる}くなりすぎて、{緑|みどり}や{白|しろ}のものが{生|は}えている。')

reading = ('En dålig dag i kylskåpet', [
 'Maria handlade mat i går. I dag vill hon göra frukost, men det går inte så bra. Mjölken luktar illa, fast den inte är gammal. Den har surnat redan.',
 'Sedan tar hon fram en burk sylt. Burken är obruten, ingen har öppnat den förut. Men när hon tar en sked sylt hittar hon en liten glasbit. Hon blir rädd. Tänk om hon hade ätit den!',
 'Brödet är också mögligt i ena hörnet, och yoghurten smakar konstigt. – Nu räcker det, säger Maria. Hon lägger allt i en påse och tar kvittot.',
 'I affären går hon till kassan och säger att hon vill göra en reklamation. Hon visar upp kvittot och varorna.',
 '– Det här är felaktiga varor, så du får pengarna tillbaka, säger kassören. – Men glasbiten är allvarlig. När det finns ett främmande föremål i maten måste vi berätta det för företaget som gör sylten.',
 'Maria får pengarna och en ny burk sylt. På vägen hem tänker hon att det var bra att hon sparade kvittot.',
 ], [
  ch('q1', 'detail', 'Vad är det för fel på mjölken?', ['Den har surnat.', 'Den är för kall.', 'Det finns glas i den.', 'Den är slut.'],
     'Den har surnat redan.', '{牛乳|ぎゅうにゅう}はもう{酸|す}っぱくなっていました。'),
  tf('q2', 'detail', 'Någon hade öppnat syltburken innan Maria tog den.', False,
     'Burken är obruten, ingen har öppnat den förut.', 'ジャムの{瓶|びん}は{未開封|みかいふう}で、{誰|だれ}も{開|あ}けていませんでした。'),
  ch('q3', 'usage', 'Vad gör Maria i kassan?', ['Hon visar kvittot och varorna.', 'Hon köper ny mjölk.', 'Hon ringer företaget.', 'Hon betalar för sylten.'],
     'Hon visar upp kvittot och varorna.', 'マリアはレシートと{商品|しょうひん}を{見|み}せます。'),
  ch('q4', 'inference', 'Varför tycker kassören att glasbiten är allvarlig?', ['Man kan skada sig om man äter glas.', 'Sylten är dyr.', 'Glaset är smutsigt.', 'Maria är arg.'],
     'När det finns ett främmande föremål i maten måste vi berätta det för företaget som gör sylten.', '{食|た}べ{物|もの}の{中|なか}の{異物|いぶつ}は{危|あぶ}ないので、ジャムを{作|つく}る{会社|かいしゃ}に{伝|つた}えなければなりません。'),
  tf('q5', 'inference', 'Kvittot hjälpte Maria att få pengarna tillbaka.', True,
     'På vägen hem tänker hon att det var bra att hon sparade kvittot.', 'レシートを{取|と}っておいたので、{返金|へんきん}してもらえました。'),
 ])
conv = ('Du har köpt mat som inte är bra och vill lämna tillbaka den.',
 ['Har du köpt mat som var dålig? Vad gjorde du?', 'Sparar du kvittot när du handlar mat?', 'Vad säger du i kassan när du vill reklamera något?', 'Hur gör man om maten är dålig i Japan?'])
v2(167, 'reklamera-livsmedel', 'Reklamera livsmedel', '{食品|しょくひん}のクレームを{言|い}う',
   'Lär dig beskriva vad som är fel på maten du har köpt och be butiken om pengarna tillbaka.',
   '{買|か}った{食品|しょくひん}の{問題|もんだい}を{説明|せつめい}して、{店|みせ}に{返金|へんきん}を{頼|たの}めるようになります。',
   'B1', reading, conv, tags=['mat', 'handla', 'konsument'])
