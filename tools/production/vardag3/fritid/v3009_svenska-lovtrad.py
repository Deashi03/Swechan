import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.fälla.2', explanation={'sv': 'Fälla betyder här att ett djur eller ett träd tappar något som växer på det, på ett helt naturligt sätt. Älgar fäller sina horn varje år, hundar och katter fäller hår, och träden fäller sina löv på hösten. Ordet har också andra betydelser, till exempel att en domstol fäller någon för ett brott.',
    'ja': 'ここでの「fälla」は、{動物|どうぶつ}や{木|き}が、{生|は}えているものを{自然|しぜん}に{落|お}とすことです。ヘラジカは{毎年|まいとし}{角|つの}を{落|お}とし、イヌやネコは{毛|け}が{抜|ぬ}け、{木|き}は{秋|あき}に{葉|は}を{落|お}とします。この{言葉|ことば}には、{裁判所|さいばんしょ}が{人|ひと}を{有罪|ゆうざい}にするなど、ほかの{意味|いみ}もあります。'})
fix('s.ollon.2', defSv='Den runda delen längst ut på en mans könsorgan.')
fix('s.trädslag.1', defSv='En sorts träd, till exempel björk, ek eller lönn.',
    defJa='シラカバ、ナラ、カエデなどの{木|き}の{種類|しゅるい}。',
    examples=[{'sv': 'Det finns många olika trädslag i skogen.', 'ja': '{森|もり}にはいろいろな{樹種|じゅしゅ}があります。'}])
fix('s.blandskog.1', defSv='En skog där det växer både träd med barr, som granar, och lövträd.',
    defJa='トウヒのような{針葉|しんよう}のある{木|き}と{広葉樹|こうようじゅ}の{両方|りょうほう}が{生|は}えている{森|もり}。',
    examples=[{'sv': 'I blandskogen växer granar, björkar och ekar tillsammans.', 'ja': '{混交林|こんこうりん}には、トウヒとシラカバとナラがいっしょに{生|は}えています。'}])
fix('s.tallskog.1', defSv='En skog där det mest växer träd med långa, raka stammar och barr bara högt upp.',
    defJa='{長|なが}くまっすぐな{幹|みき}を{持|も}ち、{高|たか}い{所|ところ}にだけ{針葉|しんよう}がある{木|き}（マツ）がおもに{生|は}えている{森|もり}。')
reading = ('En promenad i skogen', [
 'Yuki bor i Uppsala. En söndag i september tar hennes granne Lars med henne ut i skogen. – Ungefär två tredjedelar av Sverige är skogsmark, säger Lars. Men skog är inte bara skog. Det finns många trädslag.',
 'Först går de genom en granskog. Där är det mörkt och fuktigt, och marken är mjuk. Sedan kommer de till en tallskog uppe på en höjd. Den är ljus och torr, och det är lätt att gå mellan träden.',
 'Längre ner vid sjön är det blandskog. Där växer granar, björkar, ekar och lönnar tillsammans. Björkarnas löv har börjat gulna, och lönnarna har fått röda höstfärger.',
 'Under en stor ek ligger massor av ollon. Yuki tar några i handen. – Det är ekens frukt, säger Lars. Många djur i skogen äter dem.',
 'I november går Yuki samma väg igen. Nu har björkarna och ekarna fällt sina löv, och blandskogen ser grå ut. Men granskogen är lika grön som förut. – Granarna är gröna hela året, tänker Yuki.',
 ], [
  ch('q1', 'detail', 'Hur stor del av Sverige är skogsmark enligt Lars?', ['Ungefär två tredjedelar', 'Ungefär hälften', 'Ungefär en tredjedel', 'Nästan allt'],
     '– Ungefär två tredjedelar av Sverige är skogsmark, säger Lars.', 'スウェーデンの{約|やく}3{分|ぶん}の2が{森林地|しんりんち}です。'),
  ch('q2', 'detail', 'Hur är det i granskogen?', ['Mörkt och fuktigt', 'Ljust och torrt', 'Varmt och soligt', 'Grått och kallt'],
     'Där är det mörkt och fuktigt, och marken är mjuk.', 'トウヒの{森|もり}は{暗|くら}くてじめじめしています。'),
  ch('q3', 'usage', 'Vad betyder det att det är blandskog vid sjön?', ['Det växer flera olika trädslag där', 'Det växer bara granar där', 'Det växer inga träd där', 'Skogen är helt ny'],
     'Där växer granar, björkar, ekar och lönnar tillsammans.', '{混交林|こんこうりん}には、いろいろな{種類|しゅるい}の{木|き}がいっしょに{生|は}えています。'),
  tf('q4', 'detail', 'Lönnarna har fått gula höstfärger.', False,
     'Björkarnas löv har börjat gulna, och lönnarna har fått röda höstfärger.', '{黄色|きいろ}くなっているのはシラカバで、カエデは{赤|あか}く{色|いろ}づいています。'),
  tf('q5', 'inference', 'Granskogen ser ungefär likadan ut i november som i september.', True,
     'Men granskogen är lika grön som förut.', 'トウヒは{一年中|いちねんじゅう}{緑|みどり}なので、11{月|がつ}もトウヒの{森|もり}は{前|まえ}と{同|おな}じように{緑|みどり}です。'),
 ])
conv = ('Ni pratar om skogar och träd där ni bor.',
 ['Finns det skog nära ditt hem? Vilka träd växer där?', 'Tycker du mest om granskog, tallskog eller blandskog? Varför?', 'Hur ser höstfärgerna ut i ditt hemland?', 'Finns det träd i Japan som också växer i Sverige?'])
v3(9, 'skogen-om-hosten', 'Skogen om hösten', '{秋|あき}の{森|もり}',
   'Lär dig tala om olika sorters skog i Sverige och beskriva hur träden och löven förändras på hösten.',
   'スウェーデンのいろいろな{森|もり}について{話|はな}し、{秋|あき}に{木|き}や{葉|は}がどう{変|か}わるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['natur', 'växter', 'träd'],
   factSources=[('Ungefär två tredjedelar av Sveriges landyta är skogsmark.', 'SLU Riksskogstaxeringen, Skogsdata', 'aldrig'),
                ('Gran och tall är Sveriges vanligaste trädslag; granskog är skuggig och fuktig, tallskog växer ofta på torr och mager mark.', 'Nationalencyklopedin, ”gran”, ”tall”', 'aldrig'),
                ('Ekollon äts av bland annat nötskrika, ekorre, rådjur och vildsvin.', 'Nationalencyklopedin, ”ek”', 'aldrig')])
