import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.kardinal.1', explanation={'sv': 'Det finns mer än 200 kardinaler i världen. De utses av påven och känns igen på sina röda kläder. När en påve har dött samlas kardinalerna i Vatikanen och röstar tills en av dem får tillräckligt många röster. Då kommer det vit rök ur ett rör på taket, och alla vet att det finns en ny påve.',
    'ja': '{枢機卿|すうききょう}は{世界|せかい}に200{人|にん}{以上|いじょう}います。{教皇|きょうこう}によって{任命|にんめい}され、{赤|あか}い{服|ふく}で{見分|みわ}けられます。{教皇|きょうこう}が{亡|な}くなると、{枢機卿|すうききょう}たちはバチカンに{集|あつ}まり、{誰|だれ}かが{十分|じゅうぶん}な{票|ひょう}を{得|え}るまで{投票|とうひょう}をくり{返|かえ}します。{決|き}まると{屋根|やね}の{上|うえ}の{煙突|えんとつ}から{白|しろ}い{煙|けむり}が{上|あ}がり、{新|あたら}しい{教皇|きょうこう}が{選|えら}ばれたことがわかります。'})
fix('s.bikt.1', defSv='När man berättar för en präst om det fel man har gjort, utan att andra hör, för att Gud ska förlåta en.')

reading = ('Från eremiter till Vatikanen', [
 'Kristendomen är nästan 2 000 år gammal. Under de första århundradena skrev kyrkofäderna böcker om Bibeln och om tron. En av de viktigaste var Augustinus från norra Afrika. Kyrkofäderna förklarade bland annat läran om treenigheten: att Gud är en, men samtidigt tre personer.',
 'På 200- och 300-talen flyttade en del kristna i Egypten långt bort från städerna. Där levde de som eremiter, ensamma och långt från andra människor, för att kunna be. Senare började de bo tillsammans, och så växte de första klostren fram.',
 'I dag är katolska kyrkan världens största kristna kyrka. Kyrkans ledare är påven, som bor i Vatikanen, en liten stat mitt i Rom. När en påve dör samlas kardinalerna i Vatikanen och väljer en ny påve. Under påven finns ärkebiskopar, biskopar och präster.',
 'Katolska kyrkan har sju sakrament, till exempel dop och nattvard. Vid nattvarden får de troende en oblat, ett tunt och runt bröd. Den som har gjort något fel kan gå till bikt och berätta det för en präst. Prästen får aldrig berätta för någon annan vad han har hört.',
 'Svenska kyrkan har bara två sakrament, dop och nattvard. Även den har en ärkebiskop, med sin domkyrka i Uppsala. I Sverige finns det också många katoliker, och flera av dem har flyttat hit från andra länder.',
 ], [
 ch('q1', 'detail', 'Var bor påven?', ['I Vatikanen', 'I Uppsala', 'I Egypten', 'I norra Afrika'],
    'Kyrkans ledare är påven, som bor i Vatikanen, en liten stat mitt i Rom.',
    '{教皇|きょうこう}はローマの{中|なか}にある{小|ちい}さな{国|くに}、バチカンに{住|す}んでいます。'),
 ch('q2', 'usage', 'Vad var en eremit?', ['En person som levde ensam för att kunna be', 'En ledare för flera biskopar', 'En präst som lyssnade på bikt', 'En person som valde påven'],
    'Där levde de som eremiter, ensamma och långt från andra människor, för att kunna be.',
    '{隠者|いんじゃ}は、{祈|いの}るために{人々|ひとびと}から{離|はな}れて{一人|ひとり}で{暮|く}らした{人|ひと}です。'),
 tf('q3', 'detail', 'Kardinalerna väljer en ny påve.', True,
    'När en påve dör samlas kardinalerna i Vatikanen och väljer en ny påve.',
    '{教皇|きょうこう}が{亡|な}くなると、{枢機卿|すうききょう}たちがバチカンに{集|あつ}まって{新|あたら}しい{教皇|きょうこう}を{選|えら}びます。'),
 ch('q4', 'inference', 'Vad är en skillnad mellan katolska kyrkan och Svenska kyrkan?', ['Hur många sakrament de har', 'Bara katolska kyrkan har en ärkebiskop', 'Bara katolska kyrkan firar nattvard', 'Bara Svenska kyrkan har dop'],
    'Svenska kyrkan har bara två sakrament, dop och nattvard.',
    'カトリック{教会|きょうかい}の{秘跡|ひせき}は7つですが、スウェーデン{教会|きょうかい}の{聖礼典|せいれいてん}は2つだけです。'),
 tf('q5', 'inference', 'Den som går till bikt kan lita på att prästen inte berättar för andra.', True,
    'Prästen får aldrig berätta för någon annan vad han har hört.',
    '{司祭|しさい}は{告解|こっかい}で{聞|き}いたことをほかの{人|ひと}に{話|はな}してはいけないので、{安心|あんしん}して{話|はな}せます。'),
 ])
conv = ('Ni pratar om kristendomens historia och om kyrkor i dag.',
 ['Varför tror du att en del människor ville leva som eremiter?', 'Vad vet du om katolska kyrkan i ditt land?',
  'Vilka likheter och skillnader ser du mellan olika kristna kyrkor?', 'Har du varit i en kyrka i Sverige? Hur var det?'])
fo(146, 'katolska-kyrkan', 'Katolska kyrkan', 'カトリック{教会|きょうかい}',
   'Lär dig berätta om kristendomens första tid och förklara hur katolska kyrkan är organiserad och vilka heliga handlingar den har.',
   'キリスト{教|きょう}の{初期|しょき}について{話|はな}し、カトリック{教会|きょうかい}の{組織|そしき}と{秘跡|ひせき}を{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['historia', 'religion', 'kristendom'],
   factSources=[('Augustinus (354–430) från Nordafrika är den mest betydande kyrkofadern i väst; de första eremiterna levde i Egypten på 200- och 300-talen.', 'Nationalencyklopedin, artiklarna Augustinus och eremit', 'aldrig'),
    ('Katolska kyrkan har sju sakrament; Svenska kyrkan har två (dop och nattvard). Ärkebiskopen i Svenska kyrkan har sitt säte i Uppsala.', 'Nationalencyklopedin, artikeln sakrament; Svenska kyrkan (svenskakyrkan.se)', 'aldrig')])
