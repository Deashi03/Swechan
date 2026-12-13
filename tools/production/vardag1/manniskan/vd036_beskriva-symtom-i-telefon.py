import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.förebyggande.1', examples=[{'sv': 'Träning är en förebyggande åtgärd.', 'ja': '{運動|うんどう}は{予防|よぼう}のための{対策|たいさく}です。'}],
    explanation={'sv': 'Förebyggande betyder att något görs för att en sjukdom eller ett problem inte ska uppstå. Att träna, äta bra och gå på kontroll hos läkaren är exempel på förebyggande vård. Man pratar också om förebyggande arbete mot brott eller olyckor.',
                 'ja': '「förebyggande」は、{病気|びょうき}や{問題|もんだい}が{起|お}こらないようにするために{行|おこな}う、という{意味|いみ}です。{運動|うんどう}すること、よい{食事|しょくじ}をとること、{医者|いしゃ}の{検査|けんさ}を{受|う}けることは、{予防|よぼう}のための{医療|いりょう}の{例|れい}です。{犯罪|はんざい}や{事故|じこ}を{防|ふせ}ぐ「förebyggande arbete（{予防|よぼう}の{取|と}り{組|く}み）」という{言|い}い{方|かた}もします。'})
fix('s.symtom.1', defSv='Något i kroppen som visar att man är sjuk, till exempel att man hostar eller har ont i halsen.',
    defJa='{咳|せき}が{出|で}たり{喉|のど}が{痛|いた}かったりするなど、{病気|びょうき}であることを{示|しめ}す{体|からだ}の{変化|へんか}。')
fix('s.smyga-sig-på.1', examples=[
    {'sv': 'Förkylningen smög sig på under veckan.', 'ja': '{風邪|かぜ}がその{週|しゅう}にじわじわやってきました。'},
    {'sv': 'Tröttheten smyger sig på under eftermiddagen.', 'ja': '{疲|つか}れは{午後|ごご}の{間|あいだ}にじわじわとやってきます。'}],
    explanation={'sv': 'Att något smyger sig på betyder att det kommer så långsamt att man inte märker när det börjar. Man använder uttrycket om förkylningar, trötthet och ont i huvudet, men också om känslor och om hösten. Motsatsen är att något kommer plötsligt. För läkaren är det viktigt att veta om besvären kom plötsligt eller smög sig på.',
                 'ja': '「smyga sig på」は、いつ{始|はじ}まったのか{気|き}づかないほど、ゆっくりやってくることです。{風邪|かぜ}・{疲|つか}れ・{頭痛|ずつう}のほか、{気持|きも}ちや{秋|あき}の{訪|おとず}れについても{使|つか}います。{反対|はんたい}は{急|きゅう}に{来|く}ることです。{医者|いしゃ}にとって、{症状|しょうじょう}が{急|きゅう}に{出|で}たのか、じわじわ{来|き}たのかを{知|し}ることは{大切|たいせつ}です。'})
fix('s.komma-och-gå.1', examples=[{'sv': 'Det gör inte ont hela tiden. Det kommer och går.', 'ja': 'ずっと{痛|いた}いわけではありません。{痛|いた}みは{出|で}たり{消|き}えたりします。'}],
    frame={'subject': 'Det'})
fix('s.avta.1', examples=[
    {'sv': 'Regnet avtog efter en timme.', 'ja': '1{時間|じかん}{後|ご}に{雨|あめ}が{弱|よわ}まりました。'},
    {'sv': 'Det gjorde mycket ont i går, men nu har det avtagit.', 'ja': '{昨日|きのう}はとても{痛|いた}かったのですが、{今|いま}はおさまってきました。'}],
    explanation={'sv': 'Avta betyder att något blir mindre eller svagare, lite i taget. Man använder ordet när något gör mindre ont, och om regn, vind och ljud. Det är lite formellt. I vardagen säger man hellre att det går över eller blir bättre. Om det gör mindre ont är det oftast ett gott tecken.',
                 'ja': '「avta」は、{何|なに}かが{少|すこ}しずつ{小|ちい}さく{弱|よわ}くなることです。{痛|いた}みが{弱|よわ}まるときや、{雨|あめ}・{風|かぜ}・{音|おと}について{使|つか}います。{少|すこ}しかたい{言葉|ことば}で、{日常|にちじょう}では「det går över（おさまる）」や「blir bättre（よくなる）」と{言|い}うことが{多|おお}いです。{痛|いた}みが{弱|よわ}まるのは、たいていよいサインです。'},
    frame={'subject': 'Regnet'})
fix('s.förvärras.1', examples=[
    {'sv': 'Om symtomen förvärras ska du ringa igen.', 'ja': '{症状|しょうじょう}が{悪化|あっか}したら、もう{一度|いちど}{電話|でんわ}してください。'},
    {'sv': 'Hans förkylning förvärrades när det blev kallt.', 'ja': '{寒|さむ}くなると、{彼|かれ}の{風邪|かぜ}は{悪化|あっか}しました。'}])
fix('s.utstrålande.1', defSv='När det gör ont: som börjar på ett ställe och känns även på andra ställen.',
    defJa='{痛|いた}みについて：ある{場所|ばしょ}から{始|はじ}まり、ほかの{場所|ばしょ}でも{感|かん}じる。',
    examples=[
    {'sv': 'Det gör ont i ryggen, och det är utstrålande ner i benet.', 'ja': '{背中|せなか}が{痛|いた}くて、その{痛|いた}みが{脚|あし}へ{広|ひろ}がっています。'},
    {'sv': 'Det strålar ut från ryggen ner i benet.', 'ja': '{痛|いた}みは{背中|せなか}から{脚|あし}へと{広|ひろ}がっています。'}],
    explanation={'sv': 'Utstrålande betyder att det gör ont på ett ställe, men att det sprider sig till andra ställen, som ljuset från en lampa. Ont i ryggen kan till exempel kännas ända ner i benet. Läkare frågar ofta om det sprider sig, för det hjälper dem att förstå var det kommer ifrån. Om det strålar ut i vänster arm kan det vara ett tecken på problem med hjärtat.',
                 'ja': '「utstrålande」は、ある{場所|ばしょ}が{痛|いた}くて、その{痛|いた}みがランプの{光|ひかり}のようにほかの{場所|ばしょ}へ{広|ひろ}がることです。たとえば{背中|せなか}の{痛|いた}みが{脚|あし}まで{感|かん}じられることがあります。{痛|いた}みがどこから{来|き}ているのかを{知|し}る{手|て}がかりになるので、{医者|いしゃ}はよく{痛|いた}みが{広|ひろ}がるかどうかを{聞|き}きます。{左腕|ひだりうで}に{広|ひろ}がる{痛|いた}みは、{心臓|しんぞう}の{問題|もんだい}のサインのこともあります。'},
    usageNote={'sv': 'Utstrålande säger var det gör ont, men intensitet säger hur ont det gör.', 'ja': '「utstrålande」はどこが{痛|いた}いかを、「intensitet」はどのくらい{痛|いた}いかを{表|あらわ}します。'})
fix('s.intensitet.1', synonyms=[{'senseId': 's.smärtskala.1', 'relation': 'related'}], examples=[
    {'sv': 'Intensiteten i träningen var hög.', 'ja': 'トレーニングの{強度|きょうど}は{高|たか}かったです。'},
    {'sv': 'Intensiteten ökade under natten, och det gjorde mer och mer ont.', 'ja': '{夜|よる}の{間|あいだ}に{強|つよ}さが{増|ま}して、どんどん{痛|いた}くなりました。'}],
    explanation={'sv': 'Intensitet betyder hur stark något är, till exempel ljus, ljud, träning eller hur ont något gör. När man berättar för vården hur ont det gör, kan man säga att intensiteten är låg, hög eller att den ökar. Ordet är lite formellt. I vardagen frågar man hellre hur ont det gör.',
                 'ja': '「intensitet」は、{光|ひかり}・{音|おと}・{運動|うんどう}・{痛|いた}みなどがどのくらい{強|つよ}いかという{意味|いみ}です。{医療|いりょう}にどのくらい{痛|いた}いかを{伝|つた}えるとき、{強|つよ}さが{低|ひく}い・{高|たか}い・{増|ふ}えている、と{言|い}えます。{少|すこ}しかたい{言葉|ことば}で、{日常|にちじょう}では「hur ont det gör（どのくらい{痛|いた}いか）」と{聞|き}くほうが{普通|ふつう}です。'},
    usageNote={'sv': 'Man kan mäta intensiteten på en skala från 0 till 10. Utstrålande handlar om var det gör ont, inte om hur ont det gör.', 'ja': '{強|つよ}さは0から10までの{段階|だんかい}で{表|あらわ}すことができます。「utstrålande」はどこが{痛|いた}いかについての{言葉|ことば}で、どのくらい{痛|いた}いかではありません。'})
reading = ('Ett samtal till 1177', [
 'Kenji har haft ont i ryggen i en vecka. En kväll ringer han 1177 för att få råd. Hans fru Yuki sitter bredvid och lyssnar.',
 '– Hej, vilka symtom har du? frågar sjuksköterskan. – Jag har besvär med ryggen, säger Kenji. – När började det? – Det kom inte plötsligt. Det smög sig på, och sedan har det gradvis blivit värre.',
 '– Kommer och går det, eller gör det ont hela tiden? – Det gör ont hela tiden. Och det är utstrålande, från ryggen ner i vänster ben.',
 '– Hur hög är intensiteten, från noll till tio? – Ungefär sex. Men det avtar lite när jag ligger ner.',
 '– Vila, gå korta promenader och använd värme. Om det förvärras ska du ringa igen eller träffa en läkare, säger sjuksköterskan.',
 'Efter samtalet säger Yuki: – Du sitter för mycket vid datorn. Vi borde börja träna tillsammans. Det är förebyggande. Kenji skrattar: – Ja, och jag borstar tänderna med fluor varje kväll. Det är också förebyggande!'],
 [ch('q1', 'detail', 'Hur länge har Kenji haft ont i ryggen?', ['I en vecka', 'I en dag', 'I en månad', 'I ett år'],
     'Kenji har haft ont i ryggen i en vecka.', 'ケンジは1{週間|しゅうかん}{前|まえ}から{背中|せなか}が{痛|いた}いです。'),
  ch('q2', 'usage', 'Kenji säger att det ”smög sig på”. Vad betyder det?', ['Det kom långsamt, så att han inte märkte det först', 'Det kom plötsligt', 'Det har gått över', 'Det gör bara ont på natten'],
     'Det smög sig på, och sedan har det gradvis blivit värre.', '「smyga sig på」は、{最初|さいしょ}は{気|き}づかないほどゆっくり{始|はじ}まることです。'),
  tf('q3', 'detail', 'Det gör bara ont ibland i Kenjis rygg.', False,
     '– Det gör ont hela tiden.', 'ケンジの{背中|せなか}はずっと{痛|いた}いです。'),
  ch('q4', 'detail', 'När avtar det lite?', ['När han ligger ner', 'När han går', 'När han sitter vid datorn', 'När han äter'],
     'Men det avtar lite när jag ligger ner.', '{横|よこ}になると{少|すこ}し{痛|いた}みがおさまります。'),
  tf('q5', 'inference', 'Sjuksköterskan tycker att Kenji måste åka till sjukhuset i kväll.', False,
     '– Vila, gå korta promenader och använd värme.', '{看護師|かんごし}は{休|やす}んで{散歩|さんぽ}をし、{温|あたた}めるようにと{言|い}っています。すぐに{病院|びょういん}へ{行|い}く{必要|ひつよう}はありません。')])
conv = ('Ni övar på att beskriva symtom för vården.',
 ['Hur skulle du berätta för en sjuksköterska att du har ont i huvudet?', 'När räcker det att vila hemma, och när behöver man träffa en läkare?', 'Finns det något som liknar 1177 i Japan?', 'Vad gör du för att förebygga sjukdomar?'])
vd(36, 'beskriva-symtom-i-telefon', 'Beskriva symtom i telefon', '{電話|でんわ}で{症状|しょうじょう}を{説明|せつめい}する',
   'Lär dig beskriva när besvären började, hur de ändras och var det gör ont, när du ringer vården.',
   '{医療機関|いりょうきかん}に{電話|でんわ}するとき、{症状|しょうじょう}がいつ{始|はじ}まり、どう{変|か}わり、どこが{痛|いた}いかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['hälsa', 'vården'])
