import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.tandvärk.1', examples=[{'sv': 'Jag har haft tandvärk i tre dagar.', 'ja': '3{日間|にちかん}{歯|は}が{痛|いた}いです。'}])
fix('s.visdomstand.1', examples=[{'sv': 'Hon fick ta bort en visdomstand.', 'ja': '{彼女|かのじょ}は{親知|おやし}らずを1{本|ぽん}{抜|ぬ}きました。'}])
fix('s.tandköttsinflammation.1', defSv='När tandköttet blir rött och tjockt och blöder lätt.',
    explanation={
    'sv': 'Tandköttsinflammation kommer av bakterier som sitter kvar vid tänderna när man inte borstar ordentligt. Tandköttet blir rött och tjockt och blöder när man borstar. Det gör sällan ont, men det är viktigt att borsta och använda tandtråd, för annars kan problemet bli värre och tänderna kan till slut sitta löst.',
    'ja': '{歯肉炎|しにくえん}は、きちんと{歯|は}をみがかないと{歯|は}のまわりに{残|のこ}る{細菌|さいきん}が{原因|げんいん}で{起|お}こります。{歯茎|はぐき}が{赤|あか}く{腫|は}れて、みがくと{血|ち}が{出|で}ます。{痛|いた}むことはあまりありませんが、{歯|は}みがきとデンタルフロスが{大切|たいせつ}です。そうしないと{悪|わる}くなり、{最後|さいご}には{歯|は}がぐらぐらすることもあります。'})
fix('s.rotfyllning.1', explanation={
    'sv': 'En rotfyllning behövs när ett hål i tanden har blivit så stort att bakterier har kommit in i det mjuka inne i tanden. Tandläkaren tar bort det sjuka, gör rent inne i tanden och fyller den. Behandlingen kan ta lång tid, men man får medicin så att det inte gör ont.',
    'ja': '{根管治療|こんかんちりょう}は、{虫歯|むしば}が{大|おお}きくなって、{細菌|さいきん}が{歯|は}の{中|なか}の{柔|やわ}らかい{部分|ぶぶん}まで{入|はい}ってしまったときに{必要|ひつよう}になります。{歯医者|はいしゃ}は{悪|わる}い{部分|ぶぶん}を{取|と}り{除|のぞ}き、{歯|は}の{中|なか}をきれいにして{詰|つ}めます。{時間|じかん}がかかることもありますが、{痛|いた}くないように{薬|くすり}を{使|つか}います。'})
reading = ('Kenji går till tandläkaren', [
 'Kenji har tandvårdsrädsla. Han har inte varit hos tandläkaren på fem år. Men nu har han haft tandvärk i en vecka, och han får ilningar när han dricker kallt vatten. Han ringer till tandvården och får en tid samma dag.',
 'Tandsköterskan säger hej och ger honom ett glas vatten. Kenji berättar att han är rädd. – Det är bra att du säger det, svarar tandläkaren. Vi tar det lugnt och förklarar allt vi gör.',
 'Tandläkaren tittar och säger att Kenji har ett stort hål i en tand. Bakterierna har kommit långt in. – Du behöver en rotfyllning, men du får medicin, så det gör inte ont. Hon säger också att en visdomstand längst bak behöver tas bort senare.',
 'Två veckor senare träffar Kenji en tandhygienist. Hon tar bort tandsten och visar hur han ska använda tandtråd. – Ditt tandkött blöder lite. Det är en lätt tandköttsinflammation, säger hon. Om du borstar ordentligt och använder tandtråd varje kväll blir det bättre.',
 'När Kenji går hem är han nästan glad. – Det var inte alls så farligt som jag trodde, säger han till sin sambo.',
 ], [
  ch('q1', 'detail', 'Varför ringer Kenji till tandvården?', ['Han har haft tandvärk i en vecka.', 'Han vill byta tandläkare.', 'Han har tappat en tand.', 'Han ska ta bort tandsten.'],
     'Men nu har han haft tandvärk i en vecka, och han får ilningar när han dricker kallt vatten.', '1{週間|しゅうかん}{歯|は}が{痛|いた}くて、{冷|つめ}たい{水|みず}を{飲|の}むとしみるからです。'),
  tf('q2', 'detail', 'Kenji säger inte till tandläkaren att han är rädd.', False,
     'Kenji berättar att han är rädd.', 'ケンジは{怖|こわ}いことを{話|はな}しました。'),
  ch('q3', 'usage', 'Vad gör en tandhygienist enligt texten?', ['Tar bort tandsten och visar hur man använder tandtråd', 'Gör rotfyllningar', 'Tar bort visdomständer', 'Ger patienten ett glas vatten'],
     'Hon tar bort tandsten och visar hur han ska använda tandtråd.', '{歯科衛生士|しかえいせいし}は{歯石|しせき}を{取|と}り、デンタルフロスの{使|つか}い{方|かた}を{教|おし}えます。'),
  tf('q4', 'inference', 'Kenji kan själv göra tandköttsinflammationen bättre.', True,
     'Om du borstar ordentligt och använder tandtråd varje kväll blir det bättre.', 'きちんと{歯|は}をみがいてフロスを{使|つか}えば、よくなると{言|い}われています。'),
  ch('q5', 'inference', 'Hur känner sig Kenji efter besöken?', ['Lättare, det var inte så farligt.', 'Mer rädd än förut.', 'Arg på tandläkaren.', 'Trött och ledsen.'],
     '– Det var inte alls så farligt som jag trodde, säger han till sin sambo.', '{思|おも}っていたほど{怖|こわ}くなかったので、ほっとしています。'),
 ])
conv = ('Ni pratar om tänder och om att gå till tandläkaren.',
 ['Hur ofta går du till tandläkaren?', 'Är du rädd för tandläkaren? Varför eller varför inte?', 'Vad gör du för att ta hand om dina tänder?', 'Är tandvården annorlunda i Japan och i Sverige?'])
v3(153, 'mun-och-tandhalsa', 'Mun- och tandhälsa', '{口|くち}と{歯|は}の{健康|けんこう}',
   'Lär dig berätta hur det känns i tänderna och munnen, förstå vad tandläkaren och tandhygienisten gör och prata om att vara rädd för tandvård.',
   '{歯|は}や{口|くち}の{中|なか}の{感|かん}じを{伝|つた}え、{歯医者|はいしゃ}や{歯科衛生士|しかえいせいし}が{何|なに}をするかを{理解|りかい}し、{歯医者|はいしゃ}が{怖|こわ}いことについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hälsa', 'tandvård', 'kroppen'])
