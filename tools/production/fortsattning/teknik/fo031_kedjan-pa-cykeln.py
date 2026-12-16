import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.kedjeskydd.1', examples=[{'sv': 'Min cykel har kedjeskydd, så jag kan cykla i fina byxor.', 'ja': '{私|わたし}の{自転車|じてんしゃ}にはチェーンカバーがあるので、きれいなズボンで{乗|の}れます。'}])
fix('s.spänna.2', examples=[{'sv': 'Hon spänner kedjan på cykeln.', 'ja': '{彼女|かのじょ}は{自転車|じてんしゃ}のチェーンを{張|は}ります。'}])
fix('s.spänna.3', defSv='Sätta fast ett säkerhetsbälte eller en rem så att det sitter ordentligt.',
    defJa='シートベルトやベルトなどをしっかり{留|と}める。')

reading = ('Kedjan på en cykel', [
 'På en vanlig cykel går kraften från benen till bakhjulet genom en kedja. Kedjan består av många små länkar av metall. Den går runt ett stort kedjehjul vid pedalerna och ett eller flera små kedjehjul vid bakhjulet. Varje länk passar mellan två kuggar, så att kedjan inte kan glida.',
 'Många cyklar har ett kedjeskydd, en skiva av plast eller metall över kedjan. Det skyddar kläderna mot olja och smuts, och det gör att byxorna inte fastnar i kedjan.',
 'En kedja ska sitta lagom hårt. Om den är för slak hänger den ner, och då kan den hoppa av när man cyklar eller växlar. Då måste man spänna den. På en cykel utan växlar gör man det ofta genom att flytta bakhjulet lite bakåt.',
 'Med tiden blir både kedjan och kedjehjulen slitna. Varje länk blir lite längre, och kuggarna blir tunnare. Då kan kedjan slira, alltså gå runt utan att få tag ordentligt, och till slut kan den gå av. Därför byter man ofta kedja och kedjehjul samtidigt.',
 'Samma idé som i en kedja finns i många andra maskiner. Ett transportband på en flygplats eller i en fabrik är ett långt band som går runt hjul i båda ändarna. Det flyttar väskor och varor på samma sätt som kedjan flyttar kraften på cykeln.'],
 [ch('q1', 'detail', 'Var sitter det stora kedjehjulet?', ['Vid pedalerna', 'Vid bakhjulet', 'Under sadeln', 'I kedjeskyddet'],
     'Den går runt ett stort kedjehjul vid pedalerna och ett eller flera små kedjehjul vid bakhjulet.', '{大|おお}きなスプロケットはペダルのところにあります。'),
  tf('q2', 'detail', 'Kedjeskyddet gör att byxorna inte fastnar i kedjan.', True,
     'Det skyddar kläderna mot olja och smuts, och det gör att byxorna inte fastnar i kedjan.', 'チェーンカバーは{服|ふく}を{油|あぶら}や{汚|よご}れから{守|まも}り、ズボンがチェーンにはさまらないようにします。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Kedjan hänger ner. Den är för ___.”', ['slak', 'kort', 'tung', 'ny'],
     'Om den är för slak hänger den ner, och då kan den hoppa av när man cyklar eller växlar.', 'たれ{下|さ}がっているチェーンは「slak（たるんだ）」です。'),
  tf('q4', 'inference', 'En gammal kedja är lite längre än en ny.', True,
     'Varje länk blir lite längre, och kuggarna blir tunnare.', '{古|ふる}くなるとチェーンの{輪|わ}が{一|ひと}つずつ{少|すこ}し{長|なが}くなるので、チェーン{全体|ぜんたい}も{長|なが}くなります。'),
  ch('q5', 'detail', 'Vad gör man ofta när kedjan och kedjehjulen är slitna?', ['Byter båda samtidigt', 'Spänner kedjan hårdare', 'Tar bort kedjeskyddet', 'Flyttar bakhjulet framåt'],
     'Därför byter man ofta kedja och kedjehjul samtidigt.', 'そのため、チェーンとスプロケットを{同時|どうじ}に{交換|こうかん}することがよくあります。')])
conv = ('Ni pratar om att cykla och om att laga sin cykel.',
 ['Har kedjan hoppat av på din cykel någon gång? Vad gjorde du då?', 'Lagar du din cykel själv eller lämnar du den till en verkstad?',
  'Har din cykel kedjeskydd? Tycker du att det behövs?', 'Var har du sett transportband, förutom på flygplatsen?'])
fo(31, 'kedjan-pa-cykeln', 'Kedjan på cykeln', '{自転車|じてんしゃ}のチェーン',
   'Lär dig förklara hur kedjan på en cykel för kraften till bakhjulet, och beskriva vad som händer när den är slak eller sliten.',
   '{自転車|じてんしゃ}のチェーンがどのように{後輪|こうりん}に{力|ちから}を{伝|つた}えるかを{説明|せつめい}し、たるんだりすり{減|へ}ったりしたときに{何|なに}が{起|お}こるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['teknik', 'maskiner', 'cykel'])
