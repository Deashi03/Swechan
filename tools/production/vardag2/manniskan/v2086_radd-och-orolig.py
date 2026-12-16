import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.fobi.1', explanation={'sv': 'En fobi är en rädsla som är mycket starkare än vanligt och som kan göra att man undviker vissa saker helt. Många har fobi för spindlar, ormar, höjder, att flyga eller att vara i små rum. Man säger att man har fobi för något. En fobi går ofta att behandla, och vården kan hjälpa till.',
    'ja': '「fobi」は、ふつうよりずっと{強|つよ}い{恐怖|きょうふ}で、そのせいで{特定|とくてい}のことをまったく{避|さ}けてしまうこともあります。クモ・ヘビ・{高|たか}い{所|ところ}・{飛行機|ひこうき}・{狭|せま}い{部屋|へや}などへの{恐怖症|きょうふしょう}がよくあります。「ha fobi för ～（～{恐怖症|きょうふしょう}だ）」と{言|い}います。{治療|ちりょう}できることが{多|おお}く、{医療機関|いりょうきかん}が{手助|てだす}けしてくれます。'},
    usageNote={'sv': 'En fobi gäller något särskilt och kan styra hur man lever. Höjdrädd är man när man är rädd för höjder, och livrädd beskriver en stark rädsla just nu.',
    'ja': '「fobi」は{特定|とくてい}のものについての{恐怖|きょうふ}で、{生活|せいかつ}に{影響|えいきょう}することがあります。「höjdrädd」は{高|たか}いところが{怖|こわ}いこと、「livrädd」は{今|いま}とても{怖|こわ}いことです。'},
    synonyms=[{'senseId': 's.skräck.1', 'relation': 'near'}])
fix('s.ångest.1', usageNote={'sv': 'Ångest kan komma utan att man vet varför och kan sitta kvar länge. Livrädd är man för något bestämt, och panik är när rädslan blir så stark att man inte kan tänka.',
    'ja': '「ångest」は{理由|りゆう}がわからずに{起|お}こり、{長|なが}く{続|つづ}くことがあります。「livrädd」は{特定|とくてい}のものが{怖|こわ}いこと、「panik」は{怖|こわ}さが{強|つよ}すぎて{考|かんが}えられなくなることです。'},
    synonyms=[{'senseId': 's.skräck.1', 'relation': 'near'}])

reading = ('Resan till Japan', [
 'Karin och hennes dotter Ida ska resa till Japan i sommar. När Ida får höra det börjar hon hoppa av glädje. Men Karin har fobi för att flyga, och hon gruvar sig redan i mars.',
 'Karin har alltid varit lite ängslig av sig. Hon tänker på allt som kan gå fel. Hennes man Jonas ser bekymrad ut när hon inte kan sova. – Du behöver inte åka om du inte vill, säger han.',
 'Men Karin vill inte låta rädslan bestämma. Hon går till vårdcentralen och får hjälp. Hon lär sig vad hon kan göra när ångesten kommer: andas lugnt, räkna till tio och tänka på något trevligt.',
 'På planet går det bra i flera timmar. Sedan börjar planet skaka. Det skrämmer Karin, och hon får panik. Hon är livrädd och håller hårt i stolen.',
 'Ida tar hennes hand. – Mamma, andas lugnt, säger hon. Kvinnan bredvid försöker också lugna ner henne. – Det är bara vinden, det är helt normalt, säger hon. Efter några minuter är allt lugnt igen, och Karin kan andas.',
 ], [
  ch('q1', 'detail', 'Vad gör Ida när hon får höra om resan?', ['Hon hoppar av glädje.', 'Hon börjar gråta.', 'Hon blir arg.', 'Hon säger ingenting.'],
     'När Ida får höra det börjar hon hoppa av glädje.', 'イーダは{旅行|りょこう}のことを{聞|き}いて、{跳|と}び{上|あ}がって{喜|よろこ}びます。'),
  ch('q2', 'usage', 'Vad betyder det att Karin ”gruvar sig” redan i mars?', ['Hon är orolig för resan långt innan.', 'Hon packar sin väska.', 'Hon ser fram emot resan.', 'Hon köper biljetter.'],
     'Men Karin har fobi för att flyga, och hon gruvar sig redan i mars.', 'カリンは{飛行機|ひこうき}が{怖|こわ}くて、3{月|がつ}からもう{旅行|りょこう}のことを{憂|ゆう}うつに{思|おも}っています。'),
  tf('q3', 'detail', 'Karin får hjälp på vårdcentralen.', True,
     'Hon går till vårdcentralen och får hjälp.', 'カリンは{医療|いりょう}センターに{行|い}って{助|たす}けてもらいます。'),
  ch('q4', 'detail', 'Vad får Karin panik av?', ['Planet börjar skaka.', 'Hon tappar sin väska.', 'Ida försvinner.', 'Maten är kall.'],
     'Sedan börjar planet skaka.', '{飛行機|ひこうき}が{揺|ゆ}れ{始|はじ}めたので、カリンはパニックになりました。'),
  tf('q5', 'inference', 'Karin lugnar sig efter en stund.', True,
     'Efter några minuter är allt lugnt igen, och Karin kan andas.', '{数分後|すうふんご}には{落|お}ち{着|つ}いて、カリンはまた{息|いき}ができるようになりました。'),
 ])
conv = ('Ni pratar om rädsla och oro och om vad man kan göra åt dem.',
 ['Är du rädd för något särskilt, till exempel att flyga eller spindlar?', 'Vad brukar du gruva dig för?', 'Vad gör du för att lugna ner dig när du är orolig?', 'Hur kan man hjälpa någon som får panik?'])
v2(86, 'radd-och-orolig', 'Rädd och orolig', '{怖|こわ}がることと{心配|しんぱい}すること',
   'Lär dig beskriva olika sorters rädsla och oro och säga vad som hjälper när man är rädd.',
   'いろいろな{怖|こわ}さや{心配|しんぱい}を{説明|せつめい}し、{怖|こわ}いときに{何|なに}が{役|やく}に{立|た}つかを{言|い}えるようになります。',
   'B2', reading, conv, tags=['vardag', 'känslor', 'resor'])
