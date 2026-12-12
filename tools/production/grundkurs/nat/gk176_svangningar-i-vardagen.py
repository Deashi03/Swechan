import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.gunga.1', defSv='En sits som hänger i två rep, där man sitter och åker fram och tillbaka.',
    defJa='{二本|にほん}のロープでつり{下|さ}げられた{座席|ざせき}で、{座|すわ}って{前後|ぜんご}にゆれて{遊|あそ}ぶもの。')
fix('s.vibration.1', examples=[{'sv': 'Vägarbetaren känner vibrationerna från maskinen i armarna.', 'ja': '{道路|どうろ}{工事|こうじ}の{作業員|さぎょういん}は、{機械|きかい}の{振動|しんどう}を{腕|うで}に{感|かん}じます。'}])
fix('s.svaja.1', explanation={
    'sv': 'Svaja används om höga eller långa saker som rör sig fram och tillbaka, till exempel träd, broar och höga hus i stark vind. Också en person som är mycket trött eller sjuk kan svaja när hen står.',
    'ja': '「svaja」は、{木|き}、{橋|はし}、{高|たか}い{建物|たてもの}など、{高|たか}いものや{長|なが}いものが{強|つよ}い{風|かぜ}で{左右|さゆう}に{揺|ゆ}れるときに{使|つか}います。とても{疲|つか}れた{人|ひと}や{具合|ぐあい}の{悪|わる}い{人|ひと}が、{立|た}ったままふらふらするようすにも{使|つか}えます。'})
fix('s.dämpning.1', explanation={
    'sv': 'Dämpning betyder att utslaget i en svängning blir mindre för varje gång, tills rörelsen slutar. Utan dämpning skulle en gunga aldrig sluta svänga. Ibland vill man ha mycket dämpning, till exempel i en bil, så att den inte gungar efter varje grop i vägen.',
    'ja': '「dämpning」は、{振動|しんどう}の{振|ふ}れが{一回|いっかい}ごとに{小|ちい}さくなり、やがて{止|と}まることです。{減衰|げんすい}がなければ、ブランコはいつまでも{揺|ゆ}れ{続|つづ}けるでしょう。{車|くるま}のように、でこぼこのたびに{揺|ゆ}れないよう、わざと{強|つよ}い{減衰|げんすい}をつけることもあります。'})
reading = ('Allt som svänger', [
 'Allt som går fram och tillbaka kring samma läge gör svängningar. En gunga på lekplatsen svänger långsamt. Höga träd svajar i vinden, och en pudding på ett fat dallrar. En pappa som vaggar sitt barn gör också lugna svängningar med armarna.',
 'Snabba och små svängningar kallas vibrationer. En mobil kan vibrera när någon ringer. När man fryser, darrar kroppen. Musklerna gör då många små rörelser, och det ger värme.',
 'På fysiklektionen hänger läraren Sara upp en pendel. Eleverna ska mäta periodtiden, alltså hur lång tid en hel svängning fram och tillbaka tar. Yuki räknar tio svängningar. Det tar tjugo sekunder, så periodtiden är två sekunder.',
 '– Frekvensen säger hur många svängningar det blir på en sekund, förklarar Sara. Här blir frekvensen en halv svängning per sekund. Ju kortare periodtid, desto högre frekvens.',
 'Efter en stund blir pendelns svängningar mindre. Det kallas dämpning: lite av energin blir hela tiden till värme. Men periodtiden är nästan densamma hela tiden.'],
 [ch('q1', 'detail', 'Hur lång är pendelns periodtid?', ['Två sekunder', 'Tjugo sekunder', 'En halv sekund', 'Tio sekunder'],
     'Det tar tjugo sekunder, så periodtiden är två sekunder.', '10{回|かい}の{振動|しんどう}に20{秒|びょう}かかるので、{周期|しゅうき}は2{秒|びょう}です。'),
  ch('q2', 'usage', 'Vilket ord passar? ”Puddingen … när hon ställde ner fatet.”', ['dallrade', 'vaggade', 'svajade', 'gungade'],
     'Höga träd svajar i vinden, och en pudding på ett fat dallrar.', 'プリンのようにやわらかいものが{小|ちい}さく{速|はや}く{揺|ゆ}れるときは「dallra」を{使|つか}います。'),
  tf('q3', 'detail', 'Kroppen darrar när man fryser.', True,
     'När man fryser, darrar kroppen.', '{寒|さむ}いとき、{体|からだ}は{震|ふる}えます。'),
  tf('q4', 'inference', 'En pendel med kort periodtid har låg frekvens.', False,
     'Ju kortare periodtid, desto högre frekvens.', '{周期|しゅうき}が{短|みじか}いほど、{振動数|しんどうすう}は{高|たか}くなります。'),
  ch('q5', 'inference', 'Varför blir pendelns svängningar mindre?', ['En del av energin blir till värme', 'Periodtiden blir längre', 'Frekvensen blir högre', 'Sara stoppar pendeln'],
     'Det kallas dämpning: lite av energin blir hela tiden till värme.', 'エネルギーの{一部|いちぶ}が{熱|ねつ}になるので、{振動|しんどう}は{小|ちい}さくなります（{減衰|げんすい}）。')])
conv = ('Ni pratar om saker som svänger och vibrerar i vardagen.',
 ['Vilka saker hemma hos dig vibrerar eller svänger?', 'Hur brukar man vagga eller lugna ett litet barn i ditt land?',
  'Har du varit på en hög bro eller i ett högt hus som svajade i vinden?', 'Hur skulle du mäta periodtiden för en gunga?'])
facts = [
 ('Frekvens = antalet svängningar per sekund (enheten hertz); periodtiden T är tiden för en hel svängning, och f = 1/T.', 'Nationalencyklopedin, uppslagen ”frekvens” och ”period”', 'aldrig'),
 ('När man fryser gör musklerna små, snabba sammandragningar (huttring) som ger värme.', '1177 Vårdguiden; Nationalencyklopedin, uppslaget ”frysning”', 'aldrig'),
 {'text': 'En svängning dämpas eftersom friktion och luftmotstånd hela tiden gör om en del av rörelseenergin till värme.', 'source': 'Nationalencyklopedin, uppslaget ”dämpning”', 'checked': '2026-12-02', 'recheck': 'aldrig'},
]
gk(176, 'svangningar-i-vardagen', 'Svängningar i vardagen', '{身近|みぢか}な{振動|しんどう}',
   'Lär dig beskriva olika sorters svängningar och vibrationer, och hur man mäter periodtid och frekvens.',
   'いろいろな{揺|ゆ}れや{振動|しんどう}を{言葉|ことば}で{表|あらわ}し、{周期|しゅうき}と{振動数|しんどうすう}をどう{測|はか}るかを{学|まな}びます。',
   'B2', reading, conv, tags=['fysik', 'vågor', 'svängningar'], factSources=facts)
