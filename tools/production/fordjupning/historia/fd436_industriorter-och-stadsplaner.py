import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.väveri.1', explanation={
 'sv': 'Ett väveri är en fabrik där tråd blir till tyg i stora maskiner. Väverier och spinnerier var några av de första stora fabrikerna i Sverige under industrialiseringen. Norrköping kallades förr Sveriges Manchester, eftersom det fanns så många fabriker för tyg där. Många av arbetarna i väverierna var kvinnor och barn.',
 'ja': '「väveri」は、{大|おお}きな{機械|きかい}で{糸|いと}を{布|ぬの}にする{工場|こうじょう}です。{織物工場|おりものこうじょう}や{紡績工場|ぼうせきこうじょう}は、スウェーデンの{産業化|さんぎょうか}の{時代|じだい}に{最初|さいしょ}にできた{大工場|だいこうじょう}の{一部|いちぶ}でした。ノルショーピンは{布|ぬの}を{作|つく}る{工場|こうじょう}がとても{多|おお}かったので、{昔|むかし}「スウェーデンのマンチェスター」と{呼|よ}ばれていました。{織物工場|おりものこうじょう}で{働|はたら}く{人|ひと}の{多|おお}くは{女性|じょせい}や{子|こ}どもでした。'})
reading = ('Spåren av arbete och planer i staden', [
 'Den som reser genom Sverige ser många spår av hur människor har arbetat och bott. På slätten i Skåne och på Öland står fortfarande en del gamla väderkvarnar. Där fick vinden stora vingar att snurra, så att säden maldes till mjöl.',
 'Under 1800-talet växte städerna snabbt, och man behövde mycket tegel till nya hus. På ett tegelbruk formade man lera till stenar som brändes hårda i en stor ugn. Samtidigt byggdes de första stora fabrikerna. I Norrköping fanns många väverier, där tråd blev till tyg i stora maskiner. I gruvorna i Bergslagen och i Falun stod höga gruvlavar över ingången, där hissen drog människor och sten upp och ner.',
 'Nära fabrikerna byggde ägarna arbetarbostäder. De var ofta små, med ett rum och kök, och låg i långa rader. Chefen bodde i stället i en disponentvilla, som var mycket större och gärna låg högre upp, med utsikt över fabriken. Redan husens placering visade vem som bestämde. I dag kallas många sådana platser industriminnen, och man sparar dem för att visa hur människor levde och arbetade förr.',
 'Också planen för en stad kan berätta om historien. En medeltidsstad, som Visby eller Gamla stan i Stockholm, har smala gator som svänger hit och dit. Gatorna följde terrängen och gamla vägar, inte en plan. Runt Visby står ännu stadsmuren kvar, och genom en stadsport kom man in i staden. Där fick bönder och köpmän ofta betala tull.',
 'Under 1600-talet ville kungen ha ordnade städer. Göteborg byggdes därför efter en rutnätsplan, med raka gator som korsar varandra och fyrkantiga kvarter. På kartan ser skillnaden mellan de två sorters städer tydlig ut.'],
 [ch('q1', 'detail', 'Vad gjorde man på ett tegelbruk?', ['Man formade lera till stenar och brände dem', 'Man malde säd till mjöl', 'Man gjorde tyg av tråd', 'Man tog upp sten ur gruvan'],
     'På ett tegelbruk formade man lera till stenar som brändes hårda i en stor ugn.', 'れんが{工場|こうじょう}では{粘土|ねんど}をれんがの{形|かたち}にし、{大|おお}きな{窯|かま}で{焼|や}いて{硬|かた}くしました。'),
  ch('q2', 'inference', 'Vad visade det att disponentvillan låg högre upp än arbetarbostäderna?', ['Vem som bestämde', 'Att marken var billigare där', 'Att chefen inte tyckte om fabriken', 'Att det var mindre farligt vid en brand'],
     'Redan husens placering visade vem som bestämde.', '{家|いえ}がどこに{建|た}っているかを{見|み}るだけで、{誰|だれ}が{決|き}める{立場|たちば}だったかがわかりました。'),
  tf('q3', 'usage', 'Ett industriminne är en gammal fabrik eller gruva som man sparar för att visa historien.', True,
     'I dag kallas många sådana platser industriminnen, och man sparar dem för att visa hur människor levde och arbetade förr.', '{今|いま}ではそのような{場所|ばしょ}の{多|おお}くが{産業遺産|さんぎょういさん}と{呼|よ}ばれ、{昔|むかし}の{人々|ひとびと}の{生活|せいかつ}や{仕事|しごと}を{見|み}せるために{残|のこ}されています。'),
  tf('q4', 'detail', 'Gatorna i en medeltidsstad följde en noggrann plan.', False,
     'Gatorna följde terrängen och gamla vägar, inte en plan.', '{中世都市|ちゅうせいとし}の{道|みち}は{計画|けいかく}ではなく、{土地|とち}の{形|かたち}や{古|ふる}い{道|みち}に{沿|そ}っていました。'),
  ch('q5', 'detail', 'Hur ser gatorna ut i en stad med rutnätsplan?', ['Raka gator som korsar varandra', 'Smala gator som svänger', 'Gator runt en stor mur', 'Gator som går upp på berg'],
     'Göteborg byggdes därför efter en rutnätsplan, med raka gator som korsar varandra och fyrkantiga kvarter.', 'ヨーテボリはグリッドプランで{造|つく}られ、まっすぐな{道|みち}が{交差|こうさ}し、{区画|くかく}は{四角|しかく}になっています。')])
conv = ('Ni pratar om gamla industrier och om hur städer är planerade.',
 ['Har du besökt ett industriminne? Vad såg du där?', 'Vilken sorts stad tycker du bäst om: en med smala, krokiga gator eller en med raka gator?',
  'Hur är städerna planerade i Japan, till exempel Kyoto?', 'Vad säger husen i en stad om vem som hade makt förr?'])
fd(436, 'industriorter-och-stadsplaner', 'Industriorter och stadsplaner', '{工業町|こうぎょうまち}と{都市計画|としけいかく}',
   'Lär dig beskriva vilka spår gamla industrier har lämnat i Sverige och vad husen berättar om livet förr. Du kan också förklara skillnaden mellan en medeltida stad och en stad som byggdes efter en plan.',
   '{昔|むかし}の{産業|さんぎょう}がスウェーデンにどんな{跡|あと}を{残|のこ}したか、{建物|たてもの}が{昔|むかし}の{生活|せいかつ}について{何|なに}を{語|かた}るかを{説明|せつめい}できるようになります。また、{中世|ちゅうせい}の{町|まち}と{計画|けいかく}に{沿|そ}って{造|つく}られた{町|まち}の{違|ちが}いも{説明|せつめい}できます。',
   'C1', reading, conv, tags=['historia', 'industri', 'städer'])
