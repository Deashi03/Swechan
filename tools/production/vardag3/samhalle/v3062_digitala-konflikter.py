import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.drev.2', examples=[{'sv': 'Hundarna hördes under hela drevet.', 'ja': '{狩|か}りの{間|あいだ}ずっと、{犬|いぬ}たちの{声|こえ}が{聞|き}こえていました。'}])
reading = ('När bråket flyttade till nätet', [
 'Emma är femton år och lade ut ett videoklipp där hon sjunger. Klippet syntes i många flöden, och hundratals personer gillade det. De flesta som kommenterade var snälla. Men ett nättroll med ett anonymt konto skrev att hon sjöng ”som en katt”. Nättrollet ville bara provocera.',
 'Emma tog illa upp. Hennes bästa vän Sofia blev arg och svarade utan att tänka, med ett personligt påhopp mot nättrollet. Då eskalerade bråket. Fler och fler skrev elaka kommentarer, och snart var kommentarsfältet fullt. Efter två dagar hade det blivit ett drev.',
 'Det värsta var att en kille i klassen tog en skärmdump av ett privat meddelande från Emma och lade ut den. Han hängde ut henne inför hela skolan.',
 'Emma blockerade killen och nättrollet. Hon rapporterade också kommentarerna, och en moderator tog bort dem. Hennes föräldrar pratade med skolan, och rektorn sa att det var nätmobbning.',
 'Nu pratar klassen om näthat på lektionerna. – Man måste tänka sig för innan man skriver något, säger Sofia. Jag gjorde det värre när jag svarade.'],
 [ch('q1', 'detail', 'Vad skrev nättrollet om Emma?', ['Att hon sjöng som en katt', 'Att hon var en bra sångare', 'Att hon skulle sluta skolan', 'Att hennes kläder var fula'],
     'Men ett nättroll med ett anonymt konto skrev att hon sjöng ”som en katt”.', '{匿名|とくめい}のアカウントの{荒|あ}らしが、「{猫|ねこ}みたいに{歌|うた}う」と{書|か}きました。'),
  ch('q2', 'inference', 'Varför eskalerade bråket?', ['Sofia svarade med ett påhopp.', 'Emma tog bort sin film.', 'Rektorn skrev en kommentar.', 'Nättrollet bad om ursäkt.'],
     'Då eskalerade bråket.', 'ソフィアが{考|かんが}えずに{個人攻撃|こじんこうげき}で{言|い}い{返|かえ}したので、けんかが{大|おお}きくなりました。'),
  ch('q3', 'usage', 'Vad betyder det att killen hängde ut Emma?', ['Han visade hennes privata meddelande för många.', 'Han hjälpte henne.', 'Han bjöd in henne till en fest.', 'Han ringde till hennes föräldrar.'],
     'Han hängde ut henne inför hela skolan.', '{彼女|かのじょ}のプライベートなメッセージを、{学校|がっこう}{中|じゅう}にさらしたという{意味|いみ}です。'),
  tf('q4', 'detail', 'En moderator tog bort de elaka kommentarerna.', True,
     'Hon rapporterade också kommentarerna, och en moderator tog bort dem.', 'エマが{通報|つうほう}し、モデレーターがコメントを{削除|さくじょ}しました。'),
  tf('q5', 'inference', 'Sofia tycker att hon gjorde rätt när hon svarade nättrollet.', False,
     'Jag gjorde det värre när jag svarade.', 'ソフィアは、{返事|へんじ}をしたことで{事態|じたい}を{悪|わる}くしたと{思|おも}っています。')])
conv = ('Ni pratar om konflikter, näthat och hur man kan reagera på nätet.',
 ['Har du sett ett drev eller ett nättroll på nätet? Vad hände?', 'Varför tror du att människor skriver elaka saker när de är anonyma?',
  'Vad ska man göra om någon blir uthängd på nätet?', 'Läser du kommentarsfälten under nyheter? Varför eller varför inte?'])
v3(62, 'digitala-konflikter', 'Digitala konflikter', 'ネット{上|じょう}のトラブル',
   'Lär dig prata om bråk och elakheter på nätet: vad som händer när en konflikt växer, och vad du kan göra för att stoppa den eller skydda dig.',
   'ネット{上|じょう}のけんかや{嫌|いや}がらせについて{話|はな}せるようになります。{争|あらそ}いが{大|おお}きくなると{何|なに}が{起|お}こるか、そしてそれを{止|と}めたり{自分|じぶん}を{守|まも}ったりするために{何|なに}ができるかを{学|まな}びます。',
   'B2', reading, conv, tags=['vardag', 'sociala medier', 'konflikter'])
