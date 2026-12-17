import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Att köpa en begagnad elbil', [
 'Allt fler elbilar säljs begagnade. För köparen är det viktigaste att ta reda på hur bra batteriet är, eftersom batteriet är den dyraste delen av bilen. Ett batteribyte kan kosta lika mycket som en stor del av bilens pris.',
 'Ett batteri i en elbil försämras lite varje år och kan inte lagra lika mycket el som när det var nytt. Hur bra batteriet är jämfört med när det var nytt kallas batterihälsa och visas oftast i procent. Batterihälsan ska inte blandas ihop med laddnivån, som bara visar hur mycket el som finns i batteriet just nu. En verkstad kan testa batterihälsan innan man köper bilen.',
 'Man bör också titta på mätarställningen, alltså hur många mil bilen har gått. En bil som har gått långt har ofta ett mer slitet batteri, men det beror också på hur bilen har laddats. Batteripaketet sitter oftast i underredet, under golvet. Därför är det bra att titta under bilen och se att skyddet runt batteriet inte är skadat.',
 'Batteriet påverkar andrahandsvärdet mycket. En bil med god batterihälsa kan säljas för mer pengar, medan en bil med ett slitet batteri blir svår att sälja.',
 'Batterierna innehåller flera metaller och ämnen. Många har grafit, nickel och kobolt. En stor del av världens kobolt kommer från Kongo-Kinshasa, där arbetsvillkoren i vissa gruvor är dåliga. Därför försöker tillverkarna använda mindre kobolt, och vissa batterityper har ingen kobolt alls.'],
 [ch('q1', 'detail', 'Var sitter batteripaketet oftast?', ['I underredet, under golvet', 'Bak i bagageutrymmet', 'Under sätet bredvid föraren', 'På taket'],
     'Batteripaketet sitter oftast i underredet, under golvet.', 'バッテリーパックはたいてい{床|ゆか}の{下|した}の{車台|しゃだい}にあります。'),
  tf('q2', 'detail', 'Laddnivån visar hur bra batteriet är jämfört med när det var nytt.', False,
     'Batterihälsan ska inte blandas ihop med laddnivån, som bara visar hur mycket el som finns i batteriet just nu.', '{充電|じゅうでん}レベルは、いまバッテリーにどれだけ{電気|でんき}があるかを{示|しめ}すだけです。'),
  ch('q3', 'usage', 'Vad visar mätarställningen i en bil?', ['Hur många mil bilen har gått', 'Hur mycket el som finns i batteriet', 'Hur mycket bilen kostar', 'Hur gammalt batteriet är'],
     'Man bör också titta på mätarställningen, alltså hur många mil bilen har gått.', 'メーターの{数値|すうち}とは、{車|くるま}がどれだけの{距離|きょり}を{走|はし}ったかということです。'),
  ch('q4', 'inference', 'Varför är batterihälsan så viktig för köparen?', ['För att batteriet är den dyraste delen av bilen', 'För att batteriet bestämmer bilens färg', 'För att man inte får ladda en gammal bil', 'För att batteriet aldrig försämras'],
     'För köparen är det viktigaste att ta reda på hur bra batteriet är, eftersom batteriet är den dyraste delen av bilen.', 'バッテリーは{車|くるま}でいちばん{高|たか}い{部品|ぶひん}なので、{買|か}う{人|ひと}にとって{状態|じょうたい}がとても{大切|たいせつ}です。'),
  tf('q5', 'inference', 'Alla batterier i elbilar behöver kobolt.', False,
     'Därför försöker tillverkarna använda mindre kobolt, och vissa batterityper har ingen kobolt alls.', 'コバルトをまったく{使|つか}わない{電池|でんち}もあります。')])
conv = ('Ni pratar om att köpa en begagnad bil eller en annan begagnad sak.',
 ['Har du köpt något begagnat? Vad kontrollerade du först?', 'Vad skulle du fråga säljaren om du köpte en begagnad elbil?',
  'Tycker du att man ska tänka på var metallerna i en produkt kommer ifrån? Varför?', 'Köper folk ofta begagnade bilar där du kommer ifrån?'])
fd(138, 'att-kopa-en-begagnad-elbil', 'Att köpa en begagnad elbil', '{中古|ちゅうこ}の{電気自動車|でんきじどうしゃ}を{買|か}う',
   'Lär dig fråga och förklara vad man ska kontrollera när man köper en begagnad elbil, särskilt batteriets skick, och berätta vad batterierna innehåller.',
   '{中古|ちゅうこ}の{電気自動車|でんきじどうしゃ}を{買|か}うときに、とくにバッテリーの{状態|じょうたい}について{何|なに}を{確|たし}かめるべきかを{質問|しつもん}・{説明|せつめい}し、バッテリーに{何|なに}が{入|はい}っているかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['fordon', 'energi'])
