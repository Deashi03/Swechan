import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.producent.3', defSv='En person som leder arbetet när man gör en skiva, en film eller något annat på tv.')
fix('s.efterfråga.1', examples=[
    {'sv': 'Kunderna efterfrågar mer mat utan kött.', 'ja': '{客|きゃく}は{肉|にく}を{使|つか}わない{料理|りょうり}をもっと{求|もと}めています。'},
    {'sv': 'Det här är en av de mest efterfrågade bilarna i Sverige.', 'ja': 'これはスウェーデンでもっとも{需要|じゅよう}のある{車|くるま}の{一|ひと}つです。'}])
fix('s.stiga.1', examples=[{'sv': 'Priset på smör steg mycket förra året.', 'ja': '{去年|きょねん}はバターの{値段|ねだん}が{大|おお}きく{上|あ}がりました。'}])
fix('s.bristvara.1', examples=[{'sv': 'Efter den torra sommaren blev potatis en bristvara.', 'ja': '{雨|あめ}の{少|すく}ない{夏|なつ}の{後|あと}、じゃがいもが{品不足|しなぶそく}になりました。'}])
reading = ('Varför ändras priserna?', [
 'I ekonomi är en marknad inte en plats med bord och tält. Det är alla som köper och säljer en viss sorts vara eller tjänst, och den handel som sker mellan dem. Man talar till exempel om marknaden för bostäder eller marknaden för kaffe. På marknaden möts producenter, som tillverkar eller odlar varor, och konsumenter, som köper dem.',
 'I en marknadsekonomi bestämmer inte staten vad varorna ska kosta. Det gör köpare och säljare själva. Det pris som de kommer fram till kallas marknadspris. Två saker styr det: utbudet och efterfrågan. Utbudet är hur mycket av en vara som finns att köpa. Efterfrågan är hur mycket människor vill köpa.',
 'Ta jordgubbar som exempel. I juli odlar många producenter jordgubbar, och utbudet är stort. Då blir priset lågt. I december finns det nästan inga svenska jordgubbar, men en del konsumenter efterfrågar dem ändå. Då är priset mycket högre.',
 'När efterfrågan är större än utbudet brukar priset stiga. Om det finns för lite av en vara blir den en bristvara, och det kan vara svårt att få tag på den. Det kan till exempel hända när många människor blir oroliga och köper mer än de behöver.',
 'Ett högt pris ger också producenterna en signal. Om de kan få mycket pengar för en vara vill fler börja tillverka den. Då blir utbudet större, och priset sjunker igen. På så sätt hittar marknaden ofta en balans mellan utbud och efterfrågan.'],
 [ch('q1', 'detail', 'Vad är en marknad i ekonomi, enligt texten?', ['Alla som köper och säljer en viss sorts vara', 'En plats med bord och tält', 'Ett företag som odlar jordgubbar', 'Ett pris som staten bestämmer'],
     'Det är alla som köper och säljer en viss sorts vara eller tjänst, och den handel som sker mellan dem.', '{経済|けいざい}での{市場|しじょう}とは、ある{種類|しゅるい}の{商品|しょうひん}やサービスを{買|か}う{人|ひと}と{売|う}る{人|ひと}の{全体|ぜんたい}と、その{取引|とりひき}のことです。'),
  tf('q2', 'detail', 'I en marknadsekonomi bestämmer staten vad varorna ska kosta.', False,
     'I en marknadsekonomi bestämmer inte staten vad varorna ska kosta.', '{市場経済|しじょうけいざい}では、{値段|ねだん}を{決|き}めるのは{国|くに}ではなく、{買|か}い{手|て}と{売|う}り{手|て}です。'),
  ch('q3', 'usage', 'Vilket ord passar? På vintern … många kunder varma kläder.', ['efterfrågar', 'stiger', 'odlar', 'sjunker'],
     'I december finns det nästan inga svenska jordgubbar, men en del konsumenter efterfrågar dem ändå.', '「efterfråga」は「（{客|きゃく}が）{求|もと}める、{買|か}いたがる」という{意味|いみ}なので、{冬|ふゆ}に{暖|あたた}かい{服|ふく}を{求|もと}める{文|ぶん}に{合|あ}います。'),
  tf('q4', 'inference', 'Svenska jordgubbar är billigare i juli än i december.', True,
     'I juli odlar många producenter jordgubbar, och utbudet är stort.', '7{月|がつ}は{供給|きょうきゅう}が{多|おお}いので{安|やす}く、12{月|がつ}はほとんどないので{高|たか}くなります。'),
  ch('q5', 'inference', 'Vad händer ofta när producenter kan få mycket betalt för en vara?', ['Fler börjar tillverka den, och priset sjunker', 'Varan blir en bristvara', 'Staten bestämmer ett nytt pris', 'Konsumenterna slutar köpa den'],
     'Om de kan få mycket pengar för en vara vill fler börja tillverka den.', 'もうかる{商品|しょうひん}は{作|つく}る{人|ひと}が{増|ふ}え、{供給|きょうきゅう}が{増|ふ}えて{値段|ねだん}が{下|さ}がります。')])
conv = ('Ni pratar om priser som ändras i vardagen.',
 ['Vilka varor är billigare under en viss del av året där du bor?', 'Har du varit med om att en vara blev en bristvara? Vad hände?',
  'Varför tror du att efterfrågan på vissa varor ökar så snabbt?', 'Finns det varor som staten borde bestämma priset på? Varför?'])
fo(20, 'utbud-och-efterfragan', 'Utbud och efterfrågan', '{供給|きょうきゅう}と{需要|じゅよう}',
   'Lär dig förklara hur priser bildas på en marknad och varför de stiger och sjunker när människor vill köpa mer eller mindre.',
   '{市場|しじょう}で{値段|ねだん}がどのように{決|き}まり、{人|ひと}びとが{買|か}いたい{量|りょう}が{変|か}わると{値段|ねだん}がなぜ{上|あ}がったり{下|さ}がったりするのかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['ekonomi', 'marknad'])
