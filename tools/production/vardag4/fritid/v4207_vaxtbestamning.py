import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.växtfamilj.1', explanation={'sv': 'En växtfamilj består av många släkten. Växterna i en familj har ofta blommor som är byggda på samma sätt. Till exempel har maskros och prästkrage, som hör till samma familj, många små blommor tätt ihop, medan morot och dill, som hör till en annan familj, har blommor som ett paraply. Om man känner igen familjen blir det lättare att artbestämma.',
  'ja': '{植物|しょくぶつ}の{科|か}は、たくさんの{属|ぞく}からなります。{同|おな}じ{科|か}の{植物|しょくぶつ}は、{花|はな}のつくりがよく{似|に}ています。たとえば、{同|おな}じ{科|か}のタンポポとフランスギクは{小|ちい}さな{花|はな}がたくさん{集|あつ}まっていて、{別|べつ}の{科|か}のニンジンとディルは{傘|かさ}のような{形|かたち}の{花|はな}をつけます。{科|か}がわかると、{種|しゅ}を{調|しら}べるのが{楽|らく}になります。'})

reading = ('En dag med floran', [
 'Naoko har blivit intresserad av blommor och går med i en förening för växtbestämning. På lördag ska föreningen göra en utflykt till en äng utanför staden. Ledaren Lars har en tjock flora, en lupp och en anteckningsbok med sig.',
 'Vid ängen hittar Naoko en gul blomma som hon inte känner igen. – Hur vet man vilken art det är? frågar hon. Lars visar hur man använder bestämningsnyckeln i floran. Man svarar på en fråga i taget. Är bladen tandade eller släta? Vilken bladform har de? Hur många kronblad har blomman?',
 'Steg för steg kommer de fram till rätt växtfamilj, sedan till rätt släkte och till sist till rätt art. – Det är en smörblomma, säger Lars. Han läser också dess vetenskapliga namn på latin. – Det namnet förstår forskare i hela världen.',
 'Senare hittar de en växt med vita blommor som ett paraply. Lars tittar noga med luppen. – Var försiktig. Den här har flera förväxlingsarter, och några av dem är giftiga. Man måste titta på många kännetecken, inte bara på blommorna. Det är svårt att artbestämma den utan rot och frukt.',
 'Efter lunch inventerar gruppen ängen. De skriver upp alla arter de hittar, och Lars jämför med listan från förra året. Naoko får ta med sig några vanliga blommor hem. Där pressar hon dem i en tjock bok, och efter två veckor börjar hon på en egen samling av pressade växter.',
 ],
 [
  ch('q1', 'detail', 'Vad har Lars med sig på utflykten?', ['En flora, en lupp och en anteckningsbok', 'En kamera och en kikare', 'Bara sin telefon', 'En stor kniv och en spade'],
     'Ledaren Lars har en tjock flora, en lupp och en anteckningsbok med sig.', '{植物図鑑|しょくぶつずかん}、ルーペ、ノートを{持|も}っています。'),
  ch('q2', 'usage', 'Hur fungerar bestämningsnyckeln?', ['Man svarar på en fråga i taget', 'Man tittar bara på bilderna', 'Man frågar en app', 'Man jämför med listan från förra året'],
     'Man svarar på en fråga i taget.', '{質問|しつもん}に{一|ひと}つずつ{答|こた}えていきます。'),
  ch('q3', 'cause', 'Varför ska man vara försiktig med växten med vita blommor?', ['Den har förväxlingsarter som är giftiga', 'Den är fridlyst', 'Den har vassa taggar', 'Den är mycket sällsynt'],
     'Den här har flera förväxlingsarter, och några av dem är giftiga.', '{間違|まちが}えやすい{有毒|ゆうどく}な{種|しゅ}があるからです。'),
  tf('q4', 'detail', 'Det vetenskapliga namnet förstår bara forskare i Sverige.', False,
     '– Det namnet förstår forskare i hela världen.', '{世界中|せかいじゅう}の{研究者|けんきゅうしゃ}にわかります。'),
  tf('q5', 'inference', 'Naoko vill fortsätta med växtbestämning efter utflykten.', True,
     '… och efter två veckor börjar hon på en egen samling av pressade växter.', '{自分|じぶん}の{植物標本集|しょくぶつひょうほんしゅう}を{作|つく}り{始|はじ}めました。'),
 ])
conv = ('Ni pratar om att artbestämma växter och om att lära sig mer om naturen.',
 ['Har du någon gång försökt artbestämma en växt? Hur gjorde du?', 'Tycker du att det är bättre att använda en flora eller en app?', 'Har du pressat blommor eller gjort ett herbarium?', 'Varför tror du att det är viktigt att inventera arter varje år?'])
fs = [{'text': 'Carl von Linné införde det tvådelade vetenskapliga namnsystemet (släkte och art) för växter i Species plantarum 1753.', 'source': 'Nationalencyklopedin, ”Carl von Linné”', 'checked': '2026-12-02', 'recheck': 'aldrig'}, {'text': 'Smörblommans vetenskapliga namn är Ranunculus acris.', 'source': 'Dyntaxa, SLU Artdatabanken', 'checked': '2026-12-02', 'recheck': 'aldrig'}]
v4(207, 'vaxtbestamning', 'Växtbestämning', '{植物|しょくぶつ}の{見分|みわ}け{方|かた}',
   'Lär dig hur man tar reda på vad en okänd växt heter genom att svara på frågor steg för steg, och hur föreningar och forskare följer vilka arter som finns på en plats.',
   '{知|し}らない{植物|しょくぶつ}の{名前|なまえ}を、{質問|しつもん}に{一|ひと}つずつ{答|こた}えながら{調|しら}べる{方法|ほうほう}と、{愛好会|あいこうかい}や{研究者|けんきゅうしゃ}がある{場所|ばしょ}にどんな{種|しゅ}があるかを{記録|きろく}していく{方法|ほうほう}を{学|まな}びます。',
   'B2', reading, conv, tags=['natur', 'växter', 'vetenskap'], factSources=fs)
