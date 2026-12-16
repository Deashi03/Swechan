import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.jordskred.1', explanation={
    'sv': 'Vid ett jordskred börjar ett helt stycke mark glida, ofta med hus, träd och vägar ovanpå. Jordskred händer oftast i lera och annan fin jord, särskilt när marken är blöt. Stenar och jord faller alltså inte rakt ner, utan marken glider iväg som en enda stor bit.',
    'ja': '「jordskred（{地|じ}すべり）」は、{地面|じめん}の{大|おお}きなかたまりが、{家|いえ}や{木|き}、{道路|どうろ}を{乗|の}せたまますべり{出|だ}すことです。{粘土|ねんど}などの{細|こま}かい{土|つち}の{土地|とち}で、とくに{地面|じめん}がぬれているときによく{起|お}こります。{石|いし}や{土|つち}が{真下|ました}に{落|お}ちるのではなく、{地面|じめん}がひとかたまりのまますべっていきます。'})
reading = ('Att minska utsläppen och klara ett varmare klimat', [
 'Klimatpolitik har två delar. Den ena handlar om att minska utsläppen av växthusgaser, så att uppvärmningen inte blir för stor. Den andra handlar om att anpassa samhället till de förändringar som redan händer.',
 'Sverige har ett klimatmål som säger att landet senast år 2045 inte ska släppa ut mer växthusgaser än det som tas bort ur atmosfären. För att nå dit krävs en stor utsläppsminskning inom transporter, industri och uppvärmning. Ett viktigt verktyg är koldioxidskatten, som Sverige införde redan 1991 som ett av de första länderna i världen. Den gör bensin, diesel och olja dyrare, så att det lönar sig att välja andra bränslen. Målet är att fasa ut fossila bränslen, lite i taget, under många år.',
 'Samtidigt blir vädret mer extremt. Kraftiga regn blir vanligare, och då ökar risken för jordskred, när ett stort stycke mark plötsligt börjar glida ner för en sluttning.',
 'Även värmeböljor blir vanligare. Stark hetta under många dagar är farlig för hälsan. Kroppen kan bli så varm att den inte kan kyla sig själv, och det kan leda till värmeslag. Äldre personer, små barn och människor med vissa sjukdomar är en riskgrupp. De kan bli uttorkade utan att känna sig törstiga.',
 'Därför ger myndigheterna råd när det är mycket varmt. Man bör dricka mycket vatten, hålla sig i skuggan mitt på dagen och svalka sig med en dusch eller ett bad. Det är också bra att ringa till äldre grannar och släktingar och fråga hur de mår.'],
 [ch('q1', 'detail', 'När ska Sverige ha nått sitt klimatmål?', ['Senast år 2045', 'Senast år 2025', 'Senast år 2100', 'Redan i dag'],
     'Sverige har ett klimatmål som säger att landet senast år 2045 inte ska släppa ut mer växthusgaser än det som tas bort ur atmosfären.', 'スウェーデンの{気候目標|きこうもくひょう}では、2045{年|ねん}までに{温室効果|おんしつこうか}ガスの{排出|はいしゅつ}を{実質|じっしつ}ゼロにします。'),
  ch('q2', 'usage', 'Varför gör koldioxidskatten bensin och olja dyrare?', ['För att det ska löna sig att välja andra bränslen', 'För att staten ska kunna köpa mer olja', 'För att fler ska köra bil', 'För att fler ska använda olja'],
     'Den gör bensin, diesel och olja dyrare, så att det lönar sig att välja andra bränslen.', 'ガソリンや{軽油|けいゆ}、{石油|せきゆ}を{高|たか}くすることで、ほかの{燃料|ねんりょう}を{選|えら}ぶほうが{得|とく}になるようにしています。'),
  tf('q3', 'detail', 'När kraftiga regn blir vanligare ökar risken för jordskred.', True,
     'Kraftiga regn blir vanligare, och då ökar risken för jordskred, när ett stort stycke mark plötsligt börjar glida ner för en sluttning.', '{激|はげ}しい{雨|あめ}が{増|ふ}えると、{地|じ}すべりの{危険|きけん}が{高|たか}まります。'),
  tf('q4', 'inference', 'Äldre personer märker alltid själva när de behöver dricka.', False,
     'De kan bli uttorkade utan att känna sig törstiga.', 'のどのかわきを{感|かん}じないまま{脱水|だっすい}になることがあります。'),
  ch('q5', 'inference', 'Varför är det bra att ringa till äldre grannar under en värmebölja?', ['De tillhör en riskgrupp', 'De har ingen dusch', 'De vill svalka sig i telefonen', 'De bor i skuggan'],
     'Äldre personer, små barn och människor med vissa sjukdomar är en riskgrupp.', 'お{年寄|としよ}りや{小|ちい}さな{子|こ}ども、ある{種|しゅ}の{病気|びょうき}の{人|ひと}は、リスクの{高|たか}いグループだからです。')])
conv = ('Ni pratar om klimatpolitik och om hur man klarar en värmebölja.',
 ['Tycker du att en koldioxidskatt är ett bra sätt att minska utsläppen?', 'Vilka fossila bränslen använder du i vardagen?',
  'Hur svalkar man sig under en varm sommar i Japan?', 'Vad kan samhället göra för att skydda riskgrupper när det är mycket varmt?'])
fd(531, 'utslapp-och-varmeboljor', 'Utsläpp och värmeböljor', '{排出削減|はいしゅつさくげん}と{熱波|ねっぱ}',
   'Lär dig förklara hur Sverige arbetar för att minska utsläppen, och hur man skyddar sig och andra när klimatet ger mer hetta och kraftiga regn.',
   'スウェーデンが{排出|はいしゅつ}を{減|へ}らすためにどう{取|と}り{組|く}んでいるかを{説明|せつめい}し、{暑|あつ}さや{激|はげ}しい{雨|あめ}が{増|ふ}えたときに{自分|じぶん}やまわりの{人|ひと}をどう{守|まも}るかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['klimat', 'hälsa'],
   factSources=[('Sverige ska inte ha några nettoutsläpp av växthusgaser senast år 2045.', 'Naturvårdsverket, Sveriges klimatmål', 'årligen'),
                ('Sverige införde koldioxidskatt 1991.', 'Regeringskansliet, Sveriges koldioxidskatt', 'aldrig')])
