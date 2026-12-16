import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.böljande.1', explanation={'sv': 'Ett böljande landskap har mjuka, runda former. Marken går långsamt upp och ner, som stora vågor, men det finns inga branta backar. Ordet är vanligt när man beskriver landskap i texter, men man använder det inte så ofta när man pratar.',
    'ja': '「böljande」な{風景|ふうけい}は、やわらかく{丸|まる}みのある{形|かたち}をしています。{土地|とち}が{大|おお}きな{波|なみ}のようにゆっくり{上|あ}がったり{下|さ}がったりしていますが、{急|きゅう}な{坂|さか}はありません。{文章|ぶんしょう}で{風景|ふうけい}を{描写|びょうしゃ}するときによく{使|つか}いますが、{話|はな}すときにはあまり{使|つか}いません。'})
fix('s.utter.1', defSv='Ett långt, smalt djur med tjockt brunt hår som lever vid sjöar och floder. Det simmar mycket bra och äter fisk.')
fix('s.havslevande.1', examples=[{'sv': 'Valar är havslevande däggdjur.', 'ja': 'クジラは{海|うみ}にすむ{哺乳類|ほにゅうるい}です。'},
    {'sv': 'Många havslevande arter skadas av plast i havet.', 'ja': '{多|おお}くの{海|うみ}の{生|い}き{物|もの}が、{海|うみ}のプラスチックで{害|がい}を{受|う}けています。'}],
    explanation={'sv': 'Havslevande betyder att ett djur eller en växt lever i havet. Man talar om havslevande däggdjur, fiskar och fåglar. Havslevande däggdjur, till exempel valar, andas luft precis som andra däggdjur, så de måste komma upp till ytan för att andas. På samma sätt finns ordet landlevande.',
                 'ja': '「havslevande」は、{動物|どうぶつ}や{植物|しょくぶつ}が{海|うみ}で{暮|く}らしていることを{表|あらわ}します。{海|うみ}にすむ{哺乳類|ほにゅうるい}・{魚|さかな}・{鳥|とり}について{使|つか}います。クジラなどの{海生哺乳類|かいせいほにゅうるい}も、ほかの{哺乳類|ほにゅうるい}と{同|おな}じように{空気|くうき}を{吸|す}うので、{息|いき}をするために{水面|すいめん}に{上|あ}がってこなければなりません。{同|おな}じ{作|つく}りの{言葉|ことば}に「landlevande（{陸|りく}にすむ）」があります。'})
fix('s.kut.1', defSv='Ungen till ett havslevande däggdjur som ligger på isen eller på stenar vid havet, simmar bra och äter fisk.',
    defJa='{氷|こおり}の{上|うえ}や{海辺|うみべ}の{岩|いわ}の{上|うえ}に{寝|ね}そべり、{泳|およ}ぎがうまく{魚|さかな}を{食|た}べる{海|うみ}の{哺乳類|ほにゅうるい}（アザラシ）の{子|こ}ども。',
    examples=[{'sv': 'Kuten låg ensam på isen och väntade på sin mamma.', 'ja': 'アザラシの{赤|あか}ちゃんは、{氷|こおり}の{上|うえ}でひとりで{母親|ははおや}を{待|ま}っていました。'},
              {'sv': 'Mamman föder sin kut på isen eller på ett skär.', 'ja': '{母親|ははおや}は{氷|こおり}の{上|うえ}や{小島|こじま}で{子|こ}を{産|う}みます。'}],
    explanation={'sv': 'En kut är en unge som nyss har fötts. Hos vissa arter har kutarna vitt och mjukt hår de första veckorna. Om man hittar en ensam kut på en strand ska man inte röra den, eftersom mamman ofta bara är ute i vattnet och äter.',
                 'ja': '「kut」は、{生|う}まれたばかりのアザラシの{子|こ}どものことです。{種|しゅ}によっては、{赤|あか}ちゃんは{最初|さいしょ}の{数週間|すうしゅうかん}、{白|しろ}くてやわらかい{毛|け}におおわれています。{浜辺|はまべ}でひとりでいる{赤|あか}ちゃんを{見|み}つけても、{母親|ははおや}は{近|ちか}くの{海|うみ}で{食|た}べ{物|もの}をとっているだけのことが{多|おお}いので、さわってはいけません。'})
fix('s.knubbsäl.1', defSv='Ett ganska litet havslevande däggdjur med runt huvud som liknar en hunds. Det ligger ofta på stenar vid Västkusten, och ungen kallas kut.',
    defJa='イヌに{似|に}た{丸|まる}い{頭|あたま}をもつ、わりと{小|ちい}さな{海|うみ}の{哺乳類|ほにゅうるい}（アザラシ）。スウェーデンの{西海岸|にしかいがん}の{岩|いわ}の{上|うえ}によくいて、{子|こ}どもは「kut」と{呼|よ}ばれる。')
fix('s.vikare.1', defSv='Ett litet havslevande däggdjur som är mörkt med ljusa ringar. I Sverige lever det på isen i Bottenviken.',
    defJa='{黒|くろ}っぽく、{明|あか}るい{色|いろ}の{輪|わ}の{模様|もよう}がある{小|ちい}さな{海|うみ}の{哺乳類|ほにゅうるい}（アザラシ）。スウェーデンではボスニア{湾北部|わんほくぶ}の{氷|こおり}の{上|うえ}にすむ。',
    explanation={'sv': 'Vikaren är liten och mörk med ljusa ringar. I Östersjön lever den främst i de norra delarna, till exempel i Bottenviken, där havet fryser på vintern. Vikaren föder sin kut i en grop i snön på isen. När vintern är varm och det finns mindre is blir det svårare för vikaren.',
                 'ja': '「vikare」は{小|ちい}さくて{黒|くろ}っぽく、{明|あか}るい{輪|わ}の{模様|もよう}があります。バルト{海|かい}では、{冬|ふゆ}に{海|うみ}が{凍|こお}るボスニア{湾北部|わんほくぶ}などの{北|きた}の{海域|かいいき}におもにすんでいます。{氷|こおり}の{上|うえ}の{雪|ゆき}のくぼみで{子|こ}を{産|う}むので、{暖|あたた}かい{冬|ふゆ}で{氷|こおり}が{少|すく}なくなると、{子育|こそだ}てが{難|むずか}しくなります。'})
reading = ('En helg vid Västkusten', [
 'Karin och Kenji kör norrut genom Halland. Inne i landet är landskapet böljande, med fält, små skogar och gamla gårdar. Närmare havet blir marken platt. – Här är det lågland, säger Karin. Marken ligger bara några meter över havet.',
 'På kvällen går de runt en liten sjö. Plötsligt ser Kenji en utter som simmar med en fisk i munnen. Lite senare springer en mård över stigen och upp i ett träd. – Två djur som man sällan får se, säger Karin glatt.',
 'Nästa dag åker de på en båttur från en liten hamn i Bohuslän. På ett skär ligger en grupp knubbsälar i solen. Guiden säger att en av dem nyss har fått en kut. – Rör aldrig en kut som ligger ensam på stranden, säger hon. Mamman är oftast bara ute och äter.',
 'Guiden berättar om andra havslevande däggdjur. Vikaren lever långt norrut i Bottenviken och behöver is för att få sina ungar. Valrossen med sina långa vita tänder finns inte i Sverige, utan i Arktis.',
 'Plötsligt pekar guiden ut mot havet. En liten val kommer upp till ytan och andas ut genom blåshålet. – Sådana små valar lever här hela året, säger hon. Kenji har aldrig sett en val förut.',
 ], [
  ch('q1', 'detail', 'Hur är marken nära havet i Halland?', ['Platt och låg', 'Böljande med små skogar', 'Hög och full av berg', 'Full av sjöar'],
     'Närmare havet blir marken platt.', '{海|うみ}に{近|ちか}づくと、{土地|とち}は{平|たい}らになります。'),
  ch('q2', 'detail', 'Vad har uttern i munnen?', ['En fisk', 'En kut', 'En pinne', 'Ett ägg'],
     'Plötsligt ser Kenji en utter som simmar med en fisk i munnen.', 'カワウソは{魚|さかな}をくわえています。'),
  ch('q3', 'usage', 'Varför ska man inte röra en kut som ligger ensam?', ['Mamman är oftast bara ute och äter', 'Kuten är farlig', 'Kuten är sjuk', 'Det är för kallt på stranden'],
     'Mamman är oftast bara ute och äter.', '{母親|ははおや}はたいてい{食|た}べ{物|もの}をとりに{行|い}っているだけだからです。'),
  tf('q4', 'detail', 'Valrossar lever i Sverige.', False,
     'Valrossen med sina långa vita tänder finns inte i Sverige, utan i Arktis.', 'セイウチはスウェーデンではなく{北極|ほっきょく}にすんでいます。'),
  tf('q5', 'inference', 'Kenji ser en val för första gången.', True,
     'Kenji har aldrig sett en val förut.', 'ケンジはこれまでクジラを{見|み}たことがありませんでした。'),
 ])
conv = ('Ni pratar om djur och natur vid havet.',
 ['Vilka djur har du sett i naturen i Sverige?', 'Har du sett en val eller ett annat havslevande däggdjur? Var?', 'Tycker du mest om platt eller böljande landskap?', 'Vilka djur lever vid havet i Japan?'])
v3(54, 'djur-och-landskap-vid-havet', 'Djur och landskap vid havet', '{海辺|うみべ}の{動物|どうぶつ}と{風景|ふうけい}',
   'Lär dig beskriva landskapet vid kusten och berätta om djur som lever i och vid havet i Sverige.',
   '{海岸|かいがん}の{風景|ふうけい}を{描写|びょうしゃ}し、スウェーデンの{海|うみ}や{海辺|うみべ}にすむ{動物|どうぶつ}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['natur', 'djur', 'landskap'],
   factSources=[('Knubbsälen lever i Sverige främst på Västkusten och föder sina ungar på skär; vikaren lever i Bottenviken och föder sin unge i en snögrotta på isen.', 'Naturvårdsverket; SLU Artdatabanken, ”knubbsäl”, ”vikare”', 'aldrig'),
                ('Valrossen lever i Arktis och finns inte vilt i Sverige.', 'Nationalencyklopedin, ”valross”', 'aldrig'),
                ('Tumlaren är den enda valen som lever i svenska vatten året runt, bland annat i Västerhavet.', 'Naturhistoriska riksmuseet, ”tumlare”', 'aldrig'),
                ('Halland har en låglänt kustslätt och mer kuperad mark längre in i landet; utter och mård finns i stora delar av Sverige.', 'Nationalencyklopedin, ”Halland”; Naturhistoriska riksmuseet, ”utter”, ”mård”', 'aldrig')])
