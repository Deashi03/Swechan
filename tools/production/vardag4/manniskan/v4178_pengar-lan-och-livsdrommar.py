import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Drömmen om ett hus på landet', [
 'Markus och Ida är en barnfamilj med tre barn i en liten trea i Göteborg. Deras livsdröm är ett gammalt hus på landet med en stor trädgård. – Lantliv, säger Ida. Höns, äppelträd och lugn och ro.',
 'Men det är inte så lätt. Med hyra, mat och kläder till barnen är det svårt att få det att gå ihop varje månad. De vänder på slantarna och handlar mat bara en gång i veckan.',
 'När Markus var ung tog han flera snabblån för att köpa kläder och en dator. Han betalade inte i tid och blev snabbt skuldsatt. Till slut fick han en betalningsanmärkning, och under flera år kunde han inte låna pengar alls.',
 'Nu har anmärkningen försvunnit, och han är försiktig. Han köper inte längre saker på avbetalning, eftersom det ofta blir dyrare till slut.',
 'I dag har de ett möte på banken. Markus är nervös och knyter handen under bordet. Men den som arbetar på banken ler. – Om ni sparar i två år till, kan ni nog få ett lån till ett hus, säger hon.'],
 [ch('q1', 'detail', 'Vad drömmer Markus och Ida om?', ['Ett gammalt hus på landet', 'En stor lägenhet i stan', 'En resa runt jorden', 'En ny bil'],
     'Deras livsdröm är ett gammalt hus på landet med en stor trädgård.', '{二人|ふたり}の{人生|じんせい}の{夢|ゆめ}は、{広|ひろ}い{庭|にわ}のある{田舎|いなか}の{古|ふる}い{家|いえ}です。'),
  ch('q2', 'usage', 'Vad betyder det att de ”vänder på slantarna”?', ['De är mycket försiktiga med pengar.', 'De har mycket pengar.', 'De samlar på mynt.', 'De lånar mycket pengar.'],
     'De vänder på slantarna och handlar mat bara en gång i veckan.', 'お{金|かね}が{少|すく}ないので、とても{慎重|しんちょう}に{使|つか}っているという{意味|いみ}です。'),
  tf('q3', 'detail', 'Markus betalade alltid sina lån i tid.', False,
     'Han betalade inte i tid och blev snabbt skuldsatt.', 'マルクスは{期限|きげん}までに{払|はら}わなかったので、すぐに{借金|しゃっきん}を{抱|かか}えました。'),
  ch('q4', 'inference', 'Varför kunde Markus inte låna pengar under flera år?', ['Han hade fått en betalningsanmärkning.', 'Han hade för mycket pengar.', 'Han bodde på landet.', 'Han hade köpt ett hus.'],
     'Till slut fick han en betalningsanmärkning, och under flera år kunde han inte låna pengar alls.', '{支払|しはら}い{遅延|ちえん}の{記録|きろく}があったので、{何年|なんねん}もお{金|かね}を{借|か}りられませんでした。'),
  tf('q5', 'inference', 'Markus är nervös på mötet.', True,
     'Markus är nervös och knyter handen under bordet.', 'マルクスは{緊張|きんちょう}して、{机|つくえ}の{下|した}でこぶしを{握|にぎ}っています。')])
conv = ('Ni pratar om pengar, lån och drömmar om framtiden.',
 ['Vad är din livsdröm?', 'Vad gör du när du måste vända på slantarna?',
  'Vad tycker du om att köpa saker på avbetalning?', 'Skulle du vilja leva lantliv? Varför eller varför inte?'])
v4(178, 'pengar-lan-och-livsdrommar', 'Pengar, lån och livsdrömmar', 'お{金|かね}、ローン、{人生|じんせい}の{夢|ゆめ}',
   'Lär dig prata om att ha ont om pengar, om riskerna med lån och om att spara till en dröm.',
   'お{金|かね}が{足|た}りないこと、ローンの{危険|きけん}、{夢|ゆめ}のために{貯金|ちょきん}することについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'ekonomi', 'familj'])
