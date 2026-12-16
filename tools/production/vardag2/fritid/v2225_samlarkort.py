import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.begränsad-upplaga.1', defSv='Något som bara görs i ett litet antal, till exempel 500 stycken.',
    defJa='たとえば500{個|こ}など、{決|き}まった{少|すく}ない{数|かず}だけ{作|つく}られるもの。',
    examples=[{'sv': 'Figuren såldes i en begränsad upplaga på 500 stycken.', 'ja': 'そのフィギュアは500{体|たい}の{限定版|げんていばん}として{売|う}られました。'},
              {'sv': 'Kort i begränsad upplaga tar slut fort.', 'ja': '{限定版|げんていばん}のカードはすぐに{売|う}り{切|き}れます。'}],
    explanation={'sv': 'En begränsad upplaga betyder att tillverkaren har bestämt i förväg hur många som ska göras, till exempel 500. När de är slut görs inga fler. Därför blir sådana saker ofta sällsynta och dyra för samlare. Man säger nästan alltid i begränsad upplaga.',
                 'ja': '「begränsad upplaga」は、{作|つく}る{数|かず}（たとえば500{個|こ}）をメーカーが{前|まえ}もって{決|き}めているという{意味|いみ}です。{売|う}り{切|き}れたら、もう{作|つく}られません。そのため、{収集家|しゅうしゅうか}にとって{珍|めずら}しく{高価|こうか}なものになりやすいです。ほとんどいつも「i begränsad upplaga」の{形|かたち}で{使|つか}います。'})
fix('s.autograf.1', usageNote={'sv': 'Man ber om eller skriver en autograf. När man skriver sitt namn under ett avtal säger man inte autograf, utan att man skriver under.',
    'ja': 'サインを「{頼|たの}む（be om）」「{書|か}く（skriva）」と{言|い}います。{契約書|けいやくしょ}に{自分|じぶん}の{名前|なまえ}を{書|か}くときは「autograf」ではなく、「skriva under（{署名|しょめい}する）」と{言|い}います。'})

reading = ('Mias samlarkort', [
 'Mia samlar på samlarkort. Varje lördag går hon till spelbutiken och köper ett boosterpaket för sina egna pengar. Det bästa är att öppna paketet: man vet aldrig vilka kort man får.',
 'Hemma sorterar Mia korten. De vanliga korten lägger hon i en låda. De sällsynta korten skyddar hon med plastfickor och sätter in i en pärm.',
 'I Mias serie finns det 120 kort. Hon har 117 och saknar alltså tre. Kort som hon har två av byter hon med kompisarna i skolan. Hon vill så gärna att serien ska bli komplett.',
 'Mamma Aiko berättar att hon också samlade på kort som barn i Japan. Hon hämtar en gammal låda med nålar och tråd. Under nåldynan ligger några kort från en gammal utgåva, och ett av dem kom i en begränsad upplaga. – Det här kortet ska du vara rädd om, säger hon och ler.',
 'Pappa Erik har bara ett enda samlarkort: ett kort med en autograf av hans favoritspelare i ishockey. I går hände det äntligen: Mia fick tag på ett av de tre korten i ett nytt paket. Nu saknas bara två.',
 ], [
  ch('q1', 'detail', 'Vad köper Mia i spelbutiken varje lördag?', ['Ett boosterpaket', 'En pärm', 'En nåldyna', 'Plastfickor'],
     'Varje lördag går hon till spelbutiken och köper ett boosterpaket för sina egna pengar.', '{毎週|まいしゅう}{土曜日|どようび}、ゲームショップでブースターパックを{買|か}います。'),
  ch('q2', 'detail', 'Var har Mia de sällsynta korten?', ['I plastfickor i en pärm', 'I en låda', 'I skolväskan', 'Under nåldynan'],
     'De sällsynta korten skyddar hon med plastfickor och sätter in i en pärm.', '{珍|めずら}しいカードは{透明|とうめい}なポケットに{入|い}れて、バインダーにとじます。'),
  ch('q3', 'usage', 'Varför är Mias serie inte komplett?', ['Hon saknar tre kort.', 'Hon har för många kort.', 'Korten kommer från en gammal utgåva.', 'Hon har bytt bort alla kort.'],
     'Hon har 117 och saknar alltså tre.', '120{枚|まい}のうち117{枚|まい}しかなく、{三枚|さんまい}{足|た}りないからです。'),
  tf('q4', 'detail', 'Eriks kort har en autograf.', True,
     'Pappa Erik har bara ett enda samlarkort: ett kort med en autograf av hans favoritspelare i ishockey.', 'エリックのカードには、{好|す}きなアイスホッケー{選手|せんしゅ}のサインが{入|はい}っています。'),
  tf('q5', 'inference', 'Efter gårdagens paket saknar Mia fortfarande tre kort.', False,
     'Nu saknas bara två.', '{昨日|きのう}{一枚|いちまい}{手|て}に{入|い}れたので、{足|た}りないのはあと{二枚|にまい}です。'),
 ])
conv = ('Ni pratar om samlarkort och om att samla som barn och som vuxen.',
 ['Samlade du på kort, klistermärken eller något annat när du var barn?', 'Vilka samlarkort är populära i Japan, och vilka känner du till i Sverige?', 'Är det roligare att köpa paket eller att byta kort med andra?', 'Har du något som du ska vara extra rädd om?'])
v2(225, 'samlarkort', 'Samlarkort', 'トレーディングカード',
   'Lär dig prata om att samla: att köpa och öppna paket, skydda och sortera det man samlar och berätta vad som saknas.',
   'コレクションについて、パックを{買|か}って{開|あ}けること、{集|あつ}めたものを{守|まも}って{整理|せいり}すること、{何|なに}が{足|た}りないかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'hobby', 'samlande'])
