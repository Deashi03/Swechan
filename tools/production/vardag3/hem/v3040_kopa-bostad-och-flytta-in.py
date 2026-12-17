import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Ett eget radhus', [
 'Eriks syster Lisa och hennes sambo Per har köpt ett litet radhus. De har tagit ett bolån på banken, och varje månad ska de betala tillbaka en del. Innan de bestämde sig gjorde en expert en besiktning av huset. Han hittade inga stora fel.',
 'Tillträdet är den första juni. Den dagen träffar de säljaren i huset. Hon lämnar över nycklarna och visar var allt finns.',
 'Erik och Aiko hjälper till med flytten. De bär in det stora matbordet i vardagsrummet och ställer det lilla köksbordet vid fönstret i köket. Pers skrivbord får stå i det minsta rummet, där han ska jobba hemma.',
 'På kvällen gör Lisa en adressändring på nätet. Hon beställer också eftersändning, så att post till den gamla adressen kommer till den nya.',
 'Nästa dag ringer det på dörren. Det är grannarna, ett äldre par, med en bukett blommor. – Välkomna! Här har vi god grannsämja, säger de. Säg till om ni behöver hjälp.'],
 [ch('q1', 'detail', 'Hur betalar Lisa och Per för huset?', ['De har tagit ett bolån på banken.', 'De har sparat alla pengar själva.', 'Eriks familj betalar.', 'De hyr huset.'],
     'De har tagit ett bolån på banken, och varje månad ska de betala tillbaka en del.', '{二人|ふたり}は{銀行|ぎんこう}で{住宅|じゅうたく}ローンを{組|く}み、{毎月|まいつき}{一部|いちぶ}を{返|かえ}していきます。'),
  tf('q2', 'detail', 'Experten hittade många stora fel vid besiktningen.', False,
     'Han hittade inga stora fel.', '{専門家|せんもんか}は{大|おお}きな{問題|もんだい}を{見|み}つけませんでした。'),
  ch('q3', 'usage', 'Vad händer på dagen för tillträdet?', ['Köparna får nycklarna till bostaden.', 'Köparna tittar på huset för första gången.', 'Banken ger dem ett lån.', 'Grannarna hälsar på.'],
     'Hon lämnar över nycklarna och visar var allt finns.', '「tillträde」の{日|ひ}に、{売|う}り{手|て}が{買|か}い{手|て}に{鍵|かぎ}を{渡|わた}し、{住宅|じゅうたく}が{買|か}い{手|て}のものになります。'),
  ch('q4', 'detail', 'Var ställer de köksbordet?', ['Vid fönstret i köket', 'I vardagsrummet', 'I det minsta rummet', 'Utanför huset'],
     'De bär in det stora matbordet i vardagsrummet och ställer det lilla köksbordet vid fönstret i köket.', '{小|ちい}さなキッチンテーブルは、{台所|だいどころ}の{窓|まど}のそばに{置|お}きます。'),
  tf('q5', 'inference', 'Grannarna vill ha en bra relation med Lisa och Per.', True,
     'Här har vi god grannsämja, säger de.', '{近所|きんじょ}の{人|ひと}たちは{花|はな}を{持|も}ってきて、{近所付|きんじょづ}き{合|あ}いがいいと{言|い}い、{手伝|てつだ}いを{申|もう}し{出|で}ています。')])
conv = ('Ni pratar om att köpa eller hyra en bostad och om att flytta in: lån, nycklar, möbler och grannar, i Sverige och i Japan.',
 ['Vill du hellre hyra eller köpa en bostad? Varför?', 'Vilka möbler är viktigast för dig i ett nytt hem?', 'Hur hälsar man på nya grannar i Japan?', 'Vad måste man göra i Japan när man byter adress?'])
v3(40, 'kopa-bostad-och-flytta-in', 'Köpa bostad och flytta in', '{住|す}まいを{買|か}って{引|ひ}っ{越|こ}す',
   'Lär dig förstå vad som händer när man köper en bostad och flyttar in, från lån och nycklar till möbler, ny adress och nya grannar.',
   '{住|す}まいを{買|か}って{引|ひ}っ{越|こ}すときに{何|なに}が{起|お}こるかを{理解|りかい}できるようになります。ローンや{鍵|かぎ}の{受|う}け{渡|わた}しから、{家具|かぐ}、{新|あたら}しい{住所|じゅうしょ}、{新|あたら}しい{近所|きんじょ}の{人|ひと}まで{学|まな}びます。',
   'B2', reading, conv, tags=['hemmet', 'bostad'],
   factSources=[{'text': 'Adressändring och eftersändning av post beställs hos Svensk Adressändring, som ägs av PostNord.', 'source': 'Svensk Adressändring, adressandring.se', 'checked': '2026-11-26', 'recheck': 'årligen'}])
