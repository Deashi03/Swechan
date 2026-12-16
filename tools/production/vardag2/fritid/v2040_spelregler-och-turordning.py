import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.turordning.1', defSv='Den ordning som bestämmer vem som ska sägas upp först när ett företag inte har arbete till alla.',
    defJa='{会社|かいしゃ}に{全員分|ぜんいんぶん}の{仕事|しごと}がないとき、{誰|だれ}から{先|さき}に{解雇|かいこ}されるかを{決|き}める{順番|じゅんばん}。')
fix('s.drag.1', explanation={'sv': 'Varje gång det är din tur gör du ett drag. Man säger också ”ett bra drag” om något klokt som någon gör utanför spel.',
    'ja': '{自分|じぶん}の{番|ばん}が{来|く}るたびに、{一手|いって}を{打|う}ちます。ゲーム{以外|いがい}でも、{誰|だれ}かが{賢|かしこ}いことをしたときに「ett bra drag（いい{手|て}）」と{言|い}います。'})
fix('s.tillåten.1', explanation={'sv': 'Tillåten betyder att något är okej enligt reglerna. Om något inte är tillåtet får man inte göra det. Man säger ofta det är tillåtet att … eller det är inte tillåtet att ….',
    'ja': '「tillåten」は、ルール{上|じょう}{問題|もんだい}ないという{意味|いみ}です。「tillåten」でないことは、してはいけません。「det är tillåtet att …（…してもよい）」「det är inte tillåtet att …（…してはいけない）」とよく{言|い}います。'})
fix('s.motdrag.1', explanation={'sv': 'När den andra spelaren har gjort ett drag som är farligt för en av dina pjäser måste du svara, till exempel flytta pjäsen. Det svaret är ett motdrag. Ordet används också utanför spel, om det som ett företag, ett parti eller ett land gör som svar på vad någon annan har gjort. Ett motdrag är alltid ett svar; ett vanligt drag kan man göra utan att någon annan har gjort något först.',
    'ja': '{相手|あいて}があなたの{駒|こま}にとって{危|あぶ}ない{手|て}を{打|う}ったら、{駒|こま}を{動|うご}かすなどして{応|おう}じなければなりません。その{応|おう}じる{手|て}が「motdrag」です。ゲーム{以外|いがい}でも、{会社|かいしゃ}や{政党|せいとう}、{国|くに}が{相手|あいて}の{行動|こうどう}に{対|たい}してとる{対抗策|たいこうさく}について{使|つか}います。「motdrag」はいつも{何|なに}かへの{応答|おうとう}ですが、ふつうの「drag」は{相手|あいて}が{何|なに}もしなくても{打|う}てます。'})

reading = ('Vems tur är det?', [
 'Familjen ska spela ett nytt kortspel, och Erik läser spelreglerna högt. – Först ska vi dra lott om vem som börjar, säger han. Alla tar ett kort, och den som får det högsta kortet börjar. Det blir Mia.',
 '– Sedan går turordningen medsols, säger Erik. Efter Mia är det alltså Aikos tur, sedan Leos och sist min. I varje omgång gör alla ett drag: man lägger ett kort eller tar ett nytt.',
 'Leo vill lägga två kort på en gång. – Det är inte tillåtet, säger Mia. Du bryter mot reglerna! – Det finns ett undantag, säger Erik. Om du har två likadana kort får du lägga båda. Leo ler och lägger två sjuor.',
 'Vissa kort är speciella. Den som lägger en åtta bestämmer att nästa spelare måste stå över. Den som lägger en kung vänder på turordningen, så att den går motsols. Aiko lägger en åtta, så man hoppar över Leo. – Inte igen! säger han. Men nästa gång har han ett motdrag: han lägger en kung, och turordningen vänder igen.',
 'När någon har lagt sitt sista kort är omgången slut. De andra får minuspoäng för korten som de har kvar. – Hos oss gäller också en husregel, säger Erik. Den som vinner en omgång blandar och delar ut nästa gång.',
 ], [
  ch('q1', 'detail', 'Hur bestämmer familjen vem som börjar?', ['De drar lott', 'Den äldsta börjar', 'Den som vann förra gången börjar', 'Erik bestämmer'],
     '– Först ska vi dra lott om vem som börjar, säger han.', '{誰|だれ}が{最初|さいしょ}にするか、くじで{決|き}めます。'),
  ch('q2', 'detail', 'Vems tur är det efter Mia?', ['Aikos', 'Leos', 'Eriks', 'Mias igen'],
     'Efter Mia är det alltså Aikos tur, sedan Leos och sist min.', 'ミアの{次|つぎ}はアイコの{番|ばん}です。'),
  ch('q3', 'usage', 'Vad betyder det att Leo måste stå över?', ['Han får inte göra något drag den här gången', 'Han måste ställa sig upp', 'Han vinner omgången', 'Han får lägga två kort'],
     'Den som lägger en åtta bestämmer att nästa spelare måste stå över.', '「stå över」は、{自分|じぶん}の{番|ばん}を{一回|いっかい}{飛|と}ばされるという{意味|いみ}です。'),
  tf('q4', 'detail', 'Det är aldrig tillåtet att lägga två kort på en gång.', False,
     'Om du har två likadana kort får du lägga båda.', '{同|おな}じカードが{二枚|にまい}あれば、{両方|りょうほう}{出|だ}してもかまいません。'),
  tf('q5', 'inference', 'Familjen har en egen regel om vem som blandar och delar ut.', True,
     'Den som vinner en omgång blandar och delar ut nästa gång.', 'ラウンドに{勝|か}った{人|ひと}が{次|つぎ}にカードを{切|き}って{配|くば}るという、{家族|かぞく}だけのルールがあります。'),
 ])
conv = ('Ni pratar om regler i spel och om att turas om.',
 ['Hur bestämmer ni vem som börjar när ni spelar?', 'Har din familj eller dina vänner någon husregel i ett spel?', 'Vad gör ni om någon bryter mot reglerna?', 'Vilket kortspel kan du förklara för en kompis?'])
v2(40, 'spelregler-och-turordning', 'Spelregler och turordning', 'ゲームのルールと{順番|じゅんばん}',
   'Lär dig förklara reglerna i ett spel, säga vems tur det är och vad som är tillåtet, och förstå när någon berättar om husregler.',
   'ゲームのルールを{説明|せつめい}し、{誰|だれ}の{番|ばん}か、{何|なに}をしてもいいかを{言|い}い、ハウスルールについての{話|はなし}がわかるようになります。',
   'B1', reading, conv, tags=['fritid', 'spel'])
