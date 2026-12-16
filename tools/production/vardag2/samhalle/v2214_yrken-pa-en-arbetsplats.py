import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.undersköterska.1', usageNote={'sv': 'En undersköterska har en längre utbildning än många andra som hjälper till i vården. Arbetet handlar mycket om att hjälpa människor med det som kroppen behöver.',
                                     'ja': '「undersköterska」は、{介護|かいご}や{医療|いりょう}の{手伝|てつだ}いをするほかの{多|おお}くの{人|ひと}より{長|なが}い{教育|きょういく}を{受|う}けています。{仕事|しごと}の{多|おお}くは、{体|からだ}に{必要|ひつよう}なことの{手助|てだす}けです。'},
    synonyms=[{'senseId': 's.vårdbiträde.1', 'relation': 'related'}, {'senseId': 's.omvårdnad.1', 'relation': 'related'}])

reading = ('Vem gör vad på företaget?', [
 'Ett företag i Linköping gör delar till tåg. Där finns nästan tvåhundra anställda med många olika yrken. Varje morgon klockan sex börjar arbetarna i fabriken.',
 'Karin är mellanchef. Hon leder hela fabriken och har femtio arbetare under sig, men hon har också en egen chef över sig. Det är inte alltid lätt. – Jag måste lyssna både uppåt och nedåt, säger hon.',
 'På kontoret arbetar ingenjörer och ekonomer. Ingenjörerna ritar nya delar, och ekonomerna håller koll på pengarna. Det finns också några som tar hand om personal och lön.',
 'I lagret tar lagerarbetarna emot och skickar varor. På kvällen kommer lokalvårdarna och städar. Företaget har också en undersköterska som hjälper personalen när någon har ont.',
 'Företaget har svårt att hitta personer med rätt utbildning. Många som arbetar där i dag ska snart gå i pension. Nu söker företaget en person till en ny befattning som chef för lagret. – Yrkestiteln är inte det viktigaste, säger Karin. Det viktigaste är att man vill lära sig.',
 ], [
  ch('q1', 'detail', 'När börjar arbetarna i fabriken?', ['Klockan sex på morgonen', 'Klockan åtta på morgonen', 'På kvällen', 'Mitt på dagen'],
     'Varje morgon klockan sex börjar arbetarna i fabriken.', '{工場|こうじょう}の{作業員|さぎょういん}たちは{毎朝|まいあさ}6{時|じ}に{仕事|しごと}を{始|はじ}めます。'),
  ch('q2', 'usage', 'Varför säger man att Karin är mellanchef?', ['Hon har anställda under sig och en chef över sig.', 'Hon arbetar mitt i fabriken.', 'Hon arbetar bara halva dagen.', 'Hon är chef för hela företaget.'],
     'Hon leder hela fabriken och har femtio arbetare under sig, men hon har också en egen chef över sig.', 'カリンは{部下|ぶか}を{持|も}っていますが、{自分|じぶん}にも{上司|じょうし}がいるので、{中間管理職|ちゅうかんかんりしょく}です。'),
  ch('q3', 'detail', 'Vad gör ekonomerna?', ['De håller koll på pengarna.', 'De ritar nya delar.', 'De städar kontoret.', 'De packar varor.'],
     'Ingenjörerna ritar nya delar, och ekonomerna håller koll på pengarna.', '{経理|けいり}の{専門家|せんもんか}たちはお{金|かね}の{管理|かんり}をしています。'),
  tf('q4', 'detail', 'Lokalvårdarna kommer på morgonen klockan sex.', False,
     'På kvällen kommer lokalvårdarna och städar.', '{清掃員|せいそういん}は{夜|よる}に{来|き}て{掃除|そうじ}します。'),
  tf('q5', 'inference', 'Karin tycker att viljan att lära sig är viktigare än yrkestiteln.', True,
     'Det viktigaste är att man vill lära sig.', 'カリンは、{職名|しょくめい}よりも{学|まな}ぶ{意欲|いよく}のほうが{大切|たいせつ}だと{考|かんが}えています。'),
 ])
conv = ('Ni pratar om yrken och om vem som gör vad på en arbetsplats.',
 ['Vilken yrkestitel har du, eller vilken skulle du vilja ha?', 'Vilka yrken är vanliga i din familj?',
  'Skulle du vilja vara mellanchef? Varför eller varför inte?', 'Vilka yrken tror du att det kommer att behövas fler av i framtiden?'])
v2(214, 'yrken-pa-en-arbetsplats', 'Yrken på en arbetsplats', '{職場|しょくば}のいろいろな{職業|しょくぎょう}',
   'Lär dig berätta vilka yrken och befattningar som finns på en arbetsplats och vad de olika personerna gör.',
   '{職場|しょくば}にどんな{職業|しょくぎょう}や{職位|しょくい}があり、それぞれの{人|ひと}が{何|なに}をしているかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['arbete', 'yrken'])
