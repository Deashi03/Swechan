import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.tryckimpregnerad.1', examples=[
 {'sv': 'Vi köpte tryckimpregnerade brädor till altanen.', 'ja': 'テラス{用|よう}に、{防腐剤|ぼうふざい}を{加圧注入|かあつちゅうにゅう}した{板|いた}を{買|か}いました。'},
 {'sv': 'Staketet är byggt av tryckimpregnerat trä.', 'ja': 'その{柵|さく}は、{防腐剤|ぼうふざい}を{加圧注入|かあつちゅうにゅう}した{木材|もくざい}でできています。'}],
 explanation={'sv': 'Tryckimpregnerat trä har fått ett medel som skyddar det, så att det inte ruttnar. Det är ofta lite grönt eller brunt och används utomhus, till exempel till altaner och staket. Förr innehöll medlet ofta giftiga ämnen, och därför får man inte elda tryckimpregnerat trä, utan ska lämna det på återvinningscentralen.',
  'ja': '{加圧注入|かあつちゅうにゅう}した{木材|もくざい}には、{腐|くさ}らないように{守|まも}る{薬|くすり}が{入|はい}っています。{少|すこ}し{緑色|みどりいろ}か{茶色|ちゃいろ}をしていることが{多|おお}く、テラスや{柵|さく}など{屋外|おくがい}で{使|つか}われます。{昔|むかし}の{薬|くすり}には{有毒|ゆうどく}な{物質|ぶっしつ}が{入|はい}っていることが{多|おお}かったので、{燃|も}やしてはいけません。リサイクルセンターに{持|も}っていきます。'})
fix('s.betong.1', defSv='Ett hårt grått byggmaterial som man gör av sand, sten, vatten och ett grått pulver som binder ihop allt.',
 defJa='{砂|すな}、{石|いし}、{水|みず}と、それらを{固|かた}める{灰色|はいいろ}の{粉|こな}（セメント）から{作|つく}る、{硬|かた}い{灰色|はいいろ}の{建築材料|けんちくざいりょう}。')
fix('s.natursten.1', explanation={
 'sv': 'Natursten är till exempel kalksten och marmor. Den är dyr men håller i hundratals år, och därför finns den i gamla kyrkor och slott. Motsatsen är material som människor har tillverkat, som betong och tegel. I dag används natursten mest till golv, trappor, köksbänkar och murar i trädgården.',
 'ja': '{天然石|てんねんせき}には、たとえば{石灰岩|せっかいがん}や{大理石|だいりせき}があります。{値段|ねだん}は{高|たか}いですが{何百年|なんびゃくねん}ももつので、{古|ふる}い{教会|きょうかい}や{城|しろ}に{使|つか}われています。{反対|はんたい}は、コンクリートやれんがのように{人|ひと}が{作|つく}った{材料|ざいりょう}です。{今|いま}では{主|おも}に{床|ゆか}、{階段|かいだん}、キッチンカウンター、{庭|にわ}の{石垣|いしがき}に{使|つか}われます。'})
fix('s.bruk.3', explanation={
 'sv': 'Bruk kallas ofta murbruk. Man blandar det med vatten och lägger det mellan stenarna med en murslev. När bruket torkar blir det hårt och håller ihop muren. Bruk som läggs på utsidan av en vägg för att göra den slät kallas puts. Ordet bruk har också helt andra betydelser: att något används (vara i bruk) och ett gammalt industrisamhälle.',
 'ja': '「bruk」は「murbruk」ともよく{言|い}います。{水|みず}と{混|ま}ぜて、こてで{石|いし}の{間|あいだ}に{塗|ぬ}ります。{乾|かわ}くと{硬|かた}くなり、{石垣|いしがき}や{壁|かべ}をまとめます。{壁|かべ}の{外側|そとがわ}に{塗|ぬ}って{表面|ひょうめん}をなめらかにするものは「puts」と{呼|よ}びます。「bruk」には、{使|つか}われていること（vara i bruk）や、{昔|むかし}の{工業|こうぎょう}の{村|むら}という、まったく{違|ちが}う{意味|いみ}もあります。'})
fix('s.återbruk.1', explanation={
 'sv': 'Vid återbruk använder man till exempel gamla tegelstenar, dörrar, fönster och trä i ett nytt bygge. Skillnaden mot återvinning är att man inte smälter ner eller mal sönder materialet, utan använder saken som den är. Återbruk är bättre för klimatet än både nya material och återvinning. Ordet används också om en butik: Jag köpte dörren på återbruket.',
 'ja': 'リユースでは、たとえば{古|ふる}いれんが、ドア、{窓|まど}、{木材|もくざい}を{新|あたら}しい{建物|たてもの}に{使|つか}います。リサイクルとの{違|ちが}いは、{材料|ざいりょう}を{溶|と}かしたり{砕|くだ}いたりせず、そのままの{形|かたち}で{使|つか}うことです。リユースは、{新|あたら}しい{材料|ざいりょう}やリサイクルよりも{気候|きこう}にやさしいです。「Jag köpte dörren på återbruket（ドアはリユースの{店|みせ}で{買|か}った）」のように、{店|みせ}のことも{指|さ}します。'})
reading = ('Att välja material', [
 'Vilket byggmaterial man väljer beror på vad det ska användas till, vad det kostar och hur länge det ska hålla. De vanligaste materialen i svenska hus är trä, betong, tegel och sten. Varje material har sina fördelar och nackdelar.',
 'Trä är lätt att arbeta med och inte så dyrt, och därför är de flesta villor i Sverige byggda av trä. Men trä är brännbart, och det kan ruttna om det är blött länge. Därför använder man tryckimpregnerat trä utomhus, till exempel till altaner och staket. Det har fått ett medel långt in i träet som skyddar det. Inomhus används ofta spånskivor, som görs av små bitar av trä som har limmats och pressats ihop. De är billiga men tål inte vatten.',
 'Betong är ett hårt och starkt material som inte brinner. Man använder det till exempel i grunder, i bjälklag och i höga hus. Lättbetong är en lätt sorts betong med många små hål med luft. Den säljs i stora block som är lätta att bära och att såga i. Luften gör att lättbetong isolerar ganska bra, men den är inte lika stark som vanlig betong.',
 'Natursten är sten från berget, till exempel marmor och kalksten. Den är dyr men kan hålla i hundratals år. När man murar en vägg eller en mur lägger man stenarna eller tegelstenarna en i taget, med bruk mellan dem. Bruket är en blandning av bland annat sand och vatten. När det torkar blir det hårt och håller ihop muren.',
 'Att bygga ger mycket skräp och påverkar klimatet. Ett sätt att minska det är återbruk: man använder gamla dörrar, fönster, tegelstenar och trä en gång till, utan att först göra om dem till nytt material. I många kommuner finns det i dag butiker där man kan köpa byggmaterial från återbruk.'],
 [ch('q1', 'detail', 'Var använder man tryckimpregnerat trä?', ['Utomhus, till exempel till altaner', 'Inomhus i köket', 'I bjälklag i höga hus', 'I bruket mellan stenarna'],
     'Därför använder man tryckimpregnerat trä utomhus, till exempel till altaner och staket.', '{防腐剤|ぼうふざい}を{加圧注入|かあつちゅうにゅう}した{木材|もくざい}は、テラスや{柵|さく}など{屋外|おくがい}で{使|つか}います。'),
  tf('q2', 'detail', 'Spånskivor tål vatten bra.', False,
     'De är billiga men tål inte vatten.', 'パーティクルボードは{安|やす}いですが、{水|みず}に{弱|よわ}いです。'),
  ch('q3', 'usage', 'Vilket ord passar? Han ska … en mur av sten i trädgården.', ['mura', 'lackera', 'installera', 'glasa in'],
     'När man murar en vägg eller en mur lägger man stenarna eller tegelstenarna en i taget, med bruk mellan dem.', '「mura」は、{石|いし}やれんがの{間|あいだ}にモルタルを{入|い}れながら{壁|かべ}や{塀|へい}を{作|つく}ることです。'),
  tf('q4', 'inference', 'En vägg av lättbetong bär mer än en lika tjock vägg av vanlig betong.', False,
     'Luften gör att lättbetong isolerar ganska bra, men den är inte lika stark som vanlig betong.', '{軽量気泡|けいりょうきほう}コンクリートは{普通|ふつう}のコンクリートほど{強|つよ}くないので、より{多|おお}くを{支|ささ}えることはできません。'),
  ch('q5', 'inference', 'Vad skiljer återbruk från att göra nytt material av gamla saker?', ['Vid återbruk används saken som den är', 'Vid återbruk smälter man ner saken', 'Återbruk gäller bara natursten', 'Återbruk är sämre för klimatet'],
     'Ett sätt att minska det är återbruk: man använder gamla dörrar, fönster, tegelstenar och trä en gång till, utan att först göra om dem till nytt material.', 'リユースでは、{古|ふる}いドアや{窓|まど}などを{新|あたら}しい{材料|ざいりょう}に{作|つく}り{直|なお}さず、そのまま{使|つか}います。')])
conv = ('Ni pratar om material i hus och möbler.',
 ['Vilket material är vanligast i hus där du kommer ifrån?', 'Vad är dina möbler gjorda av?',
  'Har du köpt något begagnat till ditt hem? Vad?', 'Vilket material skulle du välja om du byggde ett eget hus? Varför?'])
fd(59, 'byggmaterial', 'Byggmaterial', '{建築資材|けんちくしざい}',
   'Lär dig jämföra de vanligaste materialen i svenska hus, förklara vad de passar till och hur man kan bygga med mindre skräp.',
   'スウェーデンの{家|いえ}でよく{使|つか}われる{材料|ざいりょう}を{比|くら}べ、それぞれ{何|なに}に{向|む}いているか、そしてごみを{減|へ}らして{建|た}てるにはどうすればよいかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['byggteknik', 'material'])
