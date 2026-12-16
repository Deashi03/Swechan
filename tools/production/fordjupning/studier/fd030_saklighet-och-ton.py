import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *

fix('s.civiliserad.1', defSv='Om en diskussion eller om hur någon gör: lugnt och artigt, så att alla visar respekt för varandra.')
fix('s.polemisk.1', explanation={
    'sv': 'En polemisk text kritiserar en åsikt eller en person hårt, med skarpa argument och ofta med ironi. Den vill provocera fram en reaktion. En polemisk text kan ändå vara saklig.',
    'ja': '「polemisk」な{文章|ぶんしょう}は、{鋭|するど}い{論拠|ろんきょ}と、よく{皮肉|ひにく}を{使|つか}って、ある{意見|いけん}や{人|ひと}を{厳|きび}しく{批判|ひはん}します。{反応|はんのう}を{引|ひ}き{出|だ}そうとするのです。それでも、{論争的|ろんそうてき}な{文章|ぶんしょう}が{事実|じじつ}に{基|もと}づいていることもあります。'})
fix('s.pajkastning.1', explanation={
    'sv': 'Ordet kommer från gamla roliga filmer där man kastar pajer i ansiktet på varandra. I en debatt betyder pajkastning att båda sidor kritiserar varandra som personer, så att ingen längre talar om sakfrågorna. Ordet är vardagligt och negativt.',
    'ja': 'この{言葉|ことば}は、お{互|たが}いの{顔|かお}にパイを{投|な}げ{合|あ}う{昔|むかし}のコメディー{映画|えいが}から{来|き}ています。{討論|とうろん}では、{両方|りょうほう}の{側|がわ}が{相手|あいて}の{人柄|ひとがら}を{攻撃|こうげき}し{合|あ}い、{誰|だれ}も{本題|ほんだい}について{話|はな}さなくなることを{言|い}います。くだけた、{否定的|ひていてき}な{言葉|ことば}です。'})

reading = ('Mötet om vägen', [
 'Kommunen vill bygga en ny väg genom skogen vid byn, och debatten har blivit hätsk. På ett öppet möte i skolan är tonläget högt redan från början.',
 'En man ropar glåpord till politikerna, och en kvinna säger att alla politiker är lata. Det är elaka ord om personer, inte argument. Lina, som leder mötet, ber alla att hålla sig till saken. – Vi kan tycka olika och ändå ha en civiliserad diskussion, säger hon.',
 'En ung man har skrivit en polemisk text i lokaltidningen. Där står det att alla som är emot vägen bara tänker på sig själva. – Nu generaliserar du, säger en äldre kvinna. Hennes röst är lugn och sansad, och hon är inte nedlåtande mot honom.',
 'Politikern Anders försöker vara saklig. Han visar siffror om trafiken och om vad vägen kostar. Men han skärper tonen när någon säger att han har fått pengar av företaget som ska bygga vägen: – Det där är osakligt och inte sant! Den unge mannen ropar att Anders inte vågar ta debatten. Den äldre kvinnan ger svar på tal direkt: – Han står ju här och svarar på frågor hela kvällen!',
 'Lina, som leder mötet, får sista ordet. Efter mötet tycker hon att det blev bättre mot slutet. – Vi behöver mer saklighet och mindre pajkastning, säger hon. En nyanserad diskussion är bra för alla, vad man än tycker.',
 ], [
  ch('q1', 'detail', 'Vad vill kommunen bygga?', ['En ny väg', 'En ny skola', 'En fabrik', 'Ett badhus'],
     'Kommunen vill bygga en ny väg genom skogen vid byn, och debatten har blivit hätsk.', '{森|もり}を{通|とお}る{新|あたら}しい{道路|どうろ}です。'),
  ch('q2', 'usage', 'Varför ber Lina alla att hålla sig till saken?', ['Många talar illa om personer i stället för att ge argument', 'Mötet är för långt', 'Ingen vill säga något', 'Politikerna kommer för sent'],
     'Det är elaka ord om personer, inte argument.', '{人|ひと}を{攻撃|こうげき}していて、{論拠|ろんきょ}を{示|しめ}していないからです。'),
  ch('q3', 'detail', 'Varför skärper Anders tonen?', ['Någon säger att han har fått pengar av företaget', 'Någon ropar att han är lat', 'Lina avbryter honom', 'Ingen tror på hans siffror'],
     'Men han skärper tonen när någon säger att han har fått pengar av företaget som ska bygga vägen: – Det där är osakligt och inte sant!', '{会社|かいしゃ}からお{金|かね}をもらったと{言|い}われたからです。'),
  tf('q4', 'detail', 'Den äldre kvinnan är nedlåtande mot den unge mannen.', False,
     'Hennes röst är lugn och sansad, och hon är inte nedlåtande mot honom.', '{彼女|かのじょ}は{見下|みくだ}すような{態度|たいど}をとっていません。'),
  tf('q5', 'inference', 'Den äldre kvinnan tycker att Anders vågar svara på svåra frågor.', True,
     '– Han står ju här och svarar på frågor hela kvällen!', '{年配|ねんぱい}の{女性|じょせい}は、アンデシュが{一晩中|ひとばんじゅう}そこで{質問|しつもん}に{答|こた}えていると{言|い}って、{彼|かれ}をかばっています。'),
 ])
conv = ('Ni pratar om tonen i debatter och diskussioner.',
 ['Är det svårt att vara saklig när man diskuterar något som man bryr sig mycket om?', 'Vad gör du om någon kommer med personangrepp i en diskussion?', 'Tycker du att tonen i samhällsdebatten har blivit hårdare?', 'Hur kan man säga emot någon utan att vara nedlåtande?'])
fd(30, 'saklighet-och-ton', 'Saklighet och ton', '{客観性|きゃっかんせい}と{口調|くちょう}',
   'Lär dig beskriva tonen i en diskussion och skilja sakliga argument från elaka ord om personer.',
   '{議論|ぎろん}の{口調|くちょう}を{説明|せつめい}し、{事実|じじつ}に{基|もと}づく{主張|しゅちょう}と{人|ひと}への{悪口|わるくち}を{区別|くべつ}できるようになります。',
   'C1', reading, conv, tags=['debatt', 'samtalston', 'åsikter'])
