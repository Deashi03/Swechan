import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.gaffeltruck.1', examples=[{'sv': 'Han kör gaffeltruck på ett stort lager.', 'ja': '{彼|かれ}は{大|おお}きな{倉庫|そうこ}でフォークリフトを{運転|うんてん}しています。'},
    {'sv': 'Gaffeltrucken lyfte lådorna upp på den översta hyllan.', 'ja': 'フォークリフトが{箱|はこ}をいちばん{上|うえ}の{棚|たな}に{持|も}ち{上|あ}げました。'}])
reading = ('Hamnens industriområde', [
 'Jonas bor i en stad vid kusten. Nära hamnen ligger ett stort industriområde. Där finns ingen som bor, bara fabriker, lager och verkstäder. Förr var industrin i staden mycket viktig, och nästan alla familjer hade någon som arbetade där.',
 'Jonas arbetar på ett lager. Varje morgon kommer lastbilar till lastkajen med varor från fabriker i hela Europa. Jonas kör gaffeltruck och flyttar varorna in i lagret. Från hamnen går varor vidare i containrar, och på natten kör långa godståg förbi.',
 'Bredvid lagret finns en fabrik som tillverkar papper. Från den höga skorstenen kommer vit rök. Ändå klagar en del på bullret från maskinerna och lastbilarna.',
 'Det är en stor arbetsplats. I industriområdet finns också en verkstad som lagar bilar och en liten lunchrestaurang. Runt fabriken går ett högt staket, och man måste visa ett kort för att komma in.',
 'Längst bort ligger en nedlagd fabrik. Fönstren är trasiga och ingen har arbetat där på tjugo år. Nu vill kommunen bygga bostäder där. Jonas vill veta mer om planerna. Kommunen svarar i telefon bara under kontorstid, och då jobbar han. Därför går han dit på ett personligt besök en dag när han är ledig. – Om tio år bor det kanske människor här, säger han efteråt. Det är svårt att tro.'],
 [ch('q1', 'detail', 'Vad gör Jonas på jobbet?', ['Han kör gaffeltruck på ett lager.', 'Han lagar bilar i en verkstad.', 'Han kör godståg.', 'Han tillverkar papper.'],
     'Jonas kör gaffeltruck och flyttar varorna in i lagret.', 'ヨナスは{倉庫|そうこ}でフォークリフトを{運転|うんてん}しています。'),
  ch('q2', 'detail', 'Vad tillverkar fabriken bredvid lagret?', ['Papper', 'Bilar', 'Containrar', 'Möbler'],
     'Bredvid lagret finns en fabrik som tillverkar papper.', 'その{工場|こうじょう}は{紙|かみ}を{作|つく}っています。'),
  tf('q3', 'detail', 'Vem som helst kan gå in i fabriken.', False,
     'Runt fabriken går ett högt staket, och man måste visa ett kort för att komma in.', 'カードを{見|み}せないと{入|はい}れません。'),
  ch('q4', 'usage', 'Varför går Jonas till kommunen på ett personligt besök?', ['Kommunen svarar bara i telefon när han jobbar.', 'Han vill köpa en lägenhet.', 'Han har inget telefonnummer.', 'Han tycker om att gå dit.'],
     'Kommunen svarar i telefon bara under kontorstid, och då jobbar han.', '{市|し}は{業務時間|ぎょうむじかん}にしか{電話|でんわ}に{出|で}ず、その{時間|じかん}ヨナスは{働|はたら}いているからです。'),
  tf('q5', 'inference', 'Det kommer kanske att bo människor i industriområdet i framtiden.', True,
     'Nu vill kommunen bygga bostäder där.', '{市|し}は、{閉鎖|へいさ}された{工場|こうじょう}の{場所|ばしょ}に{住宅|じゅうたく}を{建|た}てたいと{考|かんが}えています。')])
conv = ('Ni pratar om industriområden och om arbete i industrin.',
 ['Finns det ett industriområde i din stad? Vad finns där?', 'Har du arbetat i en fabrik eller på ett lager?',
  'Vad tycker du att man ska göra med nedlagda fabriker?', 'Ringer du hellre eller går du hellre dit när du har ett ärende hos kommunen?'])
v3(79, 'industriomraden', 'Industriområden', '{工業団地|こうぎょうだんち}',
   'Du lär dig beskriva ett industriområde, berätta hur ett lager tar emot varor från många länder och prata om vad som händer när en fabrik stänger.',
   '{工業団地|こうぎょうだんち}のようすを{説明|せつめい}し、{倉庫|そうこ}が{多|おお}くの{国|くに}から{商品|しょうひん}を{受|う}け{取|と}るしくみや、{工場|こうじょう}が{閉鎖|へいさ}されたあとのことについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'stad', 'arbete'])
