import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.rock.1', explanation={'sv': 'Rock började i USA på 1950-talet och blev snabbt populär i hela världen. Man kan säga rock eller rockmusik.',
    'ja': 'ロックは1950{年代|ねんだい}にアメリカで{始|はじ}まり、すぐに{世界中|せかいじゅう}で{人気|にんき}になりました。「rock」とも「rockmusik」とも{言|い}います。'})
fix('s.spelning.1', explanation={'sv': 'Spelning är vardagligt och används mest om rock och pop. En stor spelning med många i publiken kallar man hellre konsert.',
    'ja': '「spelning」はくだけた{言葉|ことば}で、おもにロックやポップに{使|つか}います。{観客|かんきゃく}の{多|おお}い{大|おお}きなものは「konsert（コンサート）」と{言|い}うことが{多|おお}いです。'})

reading = ('Kenji vill spela i ett band', [
 'Kenji har alltid lyssnat på rock. I höstas började han på en kurs i rock på ett studieförbund. Nu vill han spela i ett band. På kursen träffar han Sara, som är sångare, och Oskar, som spelar trummor.',
 'De börjar med coverlåtar, för det är lättare än att skriva egna låtar. Sara vill spela pop, men Oskar tycker mest om hård rock. Till slut väljer de en gammal svensk poplåt som alla tycker om.',
 'I mars får bandet sin första spelning, på en liten restaurang. Det kommer tjugo personer, och de flesta är vänner. Men när de spelar den gamla poplåten sjunger alla med. – Ni har redan fans! skrattar ägaren. Efteråt säger läraren på kursen att de måste tänka mer på dynamiken. – Ni spelar allt lika starkt. Börja svagt och spela starkt först i slutet.',
 'På sommaren åker Kenji och Sara till Skansen och tittar på allsång. Tusentals människor sjunger samma gamla sånger. Sara berättar att hennes föräldrar träffades när de dansade till ett dansband i en park.',
 'Sara drömmer om att bli en känd artist, slå igenom, åka på turné och spela in ett album. Kenji drömmer inte så stort. – Jag är glad om vi får en spelning till, säger han.',
 ], [
  ch('q1', 'detail', 'Var lär sig Kenji spela rock?', ['På ett studieförbund', 'På en restaurang', 'På Skansen', 'Hemma hos Sara'],
     'I höstas började han på en kurs i rock på ett studieförbund.', '{秋|あき}から{成人教育団体|せいじんきょういくだんたい}のロック{講座|こうざ}に{通|かよ}っています。'),
  ch('q2', 'cause', 'Varför börjar bandet med coverlåtar?', ['Det är lättare än att skriva egna låtar', 'Ägaren vill det', 'Sara tycker inte om pop', 'De har inga trummor'],
     'De börjar med coverlåtar, för det är lättare än att skriva egna låtar.', '{自分|じぶん}たちの{曲|きょく}を{書|か}くより{簡単|かんたん}だからです。'),
  ch('q3', 'usage', 'Vad menar läraren med att bandet ska tänka mer på dynamiken?', ['Att de ska växla mellan svagt och starkt', 'Att de ska spela snabbare', 'Att de ska sjunga på engelska', 'Att de ska spela fler låtar'],
     '– Ni spelar allt lika starkt.', '{全部|ぜんぶ}{同|おな}じ{強|つよ}さで{演奏|えんそう}しているので、{弱|よわ}い{音|おと}と{強|つよ}い{音|おと}の{変化|へんか}をつけてほしい、という{意味|いみ}です。'),
  tf('q4', 'detail', 'Saras föräldrar träffades på en restaurang.', False,
     'Sara berättar att hennes föräldrar träffades när de dansade till ett dansband i en park.', '{両親|りょうしん}は{公園|こうえん}でダンスバンドの{音楽|おんがく}で{踊|おど}っていたときに{出会|であ}いました。'),
  tf('q5', 'inference', 'Sara vill bli mer känd än Kenji vill.', True,
     'Sara drömmer om att bli en känd artist, slå igenom, åka på turné och spela in ett album. Kenji drömmer inte så stort.', 'サラはブレイクしたいと{思|おも}っていますが、ケンジの{夢|ゆめ}はそれほど{大|おお}きくありません。'),
 ])
conv = ('Ni pratar om rock, pop och svensk musik.',
 ['Vilken låt eller vilket band tyckte du om när du var ung?', 'Har du spelat i ett band eller sjungit i en kör?', 'Har du sett allsång eller Melodifestivalen? Vad tyckte du?', 'Vilken japansk musik skulle du vilja visa för en svensk vän?'])
v3(15, 'rock-och-pop', 'Rock och pop', 'ロックとポップ',
   'Lär dig prata om rock och pop, om vad ett band gör från första spelningen till en turné och om hur man berättar om sin favoritmusik.',
   'ロックとポップについて、バンドが{最初|さいしょ}のライブからツアーまでに{何|なに}をするか、{好|す}きな{音楽|おんがく}をどう{話|はな}すかを{学|まな}びます。',
   'B1', reading, conv, tags=['musik', 'kultur', 'rock och pop'],
   factSources=[{'text': 'Allsång på Skansen är ett sommarprogram där publiken sjunger tillsammans på Skansen i Stockholm, och det sänds i tv.', 'source': 'SVT, Allsång på Skansen', 'checked': '2026-11-26', 'recheck': 'årligen'}, {'text': 'Melodifestivalen är SVT:s tävling där Sverige väljer sitt bidrag till Eurovision Song Contest.', 'source': 'SVT, Melodifestivalen', 'checked': '2026-11-26', 'recheck': 'årligen'}, ])
