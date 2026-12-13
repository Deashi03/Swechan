import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.bacon.1', defSv='Fett kött från gris som man har saltat och lagt i rök. Man steker det i tunna skivor.')
fix('s.vild.1', examples=[{'sv': 'Kött från vilda djur är ofta magert.', 'ja': '{野生|やせい}の{動物|どうぶつ}の{肉|にく}は、{脂肪|しぼう}が{少|すく}ないことが{多|おお}いです。'}])
fix('s.marinera.1', defSv='Lägga mat i en sås med kryddor en tid, så att den får mer smak.',
    defJa='{味|あじ}をよくするために、{食|た}べ{物|もの}をスパイスの{入|はい}ったたれにしばらく{漬|つ}ける。',
    examples=[{'sv': 'Hon marinerar köttet över natten.', 'ja': '{彼女|かのじょ}は{肉|にく}を{一晩|ひとばん}{漬|つ}けこみます。'}],
    frame={'complement': 'köttet'})
reading = ('Vi ska grilla på lördag', [
 'Johan och Yuki ska grilla med sina vänner på lördag. På fredag går de till affären för att handla.',
 'Först tittar de på kött. Johan vill ha korv, men Yuki vill ha något finare. – Ska vi ta lamm? frågar hon.',
 'Det billigaste lammet kommer från Nya Zeeland. Johan vill inte köpa utländskt kött. – Det blir en lång transport, och det är dåligt för miljön, säger han. De väljer svenskt lamm i stället. Det är magert men lite dyrare.',
 'En man står vid ett bord och ger smakprov på kött från vilda djur. Yuki smakar en bit. – Det smakar mycket gott, säger hon.',
 'Till frukost på söndag köper de skinka och bacon. Hemma marinerar Yuki lammet i en sås med vitlök och citron. Det ska ligga i kylen till lördag.'],
 [ch('q1', 'detail', 'Vad vill Johan köpa först?', ['Korv', 'Lamm', 'Bacon', 'Skinka'],
     'Johan vill ha korv, men Yuki vill ha något finare.', 'ヨハンはソーセージがいいと{思|おも}っていますが、ユキはもっといいものがほしいです。'),
  tf('q2', 'inference', 'Johan tänker på miljön när han väljer kött.', True,
     '– Det blir en lång transport, och det är dåligt för miljön, säger han.', '{長|なが}い{輸送|ゆそう}は{環境|かんきょう}に{悪|わる}いので、ヨハンは{外国|がいこく}の{肉|にく}を{買|か}いたくありません。'),
  tf('q3', 'detail', 'Det svenska lammet är billigare än det utländska.', False,
     'Det är magert men lite dyrare.', 'スウェーデンのラム{肉|にく}は{脂肪|しぼう}が{少|すく}ないですが、{少|すこ}し{高|たか}いです。'),
  ch('q4', 'usage', 'Mannen ger smakprov. Vad får Yuki?', ['En liten bit kött att smaka', 'En stor middag', 'Ett recept', 'Ett kvitto'],
     'Yuki smakar en bit.', '「smakprov」は、{無料|むりょう}で{味見|あじみ}できる{少|すこ}しの{食|た}べ{物|もの}です。ユキは{一切|ひとき}れ{食|た}べてみます。'),
  ch('q5', 'detail', 'Vad gör Yuki med lammet hemma?', ['Hon marinerar det.', 'Hon steker det.', 'Hon lägger det i frysen.', 'Hon ger det till grannen.'],
     'Hemma marinerar Yuki lammet i en sås med vitlök och citron.', 'ユキは{家|いえ}で、ラム{肉|にく}をにんにくとレモンのたれに{漬|つ}けこみます。')])
conv = ('Ni pratar om att handla kött och annan mat till en middag eller en grillfest.',
 ['Vad brukar du grilla eller laga när du har gäster?', 'Tänker du på var maten kommer ifrån när du handlar?',
  'Brukar du smaka på smakprov i affären?', 'Vilket kött är vanligt i Japan och vilket är ovanligt?'])
vd(88, 'valja-kott-till-grillen', 'Välja kött till grillen', 'バーベキュー{用|よう}の{肉|にく}を{選|えら}ぶ',
   'Lär dig prata om olika sorters kött och chark i affären och förklara varför du väljer svenskt eller utländskt.',
   'お{店|みせ}でいろいろな{肉|にく}や{加工肉|かこうにく}について{話|はな}し、スウェーデン{産|さん}か{外国産|がいこくさん}かを{選|えら}ぶ{理由|りゆう}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['mat', 'kött', 'handla'])
