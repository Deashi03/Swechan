import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.vända-blad.1', usageNote={'sv': 'Att börja om är att börja från början igen. Vända blad betyder att man lämnar något gammalt bakom sig.',
    'ja': '「börja om」は、{最初|さいしょ}からやり{直|なお}すことです。「vända blad」は、{古|ふる}いことを{後|うし}ろに{置|お}いていくことです。'},
    synonyms=[{'senseId': 's.nystart.1', 'relation': 'near'}])

reading = ('Marias trädgård', [
 'Maria arbetade på en bank i tjugo år. Hon var duktig på sitt jobb, men hon var inte glad. När banken stängde kontoret i hennes stad förlorade hon jobbet.',
 'Först var hon ledsen och arg. Men sedan började hon se det som en möjlighet. Hon hade alltid älskat växter och trädgårdar. – Kanske är det dags att byta bana, tänkte hon.',
 'Hennes vänner var inte säkra. – Du är femtio år, sa en av dem. Är det inte för sent? Men Maria ville gå sin egen väg. – Jag har inget att förlora, sa hon. Jag vill vända blad.',
 'Hon började på en kurs i trädgård och fick utforska ett helt nytt område. Efter kursen fick hon frågan om hon ville arbeta på en stor handelsträdgård. Hon tog chansen direkt.',
 'I dag har Maria förverkligat sin dröm. Hon har en egen liten trädgård där hon säljer blommor och grönsaker. – Det här är ett nytt kapitel i mitt liv, säger hon. Jag har fått tillbaka min livsglädje.',
 ], [
  ch('q1', 'detail', 'Var arbetade Maria i tjugo år?', ['På en bank', 'I en trädgård', 'I en skola', 'På ett sjukhus'],
     'Maria arbetade på en bank i tjugo år.', 'マリアは20{年間|ねんかん}{銀行|ぎんこう}で{働|はたら}いていました。'),
  ch('q2', 'usage', 'Vad menar Maria med att ”byta bana”?', ['Att välja ett helt nytt yrke', 'Att flytta till en ny stad', 'Att köpa en ny bil', 'Att börja springa'],
     '– Kanske är det dags att byta bana, tänkte hon.', 'マリアは、まったく{新|あたら}しい{職業|しょくぎょう}を{選|えら}ぶときかもしれないと{思|おも}いました。'),
  tf('q3', 'detail', 'Alla Marias vänner tyckte att hennes plan var bra.', False,
     'Hennes vänner var inte säkra.', '{友|とも}だちは{確信|かくしん}が{持|も}てませんでした。'),
  ch('q4', 'inference', 'Varför säger Maria att hon har ”inget att förlora”?', ['Hon har redan förlorat jobbet.', 'Hon har mycket pengar.', 'Hon vet att det kommer att gå bra.', 'Hon tycker inte om sina vänner.'],
     'När banken stängde kontoret i hennes stad förlorade hon jobbet.', 'マリアはもう{仕事|しごと}を{失|うしな}っているので、{今|いま}より{悪|わる}くなることはありません。'),
  tf('q5', 'detail', 'Maria har nu en egen trädgård där hon säljer blommor.', True,
     'Hon har en egen liten trädgård där hon säljer blommor och grönsaker.', 'マリアは{今|いま}、{花|はな}と{野菜|やさい}を{売|う}る{小|ちい}さな{自分|じぶん}の{農園|のうえん}を{持|も}っています。'),
 ])
conv = ('Ni pratar om att börja om och hitta en ny väg i livet.',
 ['Har du någon gång bytt bana eller börjat om? Berätta.', 'När är det bra att ta chansen, och när är det bättre att vänta?', 'Vad skulle du vilja utforska om du hade tid?', 'Vad ger dig livsglädje?'])
v2(125, 'borja-om-och-byta-bana', 'Börja om och byta bana', 'やり{直|なお}しと{転身|てんしん}',
   'Lär dig berätta om stora förändringar i livet, om att våga prova något nytt och om att nå en dröm.',
   '{人生|じんせい}の{大|おお}きな{変化|へんか}や、{新|あたら}しいことに{挑戦|ちょうせん}する{勇気|ゆうき}、{夢|ゆめ}を{実現|じつげん}することについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'arbete', 'livet'])
