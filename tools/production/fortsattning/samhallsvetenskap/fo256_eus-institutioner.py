import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
reading = ('När EU gör avtal', [
 'Inom EU finns frihandel. Varor kan säljas mellan medlemsländerna utan tullar. EU gör också avtal med länder utanför unionen, och då är EU en avtalspart för alla medlemsländer tillsammans.',
 'Ett exempel är handelsavtalet mellan EU och Japan. Ledare från EU och Japan undertecknade avtalet i Tokyo 2018, och det började gälla 2019. Sedan dess har tullarna på många varor blivit lägre eller försvunnit helt.',
 'När ministrar har undertecknat ett avtal är det ändå inte bindande direkt. Först måste varje avtalspart ratificera det, alltså godkänna det på det sätt som landets lagar säger. I Sverige ska riksdagen godkänna viktiga avtal innan regeringen gör det.',
 'Ett land som går med i ett avtal lovar att följa det. Man säger att landet åtar sig att följa reglerna. Det som landet har lovat kallas ett åtagande. Om landet inte gör det som det har lovat, bryter det mot avtalet.',
 'En konvention är ett avtal som många länder kan gå med i. Ett känt exempel är FN:s konvention om barnets rättigheter. Sverige har lovat att följa den, och sedan 2020 är den också svensk lag.'],
 [ch('q1', 'detail', 'Vad gäller för varor som säljs mellan EU:s medlemsländer?', ['De säljs utan tullar', 'De kräver ett nytt avtal varje år', 'De får bara säljas till Japan', 'De måste godkännas av FN'],
     'Varor kan säljas mellan medlemsländerna utan tullar.', 'EUの{加盟国|かめいこく}の{間|あいだ}では、{関税|かんぜい}なしで{品物|しなもの}を{売|う}ることができます。'),
  tf('q2', 'detail', 'Handelsavtalet mellan EU och Japan började gälla 2019.', True,
     'Ledare från EU och Japan undertecknade avtalet i Tokyo 2018, och det började gälla 2019.', '{協定|きょうてい}は2018{年|ねん}に{署名|しょめい}され、2019{年|ねん}に{発効|はっこう}しました。'),
  ch('q3', 'usage', 'Vad betyder det att ratificera ett avtal?', ['Att slutligt godkänna det', 'Att skriva det för första gången', 'Att bryta mot det', 'Att säga upp det'],
     'Först måste varje avtalspart ratificera det, alltså godkänna det på det sätt som landets lagar säger.', '「ratificera」とは、{国|くに}の{法律|ほうりつ}が{定|さだ}める{方法|ほうほう}で{協定|きょうてい}を{最終的|さいしゅうてき}に{承認|しょうにん}することです。'),
  tf('q4', 'inference', 'Ett avtal är bindande så snart ministrarna har undertecknat det.', False,
     'När ministrar har undertecknat ett avtal är det ändå inte bindande direkt.', '{大臣|だいじん}が{署名|しょめい}しても、{協定|きょうてい}はすぐには{拘束力|こうそくりょく}を{持|も}ちません。'),
  ch('q5', 'detail', 'Vad kallas det som ett land har lovat i ett avtal?', ['Ett åtagande', 'En avtalspart', 'En tull', 'En frihandel'],
     'Det som landet har lovat kallas ett åtagande.', '{国|くに}が{約束|やくそく}したことは「åtagande」と{呼|よ}ばれます。')])
conv = ('Du och en vän pratar om varor från Japan som har blivit billigare i Sverige.',
 ['Vilka varor från andra länder köper du ofta?', 'Är frihandel alltid bra? Vad kan vara problemet?',
  'Varför tror du att riksdagen ska godkänna viktiga avtal?', 'Vad borde ett land göra om ett annat land inte följer ett avtal?'])
fo(256, 'eus-institutioner', 'EU:s institutioner', 'EUの{機関|きかん}',
   'Lär dig förklara hur EU och andra länder gör avtal med varandra, från undertecknande till ratificering, och vad länderna åtar sig.',
   'EUとほかの{国|くに}がどのように{協定|きょうてい}を{結|むす}ぶか、{署名|しょめい}から{批准|ひじゅん}までの{流|なが}れと、{国|くに}が{何|なに}を{約束|やくそく}するかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['politik', 'EU', 'internationellt'],
   factSources=[('Handelsavtalet EU–Japan undertecknades i Tokyo 2018 och trädde i kraft 2019', 'Europeiska kommissionen / Kommerskollegium', 'aldrig'),
                ('Barnkonventionen är svensk lag sedan 2020', 'Lag (2018:1197) om Förenta nationernas konvention om barnets rättigheter', 'aldrig')])
