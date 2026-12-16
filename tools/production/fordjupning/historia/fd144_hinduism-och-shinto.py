import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Tempel i Indien, helgedomar i Japan', [
 'I både Indien och Japan är religionen en del av vardagen. Men religionerna ser olika ut. Hinduismen har många gudar och många heliga texter. Shintoismen, Japans äldsta religion, har ingen grundare och ingen helig bok.',
 'I hinduernas tempel hänger man en girlang av gula eller orange blommor på gudabilderna. På kvällen tänder man en oljelampa framför gudarna. Utanför templet kan en helig ko gå fritt på gatan. Många hinduer äter inte nötkött, eftersom kon ses som helig.',
 'Många hinduer har en guru, en andlig lärare. Gurun lär eleverna om meditation och yoga. För hinduer är yoga mer än träning: det är en väg till befrielse. Vissa lämnar allt och blir asketer. En asket har inget hem och inga pengar och lever bara för sin religion. En viktig tanke är ickevåld: man ska inte skada någon människa eller något djur. Gandhi använde ickevåld i kampen för Indiens frihet.',
 'Enligt shintoismen finns det andar, kami, överallt i naturen: i berg, träd, stenar och floder. Man ber till andarna i helgedomar, och i Japan finns det över 80 000 helgedomar. Vid helgedomsporten, torii, bugar man lätt innan man går in. Sedan tvättar man händerna och munnen med lite vatten. Renhet är mycket viktigt i shintoismen.',
 'Framme vid helgedomen kastar man ett mynt i offerlådan, bugar två gånger, klappar två gånger i händerna och bugar en gång till. Svenskar brukar knäppa händerna när de ber, men i en japansk helgedom klappar man. Precis som många svenskar bara går i kyrkan vid jul, besöker många japaner en helgedom bara vid nyår eller vid fester.',
 ], [
  ch('q1', 'detail', 'Vad hänger man på gudabilderna i hinduernas tempel?', ['En girlang av blommor', 'En oljelampa', 'Ett rep av halm', 'Ett mynt'],
     'I hinduernas tempel hänger man en girlang av gula eller orange blommor på gudabilderna.', 'ヒンドゥー{教|きょう}の{寺院|じいん}では、{神像|しんぞう}に{黄色|きいろ}やオレンジの{花輪|はなわ}をかけます。', correct=2),
  ch('q2', 'inference', 'Varför äter många hinduer inte nötkött?', ['Kon ses som helig', 'Nötkött är för dyrt', 'Det finns inga kor i Indien', 'Gurun säljer köttet'],
     'Många hinduer äter inte nötkött, eftersom kon ses som helig.', '{牛|うし}は{神聖|しんせい}なものとされているので、{多|おお}くのヒンドゥー{教徒|きょうと}は{牛肉|ぎゅうにく}を{食|た}べません。', correct=1),
  ch('q3', 'detail', 'Hur lever en asket?', ['Utan hem och pengar', 'I ett stort hus', 'Med en stor familj', 'Som präst i en helgedom'],
     'En asket har inget hem och inga pengar och lever bara för sin religion.', '{苦行者|くぎょうしゃ}は{家|いえ}もお{金|かね}も{持|も}たず、{宗教|しゅうきょう}のためだけに{生|い}きます。', correct=3),
  tf('q4', 'detail', 'Gandhi använde vapen i kampen för Indiens frihet.', False,
     'Gandhi använde ickevåld i kampen för Indiens frihet.', 'ガンジーは{武器|ぶき}ではなく、{非暴力|ひぼうりょく}でインドの{独立|どくりつ}のために{闘|たたか}いました。'),
  ch('q5', 'usage', 'Vad gör man vid helgedomsporten?', ['Man bugar lätt', 'Man tänder en oljelampa', 'Man hänger upp en girlang', 'Man kastar ett mynt'],
     'Vid helgedomsporten, torii, bugar man lätt innan man går in.', '{鳥居|とりい}の{前|まえ}で、{中|なか}に{入|はい}る{前|まえ}に{軽|かる}くおじぎをします。', correct=2),
 ])
conv = ('Ni jämför religionen i Indien och Japan med religionen i Sverige.',
 ['Har du provat yoga? Var det bara träning för dig, eller något mer?', 'Har du besökt ett tempel eller en helgedom? Vad gjorde du där?', 'Vad tycker du om tanken på ickevåld?', 'Vilka likheter och skillnader ser du mellan en helgedom och en kyrka?'])
fd(144, 'shintoismens-ritualer', 'Hinduism och shinto', 'ヒンドゥー{教|きょう}と{神道|しんとう}',
   'Lär dig ord om hinduismen och shintoismen: gurun och asketen, yoga och ickevåld, blommor och lampor i templet och porten till en japansk helgedom.',
   'ヒンドゥー{教|きょう}と{神道|しんとう}の{言葉|ことば}を{学|まな}びます。グルと{苦行者|くぎょうしゃ}、ヨガと{非暴力|ひぼうりょく}、{寺院|じいん}の{花|はな}や{明|あ}かり、そして{日本|にほん}の{神社|じんじゃ}の{鳥居|とりい}などです。',
   'B1', reading, conv, tags=['historia', 'religion', 'japan', 'indien'])
