import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.föreställande.1', explanation={
    'sv': 'En föreställande målning visar något ur verkligheten: ett porträtt, ett landskap eller några blommor i en vas. Bilden behöver inte vara naturtrogen, men man ser vad den visar.',
    'ja': '{具象的|ぐしょうてき}な{絵|え}は、{肖像画|しょうぞうが}や{風景画|ふうけいが}、{花瓶|かびん}の{花|はな}など、{現実|げんじつ}にあるものを{描|か}きます。{写実的|しゃじつてき}である{必要|ひつよう}はありませんが、{何|なに}を{描|か}いているかはわかります。'})
fix('s.pionjär.1', examples=[
    {'sv': 'Hon var en pionjär bland kvinnliga konstnärer.', 'ja': '{彼女|かのじょ}は{女性画家|じょせいがか}の{先駆者|せんくしゃ}でした。'},
    {'sv': 'Pionjärerna inom flyget satte sina liv på spel.', 'ja': '{航空|こうくう}の{先駆者|せんくしゃ}たちは{命|いのち}をかけていました。'}])
reading = ('Söndag på Moderna Museet', [
 'Saki och hennes kollega Per går på Moderna Museet i Stockholm en söndag. Per tycker mest om föreställande målningar, alltså bilder där man ser vad det är: en båt, ett ansikte, en skog. Saki älskar abstrakta målningar.',
 'I den första salen hänger en stor duk med bara färg. Någon har stänkt rött och svart över hela ytan. – Det där är ju bara kludd. Det kan mitt barn göra, säger Per. – Nej, titta så uttrycksfullt det är, svarar Saki. Konstnären målade spontant, med hela kroppen.',
 'Bredvid hänger en tavla med geometriska former: röda kvadrater och blå cirklar. På skylten står det Utan titel. – Hur ska jag kunna tolka den när den inte ens har ett namn? frågar Per. – Du får tolka den som du vill, säger Saki. Det är det som är det fina.',
 'I nästa sal visar museet målningar av Hilma af Klint. Salen är ganska mörk, och små lampor lyser upp de stora, färgglada bilderna. Hon målade abstrakta bilder redan 1906, flera år före många av dem som brukar kallas pionjärer. Hon ville inte att målningarna skulle visas förrän tjugo år efter hennes död. – Hon var verkligen före sin tid, säger Saki.',
 'På vägen ut pratar de om olika konstriktningar. Per tycker fortfarande att en del moderna konstverk är provocerande, men besöket har inspirerat honom. – Jag kanske ska experimentera lite själv, säger han, och köper ett skissblock i museibutiken.'],
 [ch('q1', 'detail', 'Vilka målningar tycker Per mest om?', ['Föreställande målningar', 'Abstrakta målningar', 'Geometriska målningar', 'Målningar utan titel'],
     'Per tycker mest om föreställande målningar, alltså bilder där man ser vad det är: en båt, ett ansikte, en skog.', 'ペールは{具象的|ぐしょうてき}な{絵|え}がいちばん{好|す}きです。'),
  ch('q2', 'detail', 'Vad står det på skylten vid tavlan med kvadrater och cirklar?', ['Utan titel', 'Konstnärens namn', 'Röda kvadrater', 'Ingenting alls'],
     'På skylten står det Utan titel.', '{札|ふだ}には「{無題|むだい}」と{書|か}いてあります。'),
  ch('q3', 'usage', 'Vad menar Saki när hon säger att Hilma af Klint var före sin tid?', ['Hon gjorde något som andra började med först senare.', 'Hon kom alltid för tidigt.', 'Hon levde för länge sedan.', 'Hon målade mycket snabbt.'],
     'Hon målade abstrakta bilder redan 1906, flera år före många av dem som brukar kallas pionjärer.', 'ほかの{人|ひと}より{何年|なんねん}も{早|はや}く{抽象画|ちゅうしょうが}を{描|か}いたという{意味|いみ}です。'),
  tf('q4', 'detail', 'Hilma af Klint ville att alla skulle se hennes målningar direkt.', False,
     'Hon ville inte att målningarna skulle visas förrän tjugo år efter hennes död.', '{死後|しご}{二十年|にじゅうねん}たつまで{見|み}せたくありませんでした。'),
  tf('q5', 'inference', 'Per har ändrat sig lite om abstrakta målningar efter besöket.', True,
     'Per tycker fortfarande att en del moderna konstverk är provocerande, men besöket har inspirerat honom.', 'ペールは{刺激|しげき}を{受|う}けて、{自分|じぶん}でも{試|ため}そうと{思|おも}っています。')])
conv = ('Ni pratar om abstrakt konst och om hur man tolkar den.',
 ['Tycker du mer om föreställande eller abstrakt konst? Varför?', 'Vad tänker du när någon säger att ett konstverk bara är kludd?',
  'Ska konst få vara provocerande?', 'Känner du till en konstnär som var före sin tid?'])
v4(17, 'abstrakt-maleri', 'Abstrakt måleri', '{抽象画|ちゅうしょうが}',
   'Lär dig titta på och prata om abstrakt måleri: hur det skiljer sig från föreställande konst och hur man kan tolka ett verk utan namn.',
   '{抽象画|ちゅうしょうが}を{見|み}て{話|はな}せるようになります。{具象的|ぐしょうてき}な{美術|びじゅつ}との{違|ちが}いや、{名前|なまえ}のない{作品|さくひん}の{解釈|かいしゃく}のしかたを{学|まな}びます。',
   'B2', reading, conv, tags=['vardag', 'fritid', 'konst'],
   factSources=[('Hilma af Klint målade abstrakta bilder från 1906 och ville att de skulle visas först tjugo år efter hennes död', 'Moderna Museet, Hilma af Klint', 'aldrig')])
