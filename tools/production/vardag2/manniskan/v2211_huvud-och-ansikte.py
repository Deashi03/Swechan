import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.hjässa.1', explanation={'sv': 'Hjässan är toppen av huvudet, alltså den del som är högst upp. Ordet används mest när man pratar om hår, till exempel när någon börjar tappa håret på hjässan, eller om solen: man kan bränna sig på hjässan. Det är ett ganska ovanligt ord i vardagen; man säger ofta bara högst upp på huvudet.',
 'ja': '「hjässa」は{頭|あたま}のてっぺん、つまりいちばん{上|うえ}の{部分|ぶぶん}です。おもに{髪|かみ}の{話|はなし}、{例|たと}えば{頭頂部|とうちょうぶ}の{髪|かみ}が{薄|うす}くなってきたときや、{日差|ひざ}しで{頭|あたま}のてっぺんが{日焼|ひや}けしたときなどに{使|つか}います。ふだんはあまり{使|つか}わず、「högst upp på huvudet（{頭|あたま}のいちばん{上|うえ}）」とよく{言|い}います。'})
fix('s.haka.1', examples=[{'sv': 'Hon lade hakan i handen och tänkte.', 'ja': '{彼女|かのじょ}はあごを{手|て}にのせて{考|かんが}えました。'}])
fix('s.käke.1', defSv='Benet i munnen som tänderna sitter i och som rör sig när man äter.', defJa='{歯|は}が{生|は}えていて、{食|た}べるときに{動|うご}く{口|くち}の{骨|ほね}。')

reading = ('Vem är det på bilden?', [
 'Aiko och Erik tittar på ett gammalt foto av Eriks morfar. Fotot är från 1960-talet, och morfar är fyrtio år på bilden. Det hänger i hallen hos Eriks mamma.',
 '– Han ser ut som du, säger Aiko. Samma näsrygg och samma haka.',
 '– Men han hade inget hår på hjässan, säger Erik och skrattar. Bara lite grått hår vid tinningarna och i nacken.',
 'Aiko tittar noga. Morfar har stora ögonbryn och långa ögonfransar. Hans ögonlock är lite tunga. När han ler blir ögonen små, precis som Eriks.',
 '– Han hade ett märke på bakhuvudet, säger Erik. Han slog huvudet i en dörr när han var barn. Märket hade han kvar hela livet. Och han hade ofta ont i käken, för han bet ihop tänderna när han sov.',
 'På bilden ler morfar stort. – Han ser glad ut, säger Aiko. Erik nickar. – Det var han alltid. Aiko vill ha en kopia av fotot hemma, så att Mia och Leo också kan se sin gammelmorfar.'],
 [ch('q1', 'detail', 'Vem är det på fotot?', ['Eriks morfar', 'Eriks pappa', 'Aikos morfar', 'Erik'],
     'Aiko och Erik tittar på ett gammalt foto av Eriks morfar. Fotot är från 1960-talet, och morfar är fyrtio år på bilden. Det hänger i hallen hos Eriks mamma.', 'エリックの{母方|ははかた}のおじいさんです。'),
  ch('q2', 'detail', 'Vad har Erik gemensamt med morfar enligt Aiko?', ['Näsryggen och hakan', 'Håret på hjässan', 'Märket på bakhuvudet', 'De gråa tinningarna'],
     'Samma näsrygg och samma haka.', '{鼻筋|はなすじ}とあごが{同|おな}じです。'),
  tf('q3', 'usage', 'Morfar hade mycket hår högst upp på huvudet.', False,
     '– Men han hade inget hår på hjässan, säger Erik och skrattar.', '「hjässa」は{頭|あたま}のてっぺんのことで、おじいさんはそこに{髪|かみ}がありませんでした。'),
  ch('q4', 'detail', 'Var hade morfar ett märke?', ['På bakhuvudet', 'På hakan', 'Vid tinningen', 'På näsan'],
     '– Han hade ett märke på bakhuvudet, säger Erik.', '{後頭部|こうとうぶ}に{跡|あと}がありました。'),
  tf('q5', 'inference', 'Morfar var en glad människa.', True,
     'Erik nickar. – Det var han alltid.', 'エリックは、おじいさんはいつも{明|あか}るい{人|ひと}だったと{言|い}っています。'),
 ])
conv = ('Ni pratar om huvudet och ansiktet och om vem man liknar.',
 ['Vem i din familj liknar du mest? På vilket sätt?', 'Har du någon gång slagit bakhuvudet i något?',
  'Vad gör du när du har ont i nacken?', 'Vilken del av ansiktet tittar du först på hos en ny människa?'])
v2(211, 'huvudet-och-ansiktet', 'Huvud och ansikte', '{頭|あたま}と{顔|かお}',
   'Lär dig namnen på delarna av huvudet och ansiktet och beskriva hur någon ser ut, till exempel på ett gammalt foto.',
   '{頭|あたま}と{顔|かお}の{部分|ぶぶん}の{名前|なまえ}を{覚|おぼ}え、{古|ふる}い{写真|しゃしん}の{人|ひと}などがどんな{顔|かお}かを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['kroppen', 'utseende', 'familj'])
