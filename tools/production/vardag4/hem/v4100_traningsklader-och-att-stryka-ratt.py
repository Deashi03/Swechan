import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Söndag hemma hos Elin', [
 'Elin tränar fyra gånger i veckan. På lördag cyklar hon i två timmar i sina cykelbyxor, och på söndag morgon springer hon i parken i sin gamla träningsoverall. Sedan är det dags att tvätta.',
 'Träningskläderna, sportbh:n och strumporna tvättar hon på fyrtio grader. Hennes fina tröja av ull ska tvättas för sig. Hon tar lite ylletvättmedel och väljer ylleprogrammet på maskinen, som är kallt och snurrar försiktigt.',
 'Sedan ska hon stryka sina mörka byxor till jobbet. Förra gången blev det en blank glans på tyget, för hon strök direkt på rätsidan och med för hög värme.',
 'Hennes granne Omar ger henne ett tips. – Vänd byxorna och stryk på avigsidan, säger han. Eller lägg en stryklapp mellan strykjärnet och tyget. Då blir det ingen glans.',
 'Elin har just köpt ett ångstrykjärn. Ångan gör att det går snabbare, och tyget blir slätt. Hon lägger en tunn handduk som stryklapp över byxorna och stryker försiktigt. – Perfekt, säger hon. Nu är jag klar för veckan.'],
 [ch('q1', 'detail', 'Vad har Elin på sig när hon cyklar?', ['Cykelbyxor', 'En träningsoverall', 'Mörka byxor', 'En tröja av ull'],
     'På lördag cyklar hon i två timmar i sina cykelbyxor, och på söndag morgon springer hon i parken i sin gamla träningsoverall.', '{自転車|じてんしゃ}に{乗|の}るときはサイクルパンツをはきます。'),
  ch('q2', 'usage', 'Varför väljer Elin ylleprogrammet?', ['Det är försiktigt mot ull.', 'Det är det snabbaste.', 'Det är varmast.', 'Det tar bort fläckar.'],
     'Hon tar lite ylletvättmedel och väljer ylleprogrammet på maskinen, som är kallt och snurrar försiktigt.', 'ウールコースは{水|みず}が{冷|つめ}たく、{回転|かいてん}もやさしいので、ウールに{向|む}いています。'),
  tf('q3', 'inference', 'Glansen kom av att Elin strök för varmt direkt på tyget.', True,
     'Förra gången blev det en blank glans på tyget, för hon strök direkt på rätsidan och med för hög värme.', '{表側|おもてがわ}に{高|たか}い{温度|おんど}で{直接|ちょくせつ}アイロンをかけたので、てかりが{出|で}ました。'),
  ch('q4', 'detail', 'Vad säger Omar att Elin ska göra?', ['Stryka på avigsidan eller använda en stryklapp', 'Köpa nya byxor', 'Tvätta byxorna igen', 'Stryka varmare'],
     '– Vänd byxorna och stryk på avigsidan, säger han.', '{裏側|うらがわ}にアイロンをかけるか、あて{布|ぬの}を{使|つか}うように{言|い}います。'),
  tf('q5', 'detail', 'Elin har ett gammalt strykjärn utan ånga.', False,
     'Elin har just köpt ett ångstrykjärn.', 'エリンはスチームアイロンを{買|か}ったばかりです。')])
conv = ('Ni pratar om träningskläder och om att stryka.',
 ['Vilka kläder har du på dig när du tränar?', 'Hur tvättar du kläder av ull?',
  'Stryker du dina kläder? Vilka?', 'Har du något bra tips om tvätt eller strykning?'])
v4(100, 'traningsklader-och-att-stryka-ratt', 'Träningskläder och att stryka rätt', 'スポーツウェアと{正|ただ}しいアイロンがけ',
   'Lär dig prata om träningskläder och förklara hur man tvättar ull och stryker utan att förstöra tyget.',
   'スポーツウェアについて{話|はな}し、ウールの{洗|あら}い{方|かた}や、{布|ぬの}を{傷|いた}めないアイロンのかけ{方|かた}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['vardag', 'kläder', 'tvätt'])
