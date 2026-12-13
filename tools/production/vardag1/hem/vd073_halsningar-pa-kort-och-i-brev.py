import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Ingrids julkort', [
 'Varje december skriver Ingrid julkort till sina vänner. Hon tycker inte om att skicka mejl. – Ett handskrivet kort är mer personligt, säger hon.',
 'I år skriver hon också till Naoko, en japansk vän som bodde i Sverige förra året. Hon börjar: ”Kära Naoko! Tack för senast! Det var roligt att ses i somras.”',
 'Hon slutar: ”Många hälsningar och allt gott, Ingrid.” I kuvertet lägger hon också ett vykort med en bild av sin stad.',
 'På kuvertet skriver hon Naokos adress. På sista raden står postnummer och ort. Sin egen adress skriver hon på baksidan, så att man ser vem som är avsändaren.',
 'Sedan går hon till den gula postlådan och postar korten. I januari får hon ett kort från Naoko. ”I Japan skickar man nyårskort i stället”, skriver Naoko.'],
 [ch('q1', 'detail', 'Varför skickar Ingrid inte mejl?', ['Hon tycker att ett handskrivet kort är mer personligt.', 'Hon har ingen dator.', 'Det kostar för mycket.', 'Naoko läser inte mejl.'],
     'Ett handskrivet kort är mer personligt, säger hon.', '{手書|てが}きのカードのほうが{心|こころ}がこもっていると{思|おも}っているからです。'),
  ch('q2', 'usage', 'Varför skriver Ingrid ”Tack för senast”?', ['Hon och Naoko träffades förra gången i somras.', 'Naoko har gett henne en present.', 'Det är jul.', 'Naoko har skrivit till henne först.'],
     'Det var roligt att ses i somras.', '{二人|ふたり}はこの{前|まえ}、{夏|なつ}に{会|あ}ったので、そのお{礼|れい}を{言|い}っています。'),
  tf('q3', 'detail', 'Ingrid skriver postnummer och ort på sista raden.', True,
     'På sista raden står postnummer och ort.', '{最後|さいご}の{行|ぎょう}には{郵便番号|ゆうびんばんごう}と{市町村|しちょうそん}{名|めい}を{書|か}きます。'),
  ch('q4', 'detail', 'Vad skriver Ingrid i slutet av kortet?', ['Många hälsningar och allt gott', 'Kära Naoko', 'Tack för senast', 'Välkommen till Sverige'],
     'Hon slutar: ”Många hälsningar och allt gott, Ingrid.”', 'カードの{最後|さいご}に「Många hälsningar och allt gott（{心|こころ}をこめて、お{元気|げんき}で）」と{書|か}きます。'),
  tf('q5', 'inference', 'Naokos kort är ett nyårskort, inte ett julkort.', True,
     'I Japan skickar man nyårskort i stället, skriver Naoko.', '{日本|にほん}ではクリスマスカードの{代|か}わりに{年賀状|ねんがじょう}を{送|おく}るので、ナオコのカードは{年賀状|ねんがじょう}です。')])
conv = ('Ni pratar om att skicka kort och brev med posten, i Sverige och i Japan.',
 ['Skriver du julkort eller nyårskort? Till vem?', 'När skickade du ett handskrivet brev senast?',
  'Hur börjar och slutar man ett brev på japanska?', 'Skickar du vykort när du reser?'])
vd(73, 'halsningar-pa-kort-och-i-brev', 'Hälsningar på kort och i brev', 'カードや{手紙|てがみ}での{挨拶|あいさつ}',
   'Lär dig skriva ett kort eller brev till en vän: hur man börjar och slutar, och hur man skriver adressen och skickar det.',
   '{友|とも}だちにカードや{手紙|てがみ}を{書|か}けるようになります。{書|か}き{出|だ}しと{結|むす}びの{言葉|ことば}、{住所|じゅうしょ}の{書|か}き{方|かた}と{送|おく}り{方|かた}を{学|まな}びます。',
   'A2', reading, conv, tags=['post', 'skriva'])
