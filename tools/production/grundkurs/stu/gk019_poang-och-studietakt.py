import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.studietakt.1',
 examples=[{'sv': 'Kursen har låg studietakt och passar dem som jobbar.', 'ja': 'その{科目|かもく}はゆっくりしたペースなので、{働|はたら}いている{人|ひと}に{向|む}いています。'},
           {'sv': 'Han valde en lägre studietakt, 50 procent, när han fick barn.', 'ja': '{子|こ}どもが{生|う}まれたとき、{彼|かれ}は50パーセントという{低|ひく}めの{学習|がくしゅう}ペースを{選|えら}びました。'}],
 explanation={'sv': 'Studietakten står ofta i procent: 100 procent betyder att man studerar på heltid, ungefär 40 timmar i veckan. Med 50 procent tar kursen dubbelt så lång tid. Studietakten är också viktig om man vill få pengar från staten för att studera.',
              'ja': '「studietakt」はよくパーセントで{示|しめ}されます。100パーセントは、{週|しゅう}およそ40{時間|じかん}のフルタイムで{学|まな}ぶことです。50パーセントなら、{科目|かもく}は{倍|ばい}の{時間|じかん}がかかります。{国|くに}から{学資援助|がくしえんじょ}を{受|う}けたいときにも、{履修|りしゅう}ペースは{大切|たいせつ}です。'})
fix('s.på-helfart.1', explanation={
 'sv': 'På helfart används nästan bara när man studerar. Man läser en kurs på helfart när man studerar ungefär 40 timmar i veckan. Den som läser hälften så mycket har halv studietakt. Om arbete säger man i stället på heltid.',
 'ja': '「på helfart（フルタイムで）」は、ほとんど{勉強|べんきょう}についてだけ{使|つか}います。{週|しゅう}に{約|やく}40{時間|じかん}{学|まな}ぶとき、その{科目|かもく}を「på helfart」で{履修|りしゅう}すると{言|い}います。その{半分|はんぶん}を{学|まな}ぶ{人|ひと}は、{半分|はんぶん}のペースで{学|まな}んでいることになります。{仕事|しごと}については「på heltid」と{言|い}います。'})
fix('s.upprop.2',
 defSv='En text där många människor tillsammans säger att något måste ändras eller ber andra att hjälpa till.',
 defJa='{大勢|おおぜい}の{人|ひと}が{一緒|いっしょ}に、{何|なに}かを{変|か}えなければならないと{訴|うった}えたり、{協力|きょうりょく}を{呼|よ}びかけたりする{文章|ぶんしょう}。',
 examples=[{'sv': 'Tusentals människor skrev under ett upprop mot det nya beslutet.', 'ja': '{何千人|なんぜんにん}もの{人|ひと}が{新|あたら}しい{決定|けってい}に{反対|はんたい}する{呼|よ}びかけに{署名|しょめい}しました。'},
           {'sv': 'Föreningen gick ut med ett upprop för att samla in pengar.', 'ja': 'その{団体|だんたい}はお{金|かね}を{集|あつ}めるために{呼|よ}びかけを{出|だ}しました。'}])
reading = ('Hur mycket och hur snabbt?', [
 'En kurs på ett svenskt universitet ger högskolepoäng. De visar hur mycket arbete kursen är. Den som studerar på heltid i en vecka får 1,5 högskolepoäng, och en hel termin ger 30. Högskolepoäng säger alltså inget om hur bra man har klarat kursen.',
 'Studietakten visar hur snabbt man läser. Den som läser på helfart studerar ungefär 40 timmar i veckan och har sällan tid att jobba. Den som läser på halvfart studerar hälften så mycket, och då tar en kurs dubbelt så lång tid. Många som jobbar eller har små barn väljer att läsa på halvfart.',
 'Innan kursen börjar måste man registrera sig, oftast på nätet. Då räknas man som student på kursen. Första dagen har läraren ofta upprop, alltså läser upp namnen för att se vilka som är där. På många kurser är uppropet obligatoriskt. Den som inte kommer kan förlora sin plats.',
 'Sedan får studenterna ett schema som visar när de ska ha lektioner. De får också veta vilken kurslitteratur de ska läsa. Böckerna kan kosta mycket, så många lånar dem i stället för att köpa dem.',
 'Vissa kurser i en utbildning måste alla läsa. Andra är valfria, och då får man själv välja vad man vill läsa. Kenji har valt en valfri kurs om film. – Det är roligt att få bestämma själv, säger han.'],
 [ch('q1', 'detail', 'Hur många högskolepoäng ger en hel termin på heltid?', ['30', '1,5', '40', '60'],
     'Den som studerar på heltid i en vecka får 1,5 högskolepoäng, och en hel termin ger 30.',
     'フルタイムで1{学期|がっき}{学|まな}ぶと30{単位|たんい}になります。'),
  tf('q2', 'detail', 'På halvfart tar en kurs dubbelt så lång tid.', True,
     'Den som läser på halvfart studerar hälften så mycket, och då tar en kurs dubbelt så lång tid.',
     'ハーフタイムでは{勉強|べんきょう}の{量|りょう}が{半分|はんぶん}なので、{倍|ばい}の{時間|じかん}がかかります。'),
  tf('q3', 'inference', 'Det är klokt att komma till uppropet första dagen.', True,
     'Den som inte kommer kan förlora sin plats.',
     '{点呼|てんこ}に{来|こ}ないと{席|せき}を{失|うしな}うことがあるので、{行|い}ったほうがいいです。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Kursen är inte … – du kan välja en annan.”', ['obligatorisk', 'valfri', 'snabb', 'ny'],
     'Andra är valfria, och då får man själv välja vad man vill läsa.',
     '{別|べつ}の{科目|かもく}を{選|えら}べるのは、その{科目|かもく}が{必修|ひっしゅう}（obligatorisk）ではないからです。'),
  ch('q5', 'usage', 'Vad händer när man registrerar sig på en kurs?', ['Man räknas som student på kursen', 'Man får kursens böcker', 'Man läser upp alla namn', 'Man får välja en annan kurs'],
     'Då räknas man som student på kursen.', '{登録|とうろく}すると、その{科目|かもく}の{学生|がくせい}として{数|かぞ}えられます。')])
conv = ('Ni pratar om hur man studerar på universitetet i Sverige och i Japan.',
 ['Skulle du hellre läsa på helfart eller på halvfart? Varför?', 'Finns det något som liknar högskolepoäng i Japan?',
  'Brukar du köpa eller låna kurslitteraturen?', 'Vilken valfri kurs skulle du vilja läsa?'])
gk(19, 'poang-och-studietakt', 'Poäng och studietakt', '{単位|たんい}と{履修|りしゅう}ペース',
   'Lär dig hur man mäter en kurs i Sverige, hur snabbt man kan studera och vad som händer när en kurs börjar.',
   'スウェーデンで{科目|かもく}の{大|おお}きさをどう{測|はか}るか、どのくらいのペースで{学|まな}べるか、そして{科目|かもく}が{始|はじ}まるときに{何|なに}があるかを{学|まな}びます。',
   'B1', reading, conv, tags=['utbildning', 'universitet'],
   factSources=[('Heltidsstudier i en vecka ger 1,5 högskolepoäng och en termin ger 30 högskolepoäng.', 'Högskoleförordningen (1993:100), 6 kap. 10 §; UHR, studera.nu', 'årligen')])
