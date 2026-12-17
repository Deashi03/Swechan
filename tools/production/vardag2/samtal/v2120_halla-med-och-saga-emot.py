import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.medhåll.1', usageNote={'sv': 'Att ge medhåll är ungefär som att instämma. Motsatsen är när andra säger emot en.',
                              'ja': '「medhåll」を{与|あた}えるのは「instämma（{同意|どうい}する）」とほぼ{同|おな}じです。{反対|はんたい}は、ほかの{人|ひと}に{反論|はんろん}されることです。'},
    synonyms=[{'senseId': 's.mothugg.1', 'relation': 'antonym'}])
fix('s.utlösa.1', explanation={'sv': 'Det som utlöser något är ofta litet, men det som händer sedan kan vara stort, till exempel ett bråk eller en svår huvudvärk. Att orsaka, leda till och medföra kan ta lång tid, men det som en sak utlöser börjar plötsligt.',
                               'ja': 'きっかけになるものは{小|ちい}さいことが{多|おお}いですが、そのあとに{起|お}こることは、けんかやひどい{頭痛|ずつう}のように{大|おお}きいこともあります。「orsaka」「leda till」「medföra」は{時間|じかん}がかかることもありますが、「utlösa」されたことは{突然|とつぜん}{始|はじ}まります。'},
    usageNote={'sv': 'Det som en sak utlöser kan bli början på en lång rad händelser. Det som händer efteråt är en konsekvens eller en följd, och sambandet kallas orsak och verkan.',
               'ja': '{誘発|ゆうはつ}されたことが、{次々|つぎつぎ}に{起|お}こる{出来事|できごと}の{始|はじ}まりになることもあります。そのあとに{起|お}こることは「konsekvens」や「följd（{結果|けっか}）」で、その{関係|かんけい}は「orsak och verkan（{原因|げんいん}と{結果|けっか}）」と{呼|よ}ばれます。'},
    synonyms=[{'senseId': 's.kedjereaktion.1', 'relation': 'related'}, {'senseId': 's.kedjereaktion.2', 'relation': 'related'}])
fix('s.bieffekt.1', usageNote={'sv': 'Om medicin säger man oftast inte bieffekt. Där används ett eget ord.',
                               'ja': '{薬|くすり}の{副作用|ふくさよう}には、ふつう「bieffekt」ではなく{別|べつ}の{言葉|ことば}（biverkning）を{使|つか}います。'},
    synonyms=[{'senseId': 's.biverkning.1', 'relation': 'related'}])
fix('s.ond-cirkel.1', examples=[{'sv': 'Att sova dåligt och vara stressad kan bli en ond cirkel.', 'ja': 'よく{眠|ねむ}れないこととストレスは、{悪循環|あくじゅんかん}になることがあります。'},
                                {'sv': 'Det är svårt att bryta en ond cirkel.', 'ja': '{悪循環|あくじゅんかん}を{断|た}ち{切|き}るのは{難|むずか}しいです。'}])
fix('s.vackla.1', explanation={'sv': 'Den som vacklar är inte längre lika säker på sin åsikt eller sitt beslut som förut. Ordet betyder också att gå så att man nästan ramlar, och bilden är densamma: åsikten står inte stadigt längre. Tvivel är känslan, och man vacklar när tvivlet växer.',
                               'ja': '{揺|ゆ}らいでいる{人|ひと}は、{自分|じぶん}の{意見|いけん}や{決定|けってい}に、{前|まえ}ほど{確信|かくしん}がありません。この{言葉|ことば}には「{倒|たお}れそうになりながら{歩|ある}く」という{意味|いみ}もあり、イメージは{同|おな}じで、{意見|いけん}がしっかり{立|た}っていない{状態|じょうたい}です。「tvivel（{疑|うたが}い）」は{気持|きも}ちで、その{疑|うたが}いが{大|おお}きくなると「vackla」します。'})
fix('s.vackla.2', defSv='Gå som om man nästan ska ramla.')

reading = ('Trädet på gården', [
 'I Saras hus har föreningen ett möte. Frågan är om de ska ta ner det stora trädet på gården. Per, som leder mötet, tycker att trädet är för stort. Sara håller med. – Jag får ingen sol, så jag sitter inne mer. Då mår jag sämre och orkar inte gå ut. Det är en ond cirkel.',
 'Men Kenji säger emot. – Trädet ger skugga på sommaren, och fåglarna bor där. Han får medhåll från flera grannar. – Du har en poäng, svarar Per. Men trädet tar allt ljus. Kenji medger att det är mörkt i lägenheterna närmast trädet.',
 'Maria säger att frågan om trädet har utlöst ett stort bråk i huset. – Men det finns en bra bieffekt, säger hon. Vi pratar mer med varandra nu än förut.',
 'Sedan föreslår Maria att de klipper några grenar i stället för att ta ner hela trädet. Flera grannar säger att det ligger något i det. Till och med Per börjar vackla. – Jag kanske hade fel, säger han.',
 'Men åsikterna går isär, och de bestämmer att prata mer om saken på nästa möte.',
 ], [
  ch('q1', 'detail', 'Vad handlar mötet om?', ['Om de ska ta ner trädet på gården', 'Om de ska måla huset', 'Om de ska bygga nya balkonger', 'Om de ska köpa en ny bil'],
     'Frågan är om de ska ta ner det stora trädet på gården.', '{庭|にわ}の{大|おお}きな{木|き}を{切|き}るかどうかが{議題|ぎだい}です。'),
  ch('q2', 'usage', 'Varför säger Sara att det är en ond cirkel?', ['Hon mår sämre inne och orkar då inte gå ut.', 'Trädet växer runt i en cirkel.', 'Mötet tar aldrig slut.', 'Hon tycker om att vara inne.'],
     'Då mår jag sämre och orkar inte gå ut.', '{家|いえ}の{中|なか}にいると{気分|きぶん}が{悪|わる}くなり、ますます{外|そと}に{出|で}られなくなる、という{悪循環|あくじゅんかん}です。'),
  ch('q3', 'usage', 'Vad betyder det att Kenji får medhåll?', ['Flera grannar håller med honom.', 'Ingen håller med honom.', 'Han ändrar sig.', 'Per blir arg på honom.'],
     'Han får medhåll från flera grannar.', '{何人|なんにん}かの{隣人|りんじん}がケンジに{賛成|さんせい}しています。'),
  tf('q4', 'detail', 'Maria vill ta ner hela trädet.', False,
     'Sedan föreslår Maria att de klipper några grenar i stället för att ta ner hela trädet.', 'マリアは、{木|き}を{全部|ぜんぶ}{切|き}るのではなく、{枝|えだ}を{何本|なんぼん}か{切|き}ることを{提案|ていあん}します。'),
  tf('q5', 'inference', 'Föreningen har bestämt sig för att ta ner trädet.', False,
     'Men åsikterna går isär, och de bestämmer att prata mer om saken på nästa möte.', '{意見|いけん}はまだ{分|わ}かれていて、{次|つぎ}の{会議|かいぎ}でまた{話|はな}し{合|あ}うことになりました。'),
 ])
conv = ('Ni pratar om hur man håller med och säger emot i en diskussion.',
 ['Hur säger du att du håller med någon bara delvis?', 'Är det lätt för dig att medge att du har haft fel?',
  'Har du varit med om ett möte där åsikterna gick isär? Vad hände?', 'Hur säger man emot någon på ett vänligt sätt på japanska?'])
v2(120, 'halla-med-och-saga-emot', 'Hålla med och säga emot', '{賛成|さんせい}と{反論|はんろん}',
   'Lär dig hålla med, säga emot och medge att någon har rätt i en diskussion, och förklara vad något leder till.',
   '{話|はな}し{合|あ}いで{賛成|さんせい}したり、{反論|はんろん}したり、{相手|あいて}が{正|ただ}しいと{認|みと}めたりでき、{何|なに}が{何|なに}につながるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['samtal', 'åsikter', 'kommunikation'])
