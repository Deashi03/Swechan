import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Glas eller glass?', [
 'Hiroshi går på en kurs i uttal på kvällarna. I torsdags berättade han för gruppen om ett missförstånd på jobbet.',
 '– Jag ville bjuda min chef på glass, men hon trodde att jag sa glas, sa han. Hon förstod inte varför jag ville ge henne ett glas. Alla skrattade. Sedan började de prata i munnen på varandra om sina egna misstag.',
 'Läraren Karin förklarade att glas och glass är ett minimalt par. – Den enda skillnaden är vokallängden, sa hon. I glas är a en lång vokal, och i glass är det en kort vokal. Därför är det lätt att förväxla orden.',
 '– Hur ser man skillnaden när man läser? frågade Yuki. – Titta på dubbelteckningen, svarade Karin. Efter en kort vokal skriver man ofta samma konsonant två gånger, som s i glass.',
 'I slutet av lektionen fick gruppen öva på en tungvrickare med många svåra konsonanter. Ingen klarade den utan fel, och alla skrattade igen.'],
 [ch('q1', 'detail', 'Vad ville Hiroshi bjuda sin chef på?', ['Glass', 'Ett glas vin', 'Kaffe', 'Lunch'],
     '– Jag ville bjuda min chef på glass, men hon trodde att jag sa glas, sa han.', 'ヒロシは{上司|じょうし}にアイスクリームをごちそうしたかったのです。'),
  tf('q2', 'inference', 'Gruppen var tyst när Hiroshi hade berättat.', False,
     'Alla skrattade. Sedan började de prata i munnen på varandra om sina egna misstag.', 'みんなは{笑|わら}って、それから{自分|じぶん}の{失敗|しっぱい}について{一斉|いっせい}に{話|はな}し{始|はじ}めました。'),
  ch('q3', 'usage', 'Varför är glas och glass ett minimalt par?', ['De skiljer sig bara i vokallängden.', 'De betyder samma sak.', 'De börjar med olika konsonanter.', 'De är svåra att stava.'],
     '– Den enda skillnaden är vokallängden, sa hon.', '「glas」と「glass」は{母音|ぼいん}の{長|なが}さだけが{違|ちが}うので、ミニマルペアです。'),
  tf('q4', 'detail', 'Efter en lång vokal skriver man ofta samma konsonant två gånger.', False,
     'Efter en kort vokal skriver man ofta samma konsonant två gånger, som s i glass.', '{同|おな}じ{子音|しいん}を{二|ふた}つ{続|つづ}けて{書|か}くのは、{長母音|ちょうぼいん}ではなく{短母音|たんぼいん}の{後|あと}です。'),
  ch('q5', 'detail', 'Vad övade gruppen på i slutet av lektionen?', ['En tungvrickare', 'Ett minimalt par', 'Att skriva glass', 'Att prata med chefen'],
     'I slutet av lektionen fick gruppen öva på en tungvrickare med många svåra konsonanter.', '{授業|じゅぎょう}の{最後|さいご}に、グループは{難|むずか}しい{子音|しいん}がたくさん{入|はい}った{早口言葉|はやくちことば}を{練習|れんしゅう}しました。')])
conv = ('Du pratar med en vän om uttal och missförstånd.',
 ['Har du varit med om ett missförstånd på grund av uttalet? Vad hände?', 'Vilka svenska ljud är svårast för dig?',
  'Vilka ord på japanska skiljer sig bara i ett långt eller kort ljud?', 'Kan du en tungvrickare på japanska? Hur låter den?'])
v4(47, 'vokallangd-och-missforstand', 'Vokallängd och missförstånd', '{母音|ぼいん}の{長|なが}さと{誤解|ごかい}',
   'Lär dig höra och förklara när ett ord låter fel och hur ett litet ljud kan ändra vad du säger.',
   '{言葉|ことば}の{発音|はつおん}がおかしいときにそれを{聞|き}き{分|わ}けて{説明|せつめい}し、{小|ちい}さな{音|おと}の{違|ちが}いで{意味|いみ}が{変|か}わることを{理解|りかい}できるようになります。',
   'B1', reading, conv, tags=['samtal', 'uttal'])
