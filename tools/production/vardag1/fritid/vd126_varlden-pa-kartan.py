import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.politisk-karta.1', defSv='En karta som visar länder och huvudstäder, ofta med en färg för varje land.',
    defJa='{国|くに}と{首都|しゅと}を、たいてい{国|くに}ごとに{色|いろ}を{変|か}えて{示|しめ}す{地図|ちず}。',
    explanation={
    'sv': 'En politisk karta handlar inte om politik i vanlig mening. Den visar hur jorden är delad i länder: var varje land slutar och nästa börjar, huvudstäder och ibland större städer. Varje land har en egen färg, så att man lätt ser var ett land slutar och nästa börjar. Motsatsen är en fysisk karta, som visar naturen.',
    'ja': '「politisk karta」は、ふつうの{意味|いみ}での{政治|せいじ}についての{地図|ちず}ではありません。{国|くに}の{境目|さかいめ}、{首都|しゅと}、ときには{大|おお}きな{都市|とし}など、{世界|せかい}が{国|くに}にどう{分|わ}かれているかを{示|しめ}す{地図|ちず}です。{国|くに}ごとに{色|いろ}が{違|ちが}うので、{国|くに}の{境目|さかいめ}がすぐにわかります。{反対|はんたい}は、{自然|しぜん}を{示|しめ}す「fysisk karta（{地勢図|ちせいず}）」です。'})
fix('s.magnetisk.1', explanation={
    'sv': 'Något som är magnetiskt drar till sig järn, eller så fastnar en magnet på det. Järn och vissa stenar med mycket järn är magnetiska. Även jorden är magnetisk, och därför pekar en liten magnetisk nål alltid mot norr.',
    'ja': '「magnetisk」なものは{鉄|てつ}を{引|ひ}きつけるか、{磁石|じしゃく}がくっつきます。{鉄|てつ}や、{鉄|てつ}を{多|おお}く{含|ふく}むある{種|しゅ}の{石|いし}は{磁性|じせい}があります。{地球|ちきゅう}そのものにも{磁性|じせい}があるので、{磁石|じしゃく}の{小|ちい}さな{針|はり}はいつも{北|きた}を{指|さ}します。'})
reading = ('Var är mitten av världen?', [
 'Kenji studerar i Göteborg. I klassrummet hänger en stor världskarta. Första gången han såg den blev han förvånad. – Var är Japan? Det ligger ju ute i kanten!',
 'Läraren Eva skrattar. – I Europa har världskartan oftast Europa och Atlanten i mitten, säger hon. Kenji berättar att det är annorlunda i Japan. Där ligger Stilla havet i mitten, och Japan är en ögrupp nära mitten av kartan.',
 'Eva tar fram en atlas. Först visar hon en politisk karta. Där ser man var varje land slutar och var huvudstäderna ligger. Sedan visar hon en fysisk karta. Där ser man i stället berg, floder, halvöar och kustlinjer. Alla kontinenter och oceaner finns på båda kartorna.',
 '– Men alla kartor är lite fel, säger Eva. Jorden är rund, och man kan inte göra den platt utan problem. På kartan på väggen ser länderna långt från ekvatorn för stora ut. Grönland ser ut att vara lika stort som Afrika, fast Afrika är ungefär fjorton gånger större.',
 'Efter lektionen berättar Kenji att han har en världskarta hemma på kylskåpet. Den är magnetisk, så den sitter fast av sig själv. – En världskarta berättar mycket, säger Eva. Men man måste veta hur man läser den.'],
 [ch('q1', 'inference', 'Varför blev Kenji förvånad när han såg världskartan?', ['Japan låg ute i kanten', 'Japan fanns inte på kartan', 'Kartan var på japanska', 'Kartan var mycket liten'],
     '– Var är Japan? Det ligger ju ute i kanten!', '{日本|にほん}が{地図|ちず}の{端|はし}にあったからです。'),
  ch('q2', 'detail', 'Vad ser man på en politisk karta?', ['Länder och huvudstäder', 'Berg och floder', 'Bara haven', 'Bara städer i Japan'],
     'Där ser man var varje land slutar och var huvudstäderna ligger.', '{行政区分図|ぎょうせいくぶんず}では、{国|くに}の{境目|さかいめ}と{首都|しゅと}の{位置|いち}がわかります。'),
  ch('q3', 'usage', 'Varför sitter Kenjis karta fast på kylskåpet av sig själv?', ['Den är magnetisk', 'Den är mycket stor', 'Den är mycket lätt', 'Den är gjord av papper'],
     'Den är magnetisk, så den sitter fast av sig själv.', 'その{地図|ちず}は{磁石|じしゃく}になっているので、{冷蔵庫|れいぞうこ}に{自然|しぜん}にくっつきます。'),
  tf('q4', 'detail', 'På japanska världskartor ligger Stilla havet ofta i mitten.', True,
     'Där ligger Stilla havet i mitten, och Japan är en ögrupp nära mitten av kartan.', '{日本|にほん}の{世界地図|せかいちず}では、{太平洋|たいへいよう}が{真|ま}ん{中|なか}にあることが{多|おお}いです。'),
  tf('q5', 'inference', 'Grönland är större än Afrika i verkligheten.', False,
     'Grönland ser ut att vara lika stort som Afrika, fast Afrika är ungefär fjorton gånger större.', '{実際|じっさい}にはアフリカのほうがずっと{大|おお}きいです。')])
conv = ('Ni pratar om världskartor och om hur olika länder ritar världen.',
 ['Vilket land eller vilken ocean ligger i mitten på kartorna du är van vid?', 'Vilket land har du blivit förvånad över när du såg det på en karta?',
  'Använder du helst en politisk karta eller en fysisk karta?', 'Vilka länder skulle du vilja hitta och besöka med hjälp av en atlas?'])
vd(126, 'varlden-pa-kartan', 'Världen på kartan', '{地図|ちず}で{見|み}る{世界|せかい}',
   'Lär dig läsa en världskarta: hitta kontinenter, oceaner och huvudstäder, förstå skillnaden mellan politiska och fysiska kartor och förklara varför alla kartor visar jorden lite fel.',
   '{世界地図|せかいちず}を{読|よ}めるようになります。{大陸|たいりく}や{大洋|たいよう}、{首都|しゅと}を{見|み}つけ、{行政区分図|ぎょうせいくぶんず}と{地勢図|ちせいず}の{違|ちが}いを{理解|りかい}し、どの{地図|ちず}も{地球|ちきゅう}を{少|すこ}しゆがめてしまう{理由|りゆう}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['natur', 'geografi', 'kartor'])
