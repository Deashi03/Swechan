import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.logik.1', explanation={'sv': 'På de medeltida skolorna läste man först sju grundämnen. Tre av dem handlade om språket, och ett av dessa var logik. Logiken lärde studenterna att bygga ett argument steg för steg. Man säger också i vardagen att något är logiskt, när det verkar rimligt.',
    'ja': '{中世|ちゅうせい}の{学校|がっこう}では、まず{七|なな}つの{基礎|きそ}{科目|かもく}を{学|まな}びました。そのうち{三|みっ}つは{言葉|ことば}に{関|かん}するもので、その{一|ひと}つが{論理学|ろんりがく}でした。{論理学|ろんりがく}は、{学生|がくせい}に{議論|ぎろん}を{一歩|いっぽ}ずつ{組|く}み{立|た}てる{方法|ほうほう}を{教|おし}えました。{日常|にちじょう}でも、{筋|すじ}が{通|とお}っていることを「logiskt（{論理的|ろんりてき}だ）」と{言|い}います。'})
fix('s.legitim.1', explanation={'sv': 'Legitim betyder att något har rätt att finnas eller att bestämma, och att människor accepterar det. Man talar om en legitim regering, en legitim makt eller ett legitimt krav. Ordet är formellt och vanligt när man talar om politik och lagar.',
    'ja': '「legitim」は、{何|なに}かが{存在|そんざい}したり{決|き}めたりする{権利|けんり}があり、{人々|ひとびと}がそれを{認|みと}めていることを{表|あらわ}します。「en legitim regering（{正統|せいとう}な{政府|せいふ}）」「ett legitimt krav（{正当|せいとう}な{要求|ようきゅう}）」のように{使|つか}います。{政治|せいじ}や{法律|ほうりつ}の{話|はなし}でよく{使|つか}われる、かたい{言葉|ことば}です。'})
fix('s.suveränitet.1', examples=[{'sv': 'Landet ville behålla sin suveränitet.', 'ja': 'その{国|くに}は{自国|じこく}の{主権|しゅけん}を{守|まも}りたいと{考|かんが}えていました。'},
    {'sv': 'Andra länder måste respektera Sveriges suveränitet.', 'ja': '{他|ほか}の{国々|くにぐに}はスウェーデンの{主権|しゅけん}を{尊重|そんちょう}しなければなりません。'}])
fix('s.anarki.1', explanation={'sv': 'Anarki betyder att det inte finns någon stat eller regering. I vardagen används ordet ofta om en situation där ingen har kontroll. Men vissa filosofer menar att människor kan leva i fred och samarbeta utan en stat. Ordet kommer från grekiska och betyder ungefär utan någon som styr.',
    'ja': '「anarki」は、{国家|こっか}や{政府|せいふ}がない{状態|じょうたい}のことです。ふだんは、だれも{状況|じょうきょう}をコントロールできない{状態|じょうたい}の{意味|いみ}でよく{使|つか}われます。しかし、{一部|いちぶ}の{哲学者|てつがくしゃ}は、{国家|こっか}がなくても{人々|ひとびと}は{平和|へいわ}に{協力|きょうりょく}して{暮|く}らせると{考|かんが}えます。{語源|ごげん}はギリシャ{語|ご}で、だいたい「{治|おさ}める{者|もの}がいない」という{意味|いみ}です。'})
fix('s.tyranni.1', defSv='Ett styre där en kung eller en annan ledare styr hårt och orättvist, bara för att själv få det bra.',
    defJa='{王|おう}などの{支配者|しはいしゃ}が{自分|じぶん}のためだけに、{厳|きび}しく{不公平|ふこうへい}に{治|おさ}める{政治|せいじ}。')
fix('s.civil-olydnad.1', explanation={'sv': 'Civil olydnad är ett sätt att protestera. Man bryter mot lagen helt öppet och tar straffet, för att visa att lagen är orättvis. År 1930 gick Gandhi och tusentals andra till havet för att göra eget salt, fast det inte var tillåtet. Bara Storbritannien fick sälja salt i Indien.',
    'ja': '「civil olydnad」は{抗議|こうぎ}の{一|ひと}つの{形|かたち}です。{法律|ほうりつ}が{不公平|ふこうへい}だと{示|しめ}すために、{公然|こうぜん}と{法律|ほうりつ}を{破|やぶ}り、{罰|ばつ}を{受|う}け{入|い}れます。1930{年|ねん}、ガンディーと{何千人|なんぜんにん}もの{人々|ひとびと}は、{許|ゆる}されていなかったのに、{自分|じぶん}たちで{塩|しお}を{作|つく}るために{海|うみ}まで{歩|ある}きました。インドで{塩|しお}を{売|う}ることが{許|ゆる}されていたのは、イギリスだけだったのです。'})
fix('s.maktutövning.1', explanation={'sv': 'Maktutövning betyder att man använder makt, till exempel när en myndighet fattar beslut om en person, när polisen griper någon eller när en chef bestämmer över dem som arbetar på företaget. Ordet är formellt. Man talar om offentlig maktutövning när staten eller kommunen bestämmer över medborgarna.',
    'ja': '「maktutövning」は{権力|けんりょく}を{使|つか}うことです。たとえば、{役所|やくしょ}が{個人|こじん}について{決定|けってい}するとき、{警察|けいさつ}が{人|ひと}を{逮捕|たいほ}するとき、{上司|じょうし}が{会社|かいしゃ}で{働|はたら}く{人|ひと}について{決|き}めるときなどです。かたい{言葉|ことば}です。{国|くに}や{市|し}が{住民|じゅうみん}について{決|き}めることを「offentlig maktutövning（{公権力|こうけんりょく}の{行使|こうし}）」と{言|い}います。'})

reading = ('När är makt rätt?', [
 'Vad gör en makt legitim? Den frågan har människor ställt i flera tusen år. En makt är legitim när de flesta accepterar den som rätt och riktig. En kung som härskade över ett land för länge sedan kunde säga att Gud hade gett honom makten. I en demokrati kommer makten i stället från folket, genom fria val.',
 'En stat har vissa saker som skiljer den från andra grupper i samhället. Den har suveränitet, alltså rätt att själv bestämma över sitt land, utan att en annan stat styr. Den har också våldsmonopol: bara staten, genom till exempel polisen, får använda våld. Om det inte finns någon stat alls kan det bli anarki, och då ser ingen till att lagarna följs.',
 'Men all maktutövning är inte legitim. Om en ledare fattar godtyckliga beslut, utan regler eller goda skäl, förlorar makten sitt stöd hos folket. När en ledare bara styr för att själv få det bra och straffar alla som säger emot, talar man om tyranni. Många filosofer har menat att folket då har rätt att göra motstånd.',
 'Ett sätt att göra motstånd är civil olydnad. Man bryter öppet mot en lag som man tycker är orättvis, utan att använda våld, och tar sedan sitt straff. Gandhi i Indien och Martin Luther King i USA är två kända exempel.',
 'Filosofer använder logik för att pröva sådana argument. Om staten har våldsmonopol för att skydda människor, så följer det att staten inte får använda våldet mot dem utan skäl. Därför ska maktutövning i en demokrati ske enligt lag, och domstolarna granskar den.',
 ], [
 ch('q1', 'detail', 'Vad betyder det att en stat har suveränitet?', ['Den bestämmer själv över sitt land', 'Den har en kung', 'Den har många poliser', 'Den har fria val'],
    'Den har suveränitet, alltså rätt att själv bestämma över sitt land, utan att en annan stat styr.',
    '{主権|しゅけん}とは、{他|ほか}の{国|くに}に{治|おさ}められず、{自分|じぶん}の{国|くに}のことを{自分|じぶん}で{決|き}める{権利|けんり}です。'),
 tf('q2', 'detail', 'Våldsmonopol betyder att alla grupper i ett land får använda våld.', False,
    'Den har också våldsmonopol: bara staten, genom till exempel polisen, får använda våld.',
    '{暴力|ぼうりょく}を{使|つか}ってよいのは{国家|こっか}だけです。'),
 ch('q3', 'usage', 'En ledare styr bara för att själv få det bra och straffar alla som säger emot. Vilket ord passar?', ['Tyranni', 'Anarki', 'Suveränitet', 'Logik'],
    'När en ledare bara styr för att själv få det bra och straffar alla som säger emot, talar man om tyranni.',
    '{自分|じぶん}のためだけに{治|おさ}め、{反対|はんたい}する{人|ひと}を{罰|ばっ}するのは「tyranni（{暴政|ぼうせい}）」です。'),
 tf('q4', 'inference', 'En ledare som fattar beslut utan regler kan förlora folkets stöd.', True,
    'Om en ledare fattar godtyckliga beslut, utan regler eller goda skäl, förlorar makten sitt stöd hos folket.',
    '{規則|きそく}や{理由|りゆう}のない{決定|けってい}をすると、{権力|けんりょく}は{国民|こくみん}の{支持|しじ}を{失|うしな}います。'),
 ch('q5', 'inference', 'Vad har Gandhi och Martin Luther King gemensamt enligt texten?', ['De använde civil olydnad', 'De var kungar', 'De skrev om logik', 'De ville ha anarki'],
    'Gandhi i Indien och Martin Luther King i USA är två kända exempel.',
    '{二人|ふたり}とも、{暴力|ぼうりょく}を{使|つか}わずに{不公平|ふこうへい}な{法律|ほうりつ}を{破|やぶ}る「{市民的不服従|しみんてきふふくじゅう}」の{有名|ゆうめい}な{例|れい}です。'),
 ])
conv = ('Ni diskuterar när en stat har rätt att bestämma över människor.',
 ['Vad gör en regering legitim, tycker du?', 'Finns det situationer där civil olydnad är rätt?',
  'Hur fick kejsare och shoguner i Japans historia sin makt?', 'Varför är det viktigt att domstolarna granskar statens maktutövning?'])
fo(10, 'legitim-makt-och-tyranni', 'Legitim makt och tyranni', '{正統|せいとう}な{権力|けんりょく}と{暴政|ぼうせい}',
   'Lär dig förklara vad som gör en stats makt legitim, vad som händer när makten missbrukas och hur människor har gjort motstånd utan våld.',
   '{国家|こっか}の{権力|けんりょく}が{何|なに}によって{正統|せいとう}になるのか、{権力|けんりょく}が{乱用|らんよう}されるとどうなるのか、そして{人々|ひとびと}が{暴力|ぼうりょく}を{使|つか}わずにどう{抵抗|ていこう}してきたかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['historia', 'statsvetenskap', 'makt'])
