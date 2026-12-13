import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.ATP.1', explanation={
    'sv': 'Man kan tänka på ATP som cellens pengar: cellen gör ATP i mitokondrierna och använder det när den behöver energi, till exempel när en muskel drar ihop sig. Kroppen gör av med väldigt mycket ATP varje dag.',
    'ja': 'ATPは{細胞|さいぼう}のお{金|かね}のようなものだと{考|かんが}えるとわかりやすいでしょう。{細胞|さいぼう}はミトコンドリアでATPをつくり、{筋肉|きんにく}が{縮|ちぢ}むときなど、エネルギーが{必要|ひつよう}なときにそれを{使|つか}います。{体|からだ}は{毎日|まいにち}とても{多|おお}くのATPを{使|つか}っています。'})
fix('s.glukos.1',
    examples=[{'sv': 'Kroppen gör om maten till glukos.', 'ja': '{体|からだ}は{食|た}べ{物|もの}をグルコースに{変|か}えます。'},
              {'sv': 'Cellerna använder glukos för att få energi.', 'ja': '{細胞|さいぼう}はエネルギーを{得|え}るためにグルコースを{使|つか}います。'}],
    explanation={'sv': 'Glukos är ett annat ord för druvsocker, som man använder i skolan och i vården. Det är det viktigaste sockret för kroppens celler. När man äter till exempel bröd, ris och potatis, gör kroppen om maten till glukos, som följer med blodet ut till alla celler. Kroppen behöver ett särskilt ämne för att glukosen ska komma in i cellerna. Blodsocker betyder hur mycket glukos det finns i blodet.',
                 'ja': '「glukos」はブドウ{糖|とう}の{学術的|がくじゅつてき}な{呼|よ}び{方|かた}です。{体|からだ}の{細胞|さいぼう}にとっていちばん{大切|たいせつ}な{糖|とう}です。パン、{米|こめ}、ジャガイモなどを{食|た}べると、{体|からだ}はそれをグルコースに{変|か}え、{血液|けつえき}にのってすべての{細胞|さいぼう}に{運|はこ}ばれます。グルコースが{細胞|さいぼう}に{入|はい}るには、{特別|とくべつ}な{物質|ぶっしつ}（インスリン）が{必要|ひつよう}です。「blodsocker（{血糖|けっとう}）」は、{血液|けつえき}{中|ちゅう}のグルコースの{量|りょう}のことです。'})
fix('s.förbränning.3', explanation={
    'sv': 'I vardagen pratar man ofta om kroppens förbränning. Då menar man att cellerna använder syre för att få energi ur socker och fett. Det liknar när något brinner, eftersom det också bildas gas, vatten och värme, men det sker långsamt och utan eld. Man säger till exempel att man har snabb eller långsam förbränning.',
    'ja': '{日常会話|にちじょうかいわ}では、よく「{体|からだ}の{燃焼|ねんしょう}」と{言|い}います。これは、{細胞|さいぼう}が{酸素|さんそ}を{使|つか}って{糖|とう}や{脂肪|しぼう}からエネルギーを{取|と}り{出|だ}すことです。{気体|きたい}と{水|みず}と{熱|ねつ}ができるので、{物|もの}が{燃|も}えるのに{似|に}ていますが、{火|ひ}を{使|つか}わずにゆっくり{起|お}こります。「{燃焼|ねんしょう}が{速|はや}い・{遅|おそ}い」（{代謝|たいしゃ}がいい・{悪|わる}い）のようにも{言|い}います。'})
fix('s.förbränning.2', defSv='När något brinner och blir till värme och gaser.',
    defJa='{物|もの}が{燃|も}えて、{熱|ねつ}やガスになること。',
    examples=[{'sv': 'Vid förbränning av trä bildas värme och ljus.', 'ja': '{木|き}を{燃|も}やすと、{熱|ねつ}と{光|ひかり}が{出|で}ます。'},
              {'sv': 'Förbränning av bensin i bilen ger gaser som är dåliga för luften.', 'ja': '{車|くるま}のガソリンが{燃|も}えると、{空気|くうき}に{悪|わる}いガスが{出|で}ます。'}])
fix('s.förbränning.1', examples=[{'sv': 'Värmen från förbränningen värmer många hus i staden.', 'ja': 'ごみを{焼却|しょうきゃく}した{熱|ねつ}で、{町|まち}の{多|おお}くの{家|いえ}が{暖|あたた}められています。'},
                                 {'sv': 'Sopor som man inte kan använda igen går till förbränning.', 'ja': 'もう{一度|いちど}{使|つか}えないごみは、{焼却|しょうきゃく}に{回|まわ}されます。'}])
fix('s.frigöra.1',
    examples=[{'sv': 'Svampar i skogen frigör ämnen från döda löv, så att växterna kan använda dem.', 'ja': '{森|もり}のきのこは{枯|か}れ{葉|は}から{物質|ぶっしつ}を{放出|ほうしゅつ}し、{植物|しょくぶつ}が{使|つか}えるようにします。'},
              {'sv': 'När trä brinner frigörs mycket energi.', 'ja': '{木|き}が{燃|も}えると、たくさんのエネルギーが{放出|ほうしゅつ}されます。'}],
    explanation={'sv': 'Frigöra betyder att man gör något fritt eller låter något komma ut. I naturen säger man att svampar och bakterier frigör ämnen från döda löv och trä, så att nya växter kan använda dem. Ordet används också om energi och tid: Vi måste frigöra tid för träning.',
                 'ja': '「frigöra」は、{何|なに}かを{自由|じゆう}にする、{外|そと}に{出|だ}すという{意味|いみ}です。{自然|しぜん}の{中|なか}では、きのこや{細菌|さいきん}が{枯|か}れ{葉|は}や{木|き}から{物質|ぶっしつ}を{放出|ほうしゅつ}し、{新|あたら}しい{植物|しょくぶつ}が{使|つか}えるようにする、と{言|い}います。エネルギーや{時間|じかん}についても{使|つか}います：「Vi måste frigöra tid för träning（トレーニングの{時間|じかん}を{作|つく}らなければならない）」。'},
    frame={'subject': 'Svamparna', 'complement': 'ämnen'})
fix('s.konditionsträning.1', defSv='Träning som gör hjärtat starkare och gör att man orkar mer, till exempel att springa eller cykla.',
    defJa='ランニングや{自転車|じてんしゃ}など、{心臓|しんぞう}を{強|つよ}くし、{体力|たいりょく}をつけるトレーニング。')
fix('s.andfådd.1', defSv='Som tar in luft snabbt och tungt, till exempel efter att ha sprungit.')
reading = ('Varför blir man trött när man springer?', [
 'Omar har börjat springa tre gånger i veckan. De första gångerna blir han andfådd redan efter några minuter, och benen känns tunga. Han frågar sin syster Lena, som är sjuksköterska, varför det är så svårt.',
 '– Det handlar om mitokondrierna, säger Lena. De är små organeller i cellerna. Där sker kroppens förbränning. Mitokondrierna använder syre för att frigöra energin i glukos och andra näringsämnen. Maten är alltså cellernas bränsle.',
 'Energin sparas i ett ämne som heter ATP. När du springer, använder muskelcellerna ATP för att dra ihop sig. Då behöver de mer syre, och det bildas en gas som kroppen måste bli av med. Därför blir du andfådd när du springer.',
 '– Men om du springer för fort, får musklerna inte tillräckligt med syre, säger Lena. Då gör muskelcellerna energi utan syre. Det går snabbt, men det ger mycket mindre energi, och musklerna blir snart trötta.',
 'Den goda nyheten är att konditionsträning gör att muskelcellerna får fler mitokondrier. Efter några månader har Omar mycket bättre kondition. Han springer hela vägen runt sjön utan att stanna. – Och ämnesomsättningen blir också lite snabbare, säger Lena och skrattar.'],
 [ch('q1', 'detail', 'Vad använder mitokondrierna för att frigöra energin i glukos?', ['Syre', 'Salt', 'Vatten', 'Ljus'],
     'Mitokondrierna använder syre för att frigöra energin i glukos och andra näringsämnen.', '{酸素|さんそ}を{使|つか}います。'),
  ch('q2', 'inference', 'Varför blir Omar andfådd när han springer?', ['Hans celler behöver mer syre', 'Han har ätit för mycket', 'Musklerna gör mer glukos', 'Han har för många mitokondrier'],
     'Då behöver de mer syre, och det bildas en gas som kroppen måste bli av med.', '{走|はし}ると{筋細胞|きんさいぼう}がもっと{酸素|さんそ}を{必要|ひつよう}とし、{体|からだ}から{出|だ}さなければならない{気体|きたい}もできるからです。'),
  ch('q3', 'detail', 'Vad händer när muskelcellerna gör energi utan syre?', ['De får mindre energi och blir snart trötta', 'De får mer energi än vanligt', 'De får fler mitokondrier', 'De slutar använda ATP'],
     'Det går snabbt, men det ger mycket mindre energi, och musklerna blir snart trötta.', '{速|はや}くできますが、エネルギーはずっと{少|すく}なく、{筋肉|きんにく}はすぐに{疲|つか}れます。'),
  tf('q4', 'usage', 'Lena säger att maten är cellernas bränsle.', True,
     'Maten är alltså cellernas bränsle.', '{食|た}べ{物|もの}は{細胞|さいぼう}の{燃料|ねんりょう}だと{言|い}っています。'),
  tf('q5', 'inference', 'Konditionsträning ger muskelcellerna färre mitokondrier.', False,
     'Den goda nyheten är att konditionsträning gör att muskelcellerna får fler mitokondrier.', '{持久力|じきゅうりょく}トレーニングでミトコンドリアは{増|ふ}えます。')])
conv = ('Ni pratar om träning, mat och energi.',
 ['Vilken sorts träning tycker du om? Blir du andfådd?', 'Vad äter du när du behöver mycket energi?',
  'Hur skulle du förklara vad mitokondrierna gör för en vän?', 'Tror du att man kan påverka sin ämnesomsättning? Hur?'])
gk(89, 'energi-i-kroppens-celler', 'Energi i kroppens celler', '{体|からだ}の{細胞|さいぼう}のエネルギー',
   'Lär dig förklara hur cellerna får energi ur maten med hjälp av syre, och varför träning gör att man orkar mer.',
   '{細胞|さいぼう}が{酸素|さんそ}を{使|つか}って{食|た}べ{物|もの}からどのようにエネルギーを{得|え}るか、そしてなぜトレーニングで{体力|たいりょく}がつくのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'cellbiologi', 'hälsa'])
