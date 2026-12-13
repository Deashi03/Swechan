import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.förfall.1', explanation={
    'sv': 'Förfall kan handla om saker, till exempel ett gammalt hus där det regnar in genom taket och fönstren är trasiga. Men det kan också handla om ett rike eller ett samhälle som blir svagare och fattigare. Verbet är förfalla, och ett hus som är i dåligt skick kallas förfallet.',
    'ja': '「förfall」は、{屋根|やね}から{雨|あめ}がもれて{窓|まど}が{割|わ}れた{古|ふる}い{家|いえ}のような、{物|もの}について{使|つか}います。また、{国|くに}や{社会|しゃかい}が{弱|よわ}く{貧|まず}しくなっていくことも{表|あらわ}します。{動詞|どうし}は「förfalla」で、ひどく{傷|いた}んだ{家|いえ}は「förfallet」と{言|い}います。'})
fix('s.barbar.1', explanation={
    'sv': 'För grekerna lät andra språk konstiga, och därför kallade de utlänningar för barbarer. Romarna använde ordet om folken utanför riket, till exempel germanerna. I dag är barbar ett elakt ord för en person som är rå och farlig. Man ska vara försiktig med att kalla andra folk för barbarer.',
    'ja': 'ギリシャ{人|じん}には{外国|がいこく}の{言葉|ことば}が{変|へん}に{聞|き}こえたので、{外国人|がいこくじん}を「barbar」と{呼|よ}びました。ローマ{人|じん}は、ゲルマン{人|じん}など{帝国|ていこく}の{外|そと}の{民族|みんぞく}をこう{呼|よ}びました。{今|いま}では、{乱暴|らんぼう}で{危険|きけん}な{人|ひと}をけなす{言葉|ことば}です。{他|ほか}の{民族|みんぞく}を「barbarer」と{呼|よ}ぶことには{注意|ちゅうい}が{必要|ひつよう}です。'})
fix('s.barbar.2', defSv='En person som är rå och elak mot andra. Ordet är elakt.')
fix('s.toga.1', explanation={
    'sv': 'Togan visade att man var romersk medborgare. Den var stor och tung, och det var svårt att arbeta i den. Därför bar man den mest vid viktiga tillfällen, till exempel i senaten eller vid fester. Slavar fick inte bära toga.',
    'ja': 'トーガは、ローマ{市民|しみん}であることを{示|しめ}すものでした。{大|おお}きくて{重|おも}く、{着|き}たまま{働|はたら}くのは{大変|たいへん}でした。そのため、{元老院|げんろういん}や{祝|いわ}いの{席|せき}など、{大切|たいせつ}な{場面|ばめん}で{主|おも}に{着|き}られました。{奴隷|どれい}はトーガを{着|き}ることが{許|ゆる}されませんでした。'})
fix('s.olivolja.1', defSv='En gul eller grön vätska som man gör av oliver och lagar mat med.',
    defJa='オリーブから{作|つく}る、{料理|りょうり}に{使|つか}う{黄色|きいろ}や{緑色|みどりいろ}の{液体|えきたい}。オリーブの{油|あぶら}。')
fix('s.amfora.1', defSv='En stor och smal kruka av lera med två handtag, som man förr hade vin och olivolja i.',
    examples=[{'sv': 'De hittade en amfora på botten av havet.', 'ja': '{彼|かれ}らは{海|うみ}の{底|そこ}でアンフォラを{見|み}つけました。'},
              {'sv': 'På skeppet fanns hundratals amforor med olivolja.', 'ja': 'その{船|ふね}には、オリーブオイルの{入|はい}ったアンフォラが{何百|なんびゃく}もありました。'}])

reading = ('Antika städer och Roms fall', [
 'I en antik stad i det romerska riket var torget stadens mitt. Där fanns tempel, butiker och domstolar. Rika män i vit toga träffades och pratade om stadens frågor, och bönder sålde bröd, frukt och vin.',
 'Två varor var särskilt viktiga: vin och olivolja. Olivoljan använde man i maten, i lampor och för att tvätta kroppen. Man skickade varorna med skepp i stora krukor av lera som kallades amforor. I dag hittar man ofta amforor på havets botten.',
 'Under de sista hundra åren blev riket svagare. Det var många krig om tronen, och det kostade mycket pengar att skydda de långa gränserna. Riket gick mot förfall, och många städer blev mindre.',
 'Samtidigt förändrades religionen. År 380 blev kristendomen statsreligion, och snart fick man inte längre offra i de gamla templen.',
 'Romarna kallade folken utanför riket för barbarer. På 400-talet tog sådana folk allt större delar av riket. År 410 plundrade de Rom, och år 476 fick delen i väster sin siste kejsare. Delen i öster levde kvar i nästan tusen år till.'],
 [ch('q1', 'detail', 'Vad fanns vid torget i en antik stad?', ['Tempel, butiker och domstolar', 'Skepp och amforor', 'Soldater som skyddade gränsen', 'Hus för barbarer'],
     'Där fanns tempel, butiker och domstolar.', '{広場|ひろば}には{神殿|しんでん}や{店|みせ}、{裁判所|さいばんしょ}がありました。'),
  ch('q2', 'detail', 'Vad använde man olivolja till?', ['Mat, lampor och att tvätta kroppen', 'Att bygga hus', 'Att betala skatt', 'Att göra togor'],
     'Olivoljan använde man i maten, i lampor och för att tvätta kroppen.', 'オリーブオイルは、{料理|りょうり}やランプ、{体|からだ}を{洗|あら}うために{使|つか}われました。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Soldaterna … staden och tog allt som var värdefullt.”', ['plundrade', 'offrade', 'skickade', 'lottade'],
     'År 410 plundrade de Rom, och år 476 fick delen i väster sin siste kejsare.', '{力|ちから}ずくで{価値|かち}のあるものを{奪|うば}うことは「plundra（{略奪|りゃくだつ}する）」です。'),
  tf('q4', 'inference', 'När riket gick mot förfall blev städerna större.', False,
     'Riket gick mot förfall, och många städer blev mindre.', '{帝国|ていこく}は{衰退|すいたい}し、{多|おお}くの{都市|とし}が{小|ちい}さくなりました。'),
  tf('q5', 'inference', 'Hela det romerska riket tog slut år 476.', False,
     'Delen i öster levde kvar i nästan tusen år till.', '{東|ひがし}の{部分|ぶぶん}は、さらに{千年|せんねん}{近|ちか}く{続|つづ}きました。')])
conv = ('Ni pratar om livet i antika städer och om varför stora riken går under.',
 ['Hur skulle en vanlig dag på torget i en antik stad se ut, tror du?', 'Vilka varor är viktiga i handeln i ditt land i dag?',
  'Varför tror du att ett stort rike som Rom gick mot förfall?', 'Varför är det problematiskt att kalla andra folk för barbarer?'])
gk(113, 'antika-stader-och-roms-fall', 'Antika städer och Roms fall', '{古代|こだい}の{都市|とし}とローマの{衰亡|すいぼう}',
   'Lär dig hur livet på torget i en romersk stad såg ut, vilka varor som var viktiga i handeln och varför den västra delen av det romerska riket till slut gick under.',
   'ローマの{都市|とし}の{広場|ひろば}での{生活|せいかつ}がどのようなものだったか、{交易|こうえき}でどんな{品物|しなもの}が{大切|たいせつ}だったか、そしてローマ{帝国|ていこく}の{西|にし}の{部分|ぶぶん}がなぜついに{滅|ほろ}びたかを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'antiken', 'rom'],
   factSources=[('Kristendomen blev statsreligion i Romarriket år 380; offer i de gamla templen förbjöds på 390-talet.', 'Nationalencyklopedin, ”kristendom”, ”Theodosius I”', 'aldrig'),
                ('Rom plundrades av västgoterna år 410; den siste västromerske kejsaren avsattes 476, medan Östrom bestod till 1453.', 'Nationalencyklopedin, ”Romerska riket”', 'aldrig')])
