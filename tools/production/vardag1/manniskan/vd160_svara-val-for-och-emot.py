import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.kluven.1', synonyms=[{'senseId': 's.ambivalent.1', 'relation': 'near'}, {'senseId': 's.ambivalens.1', 'relation': 'related'}], usageNote={
    'sv': 'Kluvenhet är känslan, blandade känslor är ett vardagligt uttryck, slitas mellan beskriver hur jobbigt det känns, och ett dilemma är själva det svåra valet.',
    'ja': 'kluvenhet はその{気持|きも}ち、blandade känslor は{日常的|にちじょうてき}な{表現|ひょうげん}、slitas mellan はそれがどれほどつらいかを{表|あらわ}し、dilemma は{難|むずか}しい{選択|せんたく}そのものです。'})
fix('s.kluvenhet.1', synonyms=[{'senseId': 's.ambivalens.1', 'relation': 'near'}, {'senseId': 's.ambivalent.1', 'relation': 'related'}], usageNote={
    'sv': 'Kluvenhet är känslan, kluven beskriver den som har den, och blandade känslor är ett vardagligt sätt att säga samma sak.',
    'ja': 'kluvenhet はその{気持|きも}ち、kluven はその{気持|きも}ちを{持|も}っている{人|ひと}を{表|あらわ}し、blandade känslor は{同|おな}じことを{言|い}う{日常的|にちじょうてき}な{言|い}い{方|かた}です。'})
fix('s.slitas-mellan.1', synonyms=[{'senseId': 's.ambivalent.1', 'relation': 'related'}], usageNote={
    'sv': 'Slitas mellan beskriver hur jobbigt det känns att inte kunna välja. Kluven beskriver känslan, och ett dilemma är själva valet.',
    'ja': 'slitas mellan は、{選|えら}べないことがどれほどつらいかを{表|あらわ}します。kluven はその{気持|きも}ちを{表|あらわ}し、dilemma は{選択|せんたく}そのものです。'})
reading = ('Ska Daniel bli chef?', [
 'Daniel har arbetat på samma företag i åtta år. En dag frågar hans chef om han vill bli chef för en ny grupp. Daniel blir glad, men på vägen hem märker han att han har blandade känslor.',
 'På kvällen sätter han sig vid köksbordet med sin fru Maria. De skriver en lista med för och emot. En fördel är att han får högre lön. En annan är att jobbet blir roligare. Men det finns också nackdelar. Han måste arbeta mer, och han kommer att resa mycket.',
 '– Å ena sidan vill jag verkligen prova, säger Daniel. Å andra sidan vill jag vara hemma när barnen kommer från skolan. Jag slits mellan jobbet och familjen.',
 'Maria förstår hans dilemma. Hon är själv lite kluven. Hon vill att Daniel ska få chansen, men hon vill inte vara ensam med barnen varje kväll. – Du behöver inte bestämma dig i dag, säger hon.',
 'Dagen efter berättar Daniel för sin chef om sin kluvenhet. De pratar länge och kommer överens: Daniel blir chef, men han reser bara två dagar i månaden. Nu känns det mycket bättre.'],
 [ch('q1', 'detail', 'Vad frågar chefen Daniel?', ['Om han vill bli chef för en ny grupp', 'Om han vill flytta till en annan stad', 'Om han vill sluta på företaget', 'Om han vill resa till Japan'],
     'En dag frågar hans chef om han vill bli chef för en ny grupp.', '{上司|じょうし}はダニエルに、{新|あたら}しいグループの{責任者|せきにんしゃ}になりたいかと{聞|き}きます。'),
  ch('q2', 'detail', 'Vilken fördel med det nya jobbet nämner texten?', ['Högre lön', 'Kortare dagar', 'Mer ledighet', 'Att han kan arbeta hemma'],
     'En fördel är att han får högre lön.', '{利点|りてん}の{一|ひと}つは、{給料|きゅうりょう}が{上|あ}がることです。'),
  ch('q3', 'usage', 'Daniel säger ”å ena sidan … å andra sidan”. Varför?', ['Han visar två olika sidor av saken', 'Han pratar om två rum', 'Han vill prata om något annat', 'Han är arg på Maria'],
     '– Å ena sidan vill jag verkligen prova, säger Daniel.', '「å ena sidan … å andra sidan」は、{物事|ものごと}の{二|ふた}つの{違|ちが}う{面|めん}を{示|しめ}す{表現|ひょうげん}です。'),
  tf('q4', 'inference', 'Maria tycker bara att det är bra att Daniel blir chef.', False,
     'Hon är själv lite kluven.', 'マリア{自身|じしん}も、{少|すこ}し{気持|きも}ちが{揺|ゆ}れています。'),
  tf('q5', 'inference', 'Daniel är nöjd när han har pratat med sin chef.', True,
     'Nu känns det mycket bättre.', '{今|いま}はずっと{気持|きも}ちが{楽|らく}になりました。')])
conv = ('Ni pratar om svåra val.',
 ['Har du stått inför ett svårt dilemma? Hur valde du?', 'Brukar du skriva en lista med för och emot när du ska bestämma något?',
  'Vilka fördelar och nackdelar finns det med att bli chef?', 'Är det vanligt i Japan att slitas mellan jobbet och familjen?'])
vd(160, 'svara-val-for-och-emot', 'Svåra val: för och emot', '{難|むずか}しい{選択|せんたく}：{賛否|さんぴ}を{比|くら}べる',
   'Lär dig prata om ett svårt val: väga det som är bra mot det som är dåligt och beskriva hur det känns att inte kunna bestämma sig.',
   '{難|むずか}しい{選択|せんたく}について、よい{点|てん}と{悪|わる}い{点|てん}を{比|くら}べ、{決|き}められないときの{気持|きも}ちを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['känslor', 'beslut', 'arbete'])
