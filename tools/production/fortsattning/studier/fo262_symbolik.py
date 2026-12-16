import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.symbolisera.1', examples=[{'sv': 'Ljuset i fönstret symboliserar hopp.', 'ja': '{窓|まど}の{明|あ}かりは{希望|きぼう}を{象徴|しょうちょう}しています。'},
    {'sv': 'I många länder har en vit fågel fått symbolisera fred.', 'ja': '{多|おお}くの{国|くに}で、{白|しろ}い{鳥|とり}は{平和|へいわ}を{象徴|しょうちょう}するものになっています。'}])
fix('s.förebåda.1', examples=[{'sv': 'De mörka molnen förebådar kraftigt regn.', 'ja': '{黒|くろ}い{雲|くも}は{大雨|おおあめ}の{前兆|ぜんちょう}です。'},
    {'sv': 'Redan i första kapitlet förebådas slutet av ett trasigt fönster.', 'ja': '{第一章|だいいっしょう}ですでに、{割|わ}れた{窓|まど}が{結末|けつまつ}を{予告|よこく}しています。'}],
    explanation={'sv': 'Författare använder ofta små detaljer som förebådar vad som ska hända senare: en svart fågel på taket, ett plötsligt åskväder eller en tyst telefon. Läsaren förstår det ofta först när man läser boken en andra gång. Antyda betyder att man säger något utan att säga det rakt ut, men förebåda handlar om framtiden.',
    'ja': '{作者|さくしゃ}は、あとで{起|お}こることを{予告|よこく}する{小|ちい}さな{細部|さいぶ}をよく{使|つか}います。{屋根|やね}の{上|うえ}の{黒|くろ}い{鳥|とり}、{突然|とつぜん}の{雷雨|らいう}、{鳴|な}らない{電話|でんわ}などです。{読者|どくしゃ}は{二回目|にかいめ}に{読|よ}んだときに{初|はじ}めて{気|き}づくことがよくあります。「antyda（ほのめかす）」ははっきり{言|い}わずに{伝|つた}えることですが、「förebåda」は{未来|みらい}のことです。'})

reading = ('Djur som betyder något annat', [
 'Den här gången har bokcirkeln läst Djurfarmen av George Orwell. På ytan är det en enkel berättelse om djur som tar över en bondgård. Men bibliotekarien Ingrid förklarar att boken är en allegori: djuren symboliserar människor och grupper i Sovjetunionens historia.',
 'Grisarna står för de nya ledarna, och gården står för hela landet. Omar säger att det är lättare att se symboliken när man vet lite om historien. Utan den kunskapen blir boken bara en saga om djur. Med den kunskapen ser man att boken är full av samhällskritik: den visar hur makt kan förändra dem som har den.',
 'Sedan pratar gruppen om symboler i andra böcker. En symbol är ofta något konkret, till exempel en ros, ett tåg eller ett öppet fönster, som står för något abstrakt. Lena säger att vädret ofta speglar personernas känslor. Mörka moln kan förebåda att något hemskt ska hända.',
 'Kenji berättar om de rosa blommorna på träden i Japan på våren. De blommar bara några dagar och symboliserar att livet är kort. I japanska dikter har årstiderna en djup symbolisk betydelse, och ett enda ord kan vara laddat med känslor.',
 'Ingrid säger att författare sällan förklarar sina symboler. De antyder bara, och läsaren får själv se kontrasten mellan ljus och mörker eller den dystra stämningen i ett rum. – Men alla symboler betyder inte samma sak överallt, säger Naoko. Vitt står för sorg i vissa länder och för glädje i andra. Ingrid avslutar med en närläsning av en enda sida. Då ser alla hur en dyster stämning kan genomsyra en hel text.',
 ], [
 ch('q1', 'detail', 'Vem står grisarna för i Djurfarmen?', ['De nya ledarna', 'Bönderna', 'Barnen på gården', 'Läsaren'],
    'Grisarna står för de nya ledarna, och gården står för hela landet.',
    '{豚|ぶた}たちは{新|あたら}しい{指導者|しどうしゃ}たちを{表|あらわ}しています。', correct=2),
 ch('q2', 'usage', 'Varför kallar Ingrid boken en allegori?', ['Djuren symboliserar människor och grupper i historien', 'Boken handlar om riktiga djur på en gård', 'Boken är skriven för barn', 'Boken har inget slut'],
    'Men bibliotekarien Ingrid förklarar att boken är en allegori: djuren symboliserar människor och grupper i Sovjetunionens historia.',
    '{動物|どうぶつ}たちが{歴史|れきし}の{中|なか}の{人々|ひとびと}や{集団|しゅうだん}を{象徴|しょうちょう}しているからです。', correct=1),
 ch('q3', 'detail', 'Vad symboliserar de rosa blommorna i Japan enligt Kenji?', ['Att livet är kort', 'Att våren är kall', 'Att Japan är ett stort land', 'Att man ska resa'],
    'De blommar bara några dagar och symboliserar att livet är kort.',
    '{桜|さくら}は{数日|すうじつ}しか{咲|さ}かず、{人生|じんせい}が{短|みじか}いことを{象徴|しょうちょう}しています。', correct=1),
 tf('q4', 'detail', 'Enligt Ingrid förklarar författare oftast sina symboler.', False,
    'Ingrid säger att författare sällan förklarar sina symboler.',
    '{作者|さくしゃ}が{象徴|しょうちょう}を{説明|せつめい}することはめったにない、とイングリッドは{言|い}います。'),
 tf('q5', 'inference', 'Naoko menar att en färg kan betyda olika saker i olika länder.', True,
    'Vitt står för sorg i vissa länder och för glädje i andra. Ingrid avslutar med en närläsning av en enda sida. Då ser alla hur en dyster stämning kan genomsyra en hel text.',
    '{白|しろ}は、ある{国|くに}では{悲|かな}しみを、{別|べつ}の{国|くに}では{喜|よろこ}びを{表|あらわ}します。'),
 ])
conv = ('Ni pratar om symboler i böcker, filmer och i era egna kulturer.', ['Vilka symboler är viktiga i Japan? Vad står de för?', 'Har du läst en bok där vädret speglar personernas känslor?', 'Finns det färger som betyder olika saker i Sverige och Japan?', 'Tycker du om böcker med mycket symbolik, eller vill du hellre läsa en enkel berättelse?'])
fo(262, 'symbolik', 'Symbolik', '{象徴|しょうちょう}',
   'Du lär dig tala om symboler i litteraturen: hur en konkret sak kan stå för något abstrakt, hur en hel berättelse kan vara en allegori och hur detaljer som vädret kan spegla känslor eller förebåda vad som ska hända.',
   '{文学|ぶんがく}の{象徴|しょうちょう}について{話|はな}せるようになります。{具体的|ぐたいてき}なものが{抽象的|ちゅうしょうてき}なことをどう{表|あらわ}すか、{物語|ものがたり}{全体|ぜんたい}がどうアレゴリーになりうるか、そして{天気|てんき}のような{細部|さいぶ}が{感情|かんじょう}をどう{映|うつ}し{出|だ}し、これから{起|お}こることをどう{予告|よこく}するかを{学|まな}びます。',
   'B2', reading, conv, tags=['litteratur', 'läsa', 'analys'], factSources=[{'text': 'Djurfarmen (Animal Farm) av George Orwell kom ut 1945 och brukar läsas som en allegori över Sovjetunionens historia.', 'source': 'Nationalencyklopedin, uppslagsordet George Orwell', 'checked': '2026-11-26', 'recheck': 'aldrig'}])
