import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.tjänst-favor.2', usageNote={
    'sv': 'Man skiljer ofta mellan varor, som man kan ta i, och tjänster, som någon gör åt en, till exempel vård, städning eller lektioner.',
    'ja': '{手|て}で{触|さわ}れる「varor（{商品|しょうひん}）」と、{誰|だれ}かが{自分|じぶん}のためにしてくれる「tjänster（サービス）」をよく{区別|くべつ}します。サービスには、たとえば{医療|いりょう}、{掃除|そうじ}、レッスンなどがあります。'})
fix('s.tillverkare.1', examples=[{'sv': 'Tillverkaren lagar cykeln gratis om den går sönder inom två år.', 'ja': '2{年|ねん}{以内|いない}に{壊|こわ}れたら、メーカーが{自転車|じてんしゃ}を{無料|むりょう}で{直|なお}します。'}])
fix('s.leverantör.1', defSv='Ett företag som säljer varor eller tjänster till ett annat företag.',
    defJa='{他|ほか}の{会社|かいしゃ}に{商品|しょうひん}やサービスを{売|う}る{会社|かいしゃ}。')
fix('s.leverera.1', examples=[{'sv': 'De levererar varan i morgon.', 'ja': '{明日|あした}{商品|しょうひん}を{届|とど}けます。'}])

reading = ('Från verkstad till butik', [
 'Karin tillverkar bord och stolar av trä i Dalarna. Hennes företag säljer varor. Hon köper träet från en leverantör i närheten. För Karin är det viktigt att möblerna håller länge.',
 'Karin säljer inte direkt till kunderna. En grossist köper hennes möbler och levererar dem till återförsäljare i hela landet. Där blir de en del av butikernas sortiment. På så sätt kan kunder i hela Sverige köpa Karins stolar.',
 'Det var svårt att prissätta stolarna. Karin räknade på hur mycket trä och tid varje stol kostar. Hon tittade också på vad andra tillverkare tar betalt. Om priset är för högt köper ingen, och om det är för lågt får hon inte in tillräckligt med pengar.',
 'Karins bror Per säljer inga varor. Han säljer en tjänst: han målar hus åt andra. Varje uppdrag är olika. Ibland ska han måla ett kök, ibland ett helt hus. Han utför arbetet hemma hos kunden.',
 'Ibland tar Per hjälp av en person som kan mycket om ekonomi. – Det är skönt att betala för en tjänst som jag inte kan göra själv, säger han. Då har jag mer tid att måla.'],
 [ch('q1', 'detail', 'Var köper Karin sitt trä?', ['Från en leverantör i närheten', 'Från en grossist i Stockholm', 'Från en återförsäljare', 'Från Per'],
     'Hon köper träet från en leverantör i närheten.', 'カリンは{近|ちか}くの{仕入先|しいれさき}から{木材|もくざい}を{買|か}っています。'),
  ch('q2', 'detail', 'Vem levererar Karins möbler till butikerna?', ['En grossist', 'Karin själv', 'Per', 'Kunderna'],
     'En grossist köper hennes möbler och levererar dem till återförsäljare i hela landet.', '{卸売業者|おろしうりぎょうしゃ}がカリンの{家具|かぐ}を{買|か}い、{全国|ぜんこく}の{販売店|はんばいてん}に{届|とど}けます。'),
  ch('q3', 'inference', 'Varför tittade Karin på vad andra tillverkare tar betalt?', ['Så att priset inte blir för högt eller för lågt', 'För att hon ville köpa deras stolar', 'För att grossisten bad henne', 'För att hon ville ändra sitt sortiment'],
     'Om priset är för högt köper ingen, och om det är för lågt får hon inte in tillräckligt med pengar.', '{値段|ねだん}が{高|たか}すぎると{誰|だれ}も{買|か}わず、{安|やす}すぎると{十分|じゅうぶん}なお{金|かね}が{入|はい}らないからです。'),
  tf('q4', 'usage', 'Per säljer en tjänst och inte en vara.', True,
     'Han säljer en tjänst: han målar hus åt andra.', 'ペールは{家|いえ}のペンキ{塗|ぬ}りというサービスを{売|う}っています。{物|もの}ではないので「tjänst」です。'),
  tf('q5', 'detail', 'Kunder i hela Sverige kan köpa Karins stolar.', True,
     'På så sätt kan kunder i hela Sverige köpa Karins stolar.', 'こうして、スウェーデン{中|じゅう}のお{客|きゃく}さんがカリンのいすを{買|か}えます。')])
conv = ('Ni pratar om hur varor kommer från tillverkaren till kunden.',
 ['Vet du var dina kläder eller dina möbler har tillverkats?', 'Vilka tjänster betalar du för i vardagen?',
  'Är det bättre att köpa direkt från tillverkaren? Varför eller varför inte?', 'Hur skulle du prissätta en tjänst som du kan utföra?'])
gk(86, 'fran-tillverkare-till-kund', 'Från tillverkare till kund', 'メーカーからお{客|きゃく}さんへ',
   'Lär dig hur en vara går från tillverkaren via grossist och butik till kunden, hur man sätter ett pris och vad som skiljer en vara från en tjänst.',
   '{商品|しょうひん}がメーカーから{卸売業者|おろしうりぎょうしゃ}と{店|みせ}を{通|とお}ってお{客|きゃく}さんに{届|とど}くまでの{流|なが}れ、{値段|ねだん}のつけ{方|かた}、そして{商品|しょうひん}とサービスの{違|ちが}いを{学|まな}びます。',
   'B1', reading, conv, tags=['ekonomi', 'företagande'])
