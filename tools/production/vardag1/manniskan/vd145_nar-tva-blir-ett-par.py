import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.stadigt-sällskap.1', explanation={
    'sv': 'Stadigt sällskap betyder en fast partner, någon man är tillsammans med på riktigt och länge. Man säger att man har stadigt sällskap. Uttrycket är lite gammaldags och används ofta av äldre personer, till exempel när mormor frågar om man har träffat någon. Stadig betyder här fast och säker.',
    'ja': '「stadigt sällskap」は、{本気|ほんき}で{長|なが}く{付|つ}き{合|あ}っている{決|き}まった{相手|あいて}のことです。「ha stadigt sällskap（{決|き}まった{恋人|こいびと}がいる）」のように{使|つか}います。{少|すこ}し{古風|こふう}な{表現|ひょうげん}で、たとえばおばあさんが{恋人|こいびと}ができたかどうか{聞|き}くときなど、{年配|ねんぱい}の{人|ひと}がよく{使|つか}います。ここでの「stadig」は「しっかりした、{安定|あんてい}した」という{意味|いみ}です。'})
fix('s.kärleksförklaring.1', examples=[
    {'sv': 'Hon blev mycket glad över hans kärleksförklaring.', 'ja': '{彼女|かのじょ}は{彼|かれ}の{愛|あい}の{告白|こくはく}をとても{喜|よろこ}びました。'},
    {'sv': 'Boken är en kärleksförklaring till Stockholm.', 'ja': 'その{本|ほん}はストックホルムへの{愛|あい}を{語|かた}ったものです。'}],
    explanation={
    'sv': 'En kärleksförklaring är när man säger, skriver eller visar att man älskar någon. Det kan vara ett enkelt jag älskar dig, ett brev eller något stort, som en sång inför många människor. Ordet används också bildligt om att visa kärlek till något, till exempel en bok som är en kärleksförklaring till Stockholm.',
    'ja': '「kärleksförklaring」は、{誰|だれ}かを{愛|あい}していると{言|い}ったり、{書|か}いたり、{示|しめ}したりすることです。シンプルな「jag älskar dig」でも、{手紙|てがみ}でも、{大勢|おおぜい}の{前|まえ}で{歌|うた}うような{大|おお}きなことでもかまいません。「ストックホルムへの{愛|あい}を{込|こ}めた{本|ほん}」のように、{物|もの}や{場所|ばしょ}への{愛|あい}を{示|しめ}すたとえとしても{使|つか}います。'})
reading = ('Anna och Kenji', [
 'Anna och Kenji träffades på en kurs i matlagning i höstas. De lagade mat bredvid varandra och började prata efter varje lektion. De blev tillsammans i mars.',
 'De första veckorna var de mycket nykära. De ville vara tillsammans hela tiden, och Kenji skickade meddelanden till Anna mitt i natten. Deras vänner skrattade åt dem. – Ni är som ett kärlekspar på film, sa Annas bror.',
 'Länge berättade de inte för någon på jobbet. Men i maj bestämde de sig och gick ut med det på nätet, med en bild från en promenad i parken. Under bilden skrev Kenji: ”Min flickvän och jag.” Många vänner skrev att de blev glada när de såg bilden.',
 'När Anna hälsade på sin mormor ville mormor veta allt. – Har du stadigt sällskap nu? frågade hon. Anna skrattade och berättade om Kenji. – Vi har varit tillsammans i tre månader, sa hon.',
 'På sommaren åkte de till Japan för att träffa Kenjis föräldrar. En kväll i Kyoto sa Kenji: – Jag älskar dig. Det var hans första kärleksförklaring, och Anna blev så glad att hon började gråta. Nu tror båda att deras förhållande kommer att hålla länge.'],
 [ch('q1', 'detail', 'När blev Anna och Kenji tillsammans?', ['I mars', 'I maj', 'På sommaren', 'I höstas'],
     'De blev tillsammans i mars.', '{二人|ふたり}は3{月|がつ}に{付|つ}き{合|あ}い{始|はじ}めました。'),
  tf('q2', 'detail', 'Anna och Kenji berättade direkt för alla på jobbet att de var ett par.', False,
     'Länge berättade de inte för någon på jobbet.', '{二人|ふたり}は{長|なが}い{間|あいだ}、{職場|しょくば}の{誰|だれ}にも{話|はな}しませんでした。'),
  ch('q3', 'usage', 'Mormor frågar om Anna har ”stadigt sällskap”. Vad vill hon veta?', ['Om Anna har en fast partner', 'Om Anna har många vänner', 'Om Anna har ett nytt jobb', 'Om Anna ska flytta'],
     '– Har du stadigt sällskap nu? frågade hon.', 'おばあさんは、アンナに{決|き}まった{恋人|こいびと}がいるかどうかを{知|し}りたいのです。'),
  ch('q4', 'inference', 'Hur känner sig Anna när Kenji säger ”jag älskar dig”?', ['Mycket glad', 'Arg', 'Rädd', 'Trött'],
     'Det var hans första kärleksförklaring, och Anna blev så glad att hon började gråta.', 'ケンジの{初|はじ}めての{愛|あい}の{告白|こくはく}で、アンナはうれしくて{泣|な}き{出|だ}しました。'),
  tf('q5', 'inference', 'Anna och Kenji tror inte att de kommer att vara ett par länge.', False,
     'Nu tror båda att deras förhållande kommer att hålla länge.', '{二人|ふたり}とも、この{関係|かんけい}は{長|なが}く{続|つづ}くと{思|おも}っています。')])
conv = ('Ni pratar om att träffa någon och bli ett par.',
 ['Var brukar människor träffa någon att bli tillsammans med i dag?', 'När tycker du att ett par ska gå ut med att de är tillsammans?',
  'Säger man ”jag älskar dig” lika ofta i Japan som i Sverige, tror du?', 'Vad frågar äldre släktingar om när de vill veta om ens kärleksliv?'])
vd(145, 'nar-tva-blir-ett-par', 'När två blir ett par', '{二人|ふたり}がカップルになるとき',
   'Lär dig berätta hur två personer blir kära och börjar vara tillsammans, och hur man berättar det för andra.',
   '{二人|ふたり}が{恋|こい}をして{付|つ}き{合|あ}い{始|はじ}める{様子|ようす}や、それをまわりの{人|ひと}に{伝|つた}えることについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['kärlek', 'relationer', 'par'])
