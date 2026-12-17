import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.iftar.1', examples=[
 {'sv': 'Grannarna bjöd oss på iftar.', 'ja': '{近所|きんじょ}の{人|ひと}たちが、わたしたちをイフタールに{招|まね}いてくれました。'},
 {'sv': 'Moskén bjöd alla på iftar i det stora rummet.', 'ja': 'モスクは{大|おお}きな{部屋|へや}で{皆|みな}にイフタールをふるまいました。'}])

reading = ('Högtider under året', [
 'Den muslimska kalendern är en månkalender. En ny månad börjar när man ser nymånen. Därför kommer högtiderna ungefär elva dagar tidigare varje år. För att veta när månaderna börjar behövdes kunskap i astronomi, och redan på medeltiden studerade många muslimska vetenskapsmän himlen.',
 'Den viktigaste månaden är ramadan. Då fastar vuxna muslimer från en stund före soluppgången till solnedgången. Man äter och dricker ingenting på dagen. Barn, gamla och sjuka behöver inte fasta. När ramadan kommer på sommaren blir dagarna mycket långa i Sverige.',
 'När solen har gått ner är det dags för iftar. Leila och hennes familj börjar med en dadel och ett glas vatten, och sedan äter de tillsammans. I fönstret hänger de upp lyktor. Under ramadan är det också vanligt att ge pengar till välgörenhet.',
 'När ramadan är slut firar man eid al-fitr. Leila tar på sig sina finaste kläder, och familjen går till moskén. Sedan besöker de släkt och vänner. Barnen får presenter och pengar, och alla gratulerar varandra.',
 'Ungefär två månader senare är det dags för hajj. Leilas morfar Omar reser till Mecka tillsammans med mer än en och en halv miljon andra pilgrimer. Samtidigt firar muslimer i hela världen offerfesten. Många slaktar ett djur och delar köttet med släkt, vänner och fattiga.',
 ], [
 ch('q1', 'inference', 'Varför kommer de muslimska högtiderna tidigare varje år?', ['Kalendern följer månen', 'Kalendern följer solen', 'Man flyttar dem själv', 'Det är olika i olika länder'],
    'Den muslimska kalendern är en månkalender.',
    'イスラム{暦|れき}は{月|つき}の{満|み}ち{欠|か}けに{従|したが}う{暦|こよみ}なので、{祝日|しゅくじつ}は{毎年|まいとし}{約|やく}11{日|にち}{早|はや}くなります。'),
 ch('q2', 'detail', 'Vem behöver inte fasta under ramadan?', ['Barn, gamla och sjuka', 'Alla som bor i Sverige', 'Alla kvinnor', 'Ingen'],
    'Barn, gamla och sjuka behöver inte fasta.',
    '{子|こ}ども、お{年寄|としよ}り、{病気|びょうき}の{人|ひと}は{断食|だんじき}しなくてもかまいません。'),
 ch('q3', 'usage', 'Vad behövdes kunskap i astronomi till?', ['Att veta när månaderna börjar', 'Att laga mat', 'Att bygga moskéer', 'Att räkna pengar'],
    'För att veta när månaderna börjar behövdes kunskap i astronomi, och redan på medeltiden studerade många muslimska vetenskapsmän himlen.',
    '{月|つき}がいつ{始|はじ}まるかを{知|し}るために、{天文学|てんもんがく}の{知識|ちしき}が{必要|ひつよう}でした。'),
 tf('q4', 'detail', 'Eid al-fitr firas när ramadan är slut.', True,
    'När ramadan är slut firar man eid al-fitr.',
    'イード・アル＝フィトルは、ラマダンが{終|お}わったときに{祝|いわ}います。'),
 tf('q5', 'inference', 'Bara de som gör hajj firar offerfesten.', False,
    'Samtidigt firar muslimer i hela världen offerfesten.',
    '{犠牲祭|ぎせいさい}は、{世界中|せかいじゅう}のムスリムが{祝|いわ}います。'),
 ])
conv = ('Ni pratar om högtider och om att fasta.',
 ['Vilka högtider firar du under året?', 'Har du någon gång fastat eller låtit bli att äta något under en viss tid?',
  'Hur tror du att det är att fasta när dagarna är mycket långa?', 'Har du varit bjuden på iftar eller på en annan religiös fest?'])
fo(269, 'islamiska-hogtider', 'Islamiska högtider', 'イスラム{教|きょう}の{祝祭日|しゅくさいじつ}',
   'Lär dig berätta om ramadan, eid al-fitr, hajj och offerfesten.',
   'ラマダン、イード・アル＝フィトル、ハッジ、{犠牲祭|ぎせいさい}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['historia', 'religion', 'islam'],
   factSources=[
    ('Den islamiska kalendern är en månkalender med omkring 354 dagar. Månaderna börjar när nymånen syns, och högtiderna förskjuts därför cirka elva dagar per år.', 'Nationalencyklopedin, uppslagsordet islamisk tideräkning', 'aldrig'),
    ('Under ramadan, den nionde månaden, fastar vuxna friska muslimer från gryning till solnedgång. Barn, sjuka och gamla är undantagna. Enligt traditionen bröt Muhammed fastan med dadlar och vatten.', 'Nationalencyklopedin, uppslagsordet ramadan', 'aldrig'),
    ('Astronomin blomstrade i den islamiska världen under medeltiden, bland annat för att bestämma böneriktning, bönetider och månadernas början.', 'Nationalencyklopedin, uppslagsordet astronomi (historik)', 'aldrig'),
    ('Hajj äger rum i den tolfte månaden. Offerfesten (id al-adha) firas från den tionde dagen i samma månad till minne av Abrahams offer.', 'Nationalencyklopedin, uppslagsorden hajj och id al-adha', 'aldrig'),
    ('Omkring 1,7–1,8 miljoner pilgrimer har deltagit i hajj de senaste åren.', 'Saudiarabiens statistikmyndighet (GASTAT), hajjstatistik', 'årligen'),
    ('Leila och hennes familj är påhittade personer.', 'påhittad scen', 'aldrig')])
