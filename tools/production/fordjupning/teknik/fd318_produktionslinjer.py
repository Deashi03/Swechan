import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.distributionscentral.1', explanation={
 'sv': 'En distributionscentral är en viktig plats när varor ska ut till butiker och kunder. Varorna kommer in från leverantörer, stannar en kort tid och skickas sedan ut igen. Ett vanligt lager kan förvara varor länge, medan en distributionscentral handlar om att få varorna att röra sig snabbt. Många stora distributionscentraler ligger nära motorvägar och järnvägar.',
 'ja': '{物流|ぶつりゅう}センターは、{商品|しょうひん}を{店|みせ}や{客|きゃく}に{届|とど}けるうえで{大切|たいせつ}な{場所|ばしょ}です。{商品|しょうひん}は{仕入先|しいれさき}から{届|とど}き、{短|みじか}い{間|あいだ}だけとどまって、また{送|おく}り{出|だ}されます。ふつうの{倉庫|そうこ}は{商品|しょうひん}を{長|なが}く{保管|ほかん}することもありますが、{物流|ぶつりゅう}センターは{商品|しょうひん}をすばやく{動|うご}かすための{場所|ばしょ}です。{大|おお}きな{物流|ぶつりゅう}センターの{多|おお}くは、{高速道路|こうそくどうろ}や{鉄道|てつどう}の{近|ちか}くにあります。'})
reading = ('Från fabrik till butik', [
 'På en produktionslinje byggs en vara steg för steg. Linjen består av flera arbetsstationer, alltså platser där en person eller en maskin gör en bestämd del av arbetet. Vid varje station görs ett eller några arbetsmoment, till exempel att lyfta in en del, skruva fast den och kontrollera att den sitter rätt. I slutet av linjen kommer slutprodukten ut, den färdiga varan som kunden till slut köper.',
 'Hela linjen arbetar i samma takt. Om en ny produkt ska komma fram var tredje minut, måste varje station klara sina moment på tre minuter. Är en station för långsam stannar hela linjen. Därför planerar man noga hur arbetet ska delas upp mellan stationerna.',
 'Ibland ska fabriken tillverka en annan modell eller en helt ny produkt. Då måste man ställa om linjen: byta verktyg, ändra inställningar och lära personalen nya moment. Det tar tid, och under tiden kommer inga produkter ut. Moderna fabriker försöker därför göra det så snabbt som möjligt.',
 'När slutprodukten är packad börjar logistiken, alltså planeringen av hur varorna ska komma fram till rätt plats i rätt tid. Ofta körs de först till en distributionscentral. Där tas varorna emot, sorteras och skickas vidare till butiker eller direkt till kunder.',
 'På en distributionscentral står varorna på pallar i höga pallställ. Truckförare kör gaffeltruckar som lyfter pallarna upp och ner. I datorn finns lagersaldot för varje vara, alltså hur många som finns just nu. Saldot minskar när en vara skickas ut och ökar när en ny leverans kommer. Stämmer siffran inte med det som står på hyllorna, kan butikerna få fel varor.'],
 [ch('q1', 'detail', 'Vad händer om en arbetsstation är för långsam?', ['Hela linjen stannar', 'Takten blir snabbare', 'Lagersaldot ökar', 'Slutprodukten blir billigare'],
     'Är en station för långsam stannar hela linjen.', '{一|ひと}つのステーションが{遅|おそ}いと、ライン{全体|ぜんたい}が{止|と}まってしまいます。'),
  ch('q2', 'usage', 'Vad betyder det att ställa om en produktionslinje?', ['Ändra den så att den kan göra något annat', 'Stänga den för alltid', 'Flytta den till ett annat land', 'Göra den längre'],
     'Då måste man ställa om linjen: byta verktyg, ändra inställningar och lära personalen nya moment.', '「ställa om」は、{別|べつ}の{製品|せいひん}を{作|つく}れるように、{道具|どうぐ}や{設定|せってい}を{変|か}えることです。'),
  tf('q3', 'inference', 'Medan man ställer om linjen tillverkas det inga produkter.', True,
     'Det tar tid, och under tiden kommer inga produkter ut.', '{切|き}り{替|か}えの{間|あいだ}は、{製品|せいひん}は{一|ひと}つもできあがりません。'),
  tf('q4', 'detail', 'På en distributionscentral förvaras varorna i många år.', False,
     'Där tas varorna emot, sorteras och skickas vidare till butiker eller direkt till kunder.', '{物流|ぶつりゅう}センターでは{商品|しょうひん}を{受|う}け{取|と}り、{仕分|しわ}けして、すぐに{送|おく}り{出|だ}します。'),
  ch('q5', 'inference', 'Vad händer med lagersaldot när en pall med varor skickas till en butik?', ['Det minskar', 'Det ökar', 'Det blir noll', 'Det ändras inte'],
     'Saldot minskar när en vara skickas ut och ökar när en ny leverans kommer.', '{商品|しょうひん}が{出|で}ていくと{在庫数|ざいこすう}は{減|へ}り、{届|とど}くと{増|ふ}えます。')])
conv = ('Ni pratar om hur varor tillverkas och hur de kommer fram till butikerna.',
 ['Har du arbetat vid en produktionslinje eller på ett lager? Hur var det?', 'Vad är bra och dåligt med att alla arbetar i samma takt?',
  'Vilka varor tror du att det är svårast att få fram i rätt tid?', 'Hur skulle du vilja att arbetet vid en linje delades upp?'])
fd(318, 'produktionslinjer', 'Produktionslinjer', '{生産|せいさん}ライン',
   'Lär dig förklara hur arbetet på en produktionslinje är uppdelat och hur en färdig vara kommer från fabriken till butiken.',
   '{生産|せいさん}ラインでの{仕事|しごと}がどのように{分|わ}けられているか、そして{完成|かんせい}した{商品|しょうひん}が{工場|こうじょう}から{店|みせ}までどう{届|とど}くかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['industri', 'logistik'])
