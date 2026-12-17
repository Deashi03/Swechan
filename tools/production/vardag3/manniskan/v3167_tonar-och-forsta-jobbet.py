import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.sätta-sig-upp-mot.1', synonyms=[{'senseId': 's.tonårsrevolt.1', 'relation': 'related'}], usageNote={
    'sv': 'Sätta sig upp mot är en handling: man vägrar öppet att göra som någon säger. Att vara sur eller tjura är svagare, för då visar man bara att man inte är nöjd.',
    'ja': '「sätta sig upp mot」は{行動|こうどう}で、{言|い}われたとおりにすることをはっきり{拒|こば}みます。「vara sur」や「tjura」はもっと{弱|よわ}く、{不満|ふまん}を{態度|たいど}で{見|み}せるだけです。'})
fix('s.vara-ihop.1', examples=[{'sv': 'Elsa och Albin har varit ihop sedan i somras.', 'ja': 'エルサとアルビンは{去年|きょねん}の{夏|なつ}から{付|つ}き{合|あ}っています。'}])
fix('s.gå-bredvid.1', examples=[
    {'sv': 'Simon går bredvid en kollega de första två veckorna.', 'ja': 'シモンは{最初|さいしょ}の2{週間|しゅうかん}、{同僚|どうりょう}について{仕事|しごと}を{覚|おぼ}えます。'},
    {'sv': 'Hon gick bredvid en äldre kollega i en månad.', 'ja': '{彼女|かのじょ}は1か{月|げつ}、{年上|としうえ}の{同僚|どうりょう}について{回|まわ}りました。'}])
reading = ('Ett mejl från Lena', [
 'Hej Eva! Tack för ditt mejl. Här hemma händer mycket just nu, så jag berättar lite om barnen.',
 'Maja är femton och mitt i tonåren. Hon har humörsvängningar och kan vara glad ena stunden och arg nästa. På morgonen är hon ofta lättretlig. Hon har också mens, och då har hon ont i magen och vill bara ligga i sängen.',
 'Hon brukar sätta sig upp mot reglerna hemma och vill bestämma själv. Hon har varit ihop med en kille i två månader. I lördags såg jag dem hångla i parken, men jag sa ingenting!',
 'Elsa har fått sitt första jobb, på ett sjukhus i Uppsala. Hon pendlar dit med tåg varje dag. De första veckorna ska hon gå bredvid en kollega som har jobbat där i tjugo år. Kollegan lär upp henne och svarar på alla frågor.',
 'I fredags var Elsa på sin första afterwork. Hela avdelningen åt pizza tillsammans efter jobbet, och hon kom hem glad. Hon säger att hon trivs med kollegorna.',
 'Hur har ni det? Hälsa Per! Kram, Lena',
 ], [
  ch('q1', 'detail', 'Hur är Maja ofta på morgonen?', ['Lättretlig', 'Glad och pratsam', 'Hungrig', 'Pigg'],
     'På morgonen är hon ofta lättretlig.', '{朝|あさ}はよく{怒|おこ}りっぽくなります。'),
  tf('q2', 'detail', 'Lena pratade med Maja om killen i parken.', False,
     'I lördags såg jag dem hångla i parken, men jag sa ingenting!', 'レーナは{何|なに}も{言|い}いませんでした。'),
  ch('q3', 'usage', 'Vad betyder det att Elsa går bredvid en kollega?', ['Hon följer med kollegan för att lära sig jobbet.', 'Hon promenerar med kollegan efter jobbet.', 'Hon gör kollegans jobb.', 'Hon sitter bredvid kollegan på tåget.'],
     'De första veckorna ska hon gå bredvid en kollega som har jobbat där i tjugo år.', '「gå bredvid」は、{仕事|しごと}を{覚|おぼ}えるために{先輩|せんぱい}について{回|まわ}ることです。'),
  ch('q4', 'detail', 'Hur tar sig Elsa till jobbet?', ['Hon pendlar med tåg.', 'Hon cyklar.', 'Hon går.', 'Hon kör bil.'],
     'Hon pendlar dit med tåg varje dag.', '{毎日|まいにち}{電車|でんしゃ}で{通勤|つうきん}しています。'),
  tf('q5', 'inference', 'Elsa har en bra start på sitt nya jobb.', True,
     'Hon säger att hon trivs med kollegorna.', '{同僚|どうりょう}と{楽|たの}しく{過|す}ごしているので、{新|あたら}しい{仕事|しごと}はうまく{始|はじ}まったと{言|い}えます。'),
 ])
conv = ('Ni pratar om tonåren och om att börja sitt första jobb.',
 ['Hur var du när du var tonåring?', 'Satte du dig upp mot dina föräldrar ibland? Hur?', 'Hur var din första dag på ett nytt jobb?', 'Har man afterwork i Japan? Hur är det?'])
v3(167, 'tonar-och-forsta-jobbet', 'Tonår och första jobbet', '{十代|じゅうだい}と{初|はじ}めての{仕事|しごと}',
   'Lär dig prata om hur tonåringar mår och beter sig, och berätta hur de första veckorna på ett nytt jobb kan se ut.',
   '{十代|じゅうだい}の{若者|わかもの}の{気持|きも}ちや{行動|こうどう}について{話|はな}し、{新|あたら}しい{仕事|しごと}の{最初|さいしょ}の{数週間|すうしゅうかん}がどんなものかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['tonår', 'arbete', 'vuxenliv'])
