import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.bocka.1', examples=[{'sv': 'Musikerna bockade när publiken klappade händerna.', 'ja': '{観客|かんきゃく}が{拍手|はくしゅ}すると、{演奏者|えんそうしゃ}たちはおじぎをしました。'}])
fix('s.stående-ovationer.1', defSv='När hela publiken reser sig upp och klappar händerna länge, för att visa att de tyckte mycket om något.')
reading = ('Förband på en utsåld konsert', [
 'En dag får Kenjis band ett mejl: en känd sångare ska ha konsert på en klubb i Göteborg, och hon vill att bandet blir förband. Konserten är redan utsåld. Det betyder att cirka åttahundra människor kommer att stå i publiken.',
 'Yuki har köpt en biljett med ståplats. Insläppet är klockan sju. Hon kommer tidigt och står längst fram, nära scenen. Bakom scenen sitter Kenji och har rampfeber. Hans händer är kalla, och han dricker mycket vatten.',
 'Klockan åtta går bandet ut. Strålkastarna är så starka att Kenji inte ser publiken. Bandet uppträder i trettio minuter. Efter varje låt klappar publiken händerna, och några jublar när Maja sjunger den sista låten. Bandet bockar och går av scenen.',
 'I pausen köper Yuki något att dricka. Sedan kommer sångaren ut, och hela klubben sjunger med. Efter den sista låten ger publiken stående ovationer. Alla klappar i takt och ropar, och hon kommer tillbaka och sjunger två extranummer.',
 'Efter konserten träffar Yuki bandet. – I Japan bockar man mycket djupare, skrattar Kenji. Men det kändes fantastiskt att uppträda inför så många.'],
 [ch('q1', 'detail', 'Varför får bandet ett mejl?', ['En känd sångare vill att de blir förband', 'De har vunnit ett pris', 'Konserten är inställd', 'De ska spela in en skiva'],
     'En dag får Kenjis band ett mejl: en känd sångare ska ha konsert på en klubb i Göteborg, och hon vill att bandet blir förband.', '{有名|ゆうめい}な{女性歌手|じょせいかしゅ}が、バンドに{前座|ぜんざ}をしてほしいと{思|おも}ったからです。'),
  ch('q2', 'usage', 'Vad betyder det att konserten är utsåld?', ['Det finns inga biljetter kvar', 'Biljetterna är billiga', 'Konserten är gratis', 'Det finns många platser kvar'],
     'Konserten är redan utsåld.', 'チケットがもう{残|のこ}っていないという{意味|いみ}です。'),
  ch('q3', 'detail', 'Hur känner sig Kenji före spelningen?', ['Han har rampfeber', 'Han är trött', 'Han är arg', 'Han är hungrig'],
     'Bakom scenen sitter Kenji och har rampfeber.', 'ケンジはステージの{裏|うら}で{緊張|きんちょう}しています。'),
  tf('q4', 'detail', 'Sångaren sjunger extranummer efter det vanliga programmet.', True,
     'Alla klappar i takt och ropar, och hon kommer tillbaka och sjunger två extranummer.', '{彼女|かのじょ}は{戻|もど}ってきて、アンコールを2{曲|きょく}{歌|うた}いました。'),
  tf('q5', 'inference', 'Kenji såg hela publiken under spelningen.', False,
     'Strålkastarna är så starka att Kenji inte ser publiken.', 'スポットライトが{強|つよ}すぎて、ケンジには{観客|かんきゃく}が{見|み}えませんでした。')])
conv = ('Ni pratar om att gå på konsert och om att stå på en scen.',
 ['Vilken var den bästa konsert du har varit på?', 'Står du helst långt fram eller sitter du hellre på en stol?',
  'Har du haft rampfeber någon gång? Vad gjorde du?', 'Ropar man på extranummer på konserter i Japan?'])
v3(203, 'scen-och-publik', 'Scen och publik', 'ステージと{観客|かんきゃく}',
   'Lär dig berätta om en kväll på konsert, från insläppet till extranumren: vad som händer bakom scenen, hur det känns att stå där uppe och hur publiken visar att den tycker om det den hör.',
   'コンサートの{夜|よる}について、{開場|かいじょう}からアンコールまで{話|はな}せるようになります。ステージの{裏|うら}で{何|なに}が{起|お}こるか、ステージに{立|た}つとどんな{気持|きも}ちか、{観客|かんきゃく}が{気|き}に{入|い}ったことをどう{示|しめ}すかを{学|まな}びます。',
   'B1', reading, conv, tags=['musik', 'kultur', 'fritid'])
