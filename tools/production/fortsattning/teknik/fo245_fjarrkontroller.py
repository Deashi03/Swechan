import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.knappsats.1', defSv='En grupp knappar med siffror, till exempel på en fjärrkontroll, en telefon eller ett lås vid en port.',
 defJa='リモコン、{電話|でんわ}、{入|い}り{口|ぐち}の{錠|じょう}などについている、{数字|すうじ}のボタンの{集|あつ}まり。')
fix('s.rikta.1', examples=[{'sv': 'Hon riktar kameran mot månen.', 'ja': '{彼女|かのじょ}はカメラを{月|つき}に{向|む}けます。'}])
reading = ('Att styra på avstånd', [
 'I många vardagsrum ligger det flera fjärrkontroller på bordet: en till tv:n, en till tv-boxen och en till högtalarna. Med fjärrkontrollen kan man byta kanal, göra ljudet starkare med volymknappen eller skriva in siffror på knappsatsen. Den som zappar mellan kanalerna trycker på samma knapp om och om igen.',
 'Många vanliga fjärrkontroller skickar ljus till apparaten, ett ljus som ögat inte kan se. Därför måste man rikta fjärrkontrollen mot tv:n, och det får inte stå något i vägen. Om det inte fungerar, kan det bero på att batterierna är slut.',
 'En universalfjärrkontroll kan styra flera apparater, så att man bara behöver en fjärrkontroll i stället för tre. Man måste först ställa in den, så att den vet vilka apparater som finns i rummet.',
 'En smart-tv är kopplad till internet. Man kan använda appar, se filmer från nätet och ofta styra tv:n med mobilen. Då behöver man först parkoppla mobilen med tv:n, alltså koppla ihop dem trådlöst.',
 'Radiosignaler fungerar på ett annat sätt än ljus. En radiostyrd bil eller båt kan man styra även om det finns något mellan kontrollen och leksaken, eftersom signalerna går genom många hinder.'],
 [ch('q1', 'detail', 'Varför måste man rikta en vanlig fjärrkontroll mot tv:n?', ['Den skickar ljus som inte går genom saker', 'Den behöver internet', 'Den har ingen knappsats', 'Den är radiostyrd'],
     'Därför måste man rikta fjärrkontrollen mot tv:n, och det får inte stå något i vägen.', '{光|ひかり}を{使|つか}うので、テレビに{向|む}けなければならず、{間|あいだ}に{物|もの}があってはいけません。'),
  tf('q2', 'detail', 'En universalfjärrkontroll kan bara styra en apparat.', False,
     'En universalfjärrkontroll kan styra flera apparater, så att man bara behöver en fjärrkontroll i stället för tre.', '{万能|ばんのう}リモコンはいくつもの{機器|きき}を{操作|そうさ}できます。'),
  ch('q3', 'usage', 'Vad gör man med volymknappen?', ['Gör ljudet starkare eller svagare', 'Byter kanal', 'Skriver in siffror', 'Parkopplar mobilen'],
     'Med fjärrkontrollen kan man byta kanal, göra ljudet starkare med volymknappen eller skriva in siffror på knappsatsen.', '{音量|おんりょう}ボタンで{音|おと}を{大|おお}きくしたり{小|ちい}さくしたりします。'),
  tf('q4', 'inference', 'Man måste parkoppla mobilen med en smart-tv innan man kan styra tv:n med mobilen.', True,
     'Då behöver man först parkoppla mobilen med tv:n, alltså koppla ihop dem trådlöst.', 'スマートフォンでテレビを{操作|そうさ}するには、{先|さき}にペアリングが{必要|ひつよう}です。'),
  ch('q5', 'inference', 'Varför fungerar en radiostyrd bil även bakom ett hinder?', ['Radiosignalerna går genom många hinder', 'Bilen har en smart-tv', 'Kontrollen skickar ljus', 'Bilen har en knappsats'],
     'En radiostyrd bil eller båt kan man styra även om det finns något mellan kontrollen och leksaken, eftersom signalerna går genom många hinder.', '{電波|でんぱ}は{多|おお}くの{障害物|しょうがいぶつ}を{通|とお}り{抜|ぬ}けるからです。')])
conv = ('Ni pratar om tv, fjärrkontroller och apparater som man styr på avstånd.',
 ['Hur många fjärrkontroller har du hemma?', 'Brukar du zappa, eller vet du redan vad du vill titta på?',
  'Vad gör du när fjärrkontrollen inte fungerar?', 'Har du lekt med en radiostyrd bil eller båt?'])
fo(245, 'fjarrkontroller', 'Fjärrkontroller', 'リモコン',
   'Lär dig beskriva hur man styr tv och andra apparater på avstånd, och förklara varför en fjärrkontroll ibland inte fungerar.',
   'テレビやほかの{機器|きき}を{離|はな}れたところからどう{操作|そうさ}するかを{説明|せつめい}し、リモコンが{動|うご}かないことがある{理由|りゆう}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['teknik', 'vardag'])
