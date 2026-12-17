import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Inför bröllopet', [
 'Karin och Johan ska på bröllop i juni. På lördagen går de till en skoaffär i centrum. Karin provar först ett par svarta pumps med hög klack. – De är snygga, men jag kan inte gå i dem en hel kväll, säger hon.',
 'Försäljaren visar ett par klackskor med kilklack. Karin går fram och tillbaka i affären. Hon står mycket stadigare i dem. Hon köper skorna och tar också ett par ballerinaskor i väskan, så att hon kan dansa senare på kvällen.',
 'Johan har redan ett par bruna lågskor, men de är gamla. Han provar svarta snörskor av läder och ett par blanka lackskor. Lackskorna är för fina för honom, säger han, och han väljer snörskorna.',
 'Sedan går de till en affär med kläder. Kvällarna kan vara kalla även i juni, och Karin vill ha något varmt att ta på sig över klänningen. Hon hittar en tunn kofta av lammull. Den kliar inte alls.',
 'Johan tittar på en halsduk av kashmir, men den är för dyr. Han köper i stället en mjuk tröja av merinoull som han kan ha på jobbet också. – Nu är vi klara för bröllopet, säger Karin.'],
 [ch('q1', 'detail', 'Varför köper Karin inte pumpsen?', ['Hon kan inte gå i dem en hel kväll.', 'De är för dyra.', 'De är inte snygga.', 'De är för små.'],
     '– De är snygga, men jag kan inte gå i dem en hel kväll, säger hon.', 'すてきだけど、ひと{晩中|ばんじゅう}は{歩|ある}けないと{言|い}っています。'),
  tf('q2', 'usage', 'Man står stadigare i skor med kilklack än i skor med smal klack.', True,
     'Hon står mycket stadigare i dem.', 'ウェッジヒールは{足|あし}の{下全体|したぜんたい}にあるので、{細|ほそ}いヒールより{安定|あんてい}します。'),
  ch('q3', 'inference', 'Varför har Karin ballerinaskor i väskan?', ['De har ingen klack och är lätta att dansa i.', 'De är finare än klackskorna.', 'Hon ska ge dem till bruden.', 'Hennes nya skor är för stora.'],
     'Hon köper skorna och tar också ett par ballerinaskor i väskan, så att hon kan dansa senare på kvällen.', 'バレエシューズはヒールがなく{軽|かる}いので、あとで{踊|おど}るためにかばんに{入|い}れています。'),
  ch('q4', 'detail', 'Vilka skor väljer Johan?', ['Svarta snörskor', 'Blanka lackskor', 'Bruna lågskor', 'Ballerinaskor'],
     'Lackskorna är för fina för honom, säger han, och han väljer snörskorna.', 'エナメル{靴|ぐつ}は{自分|じぶん}には{立派|りっぱ}すぎると{言|い}って、ひも{靴|ぐつ}を{選|えら}びます。'),
  tf('q5', 'detail', 'Johan köper en halsduk av kashmir.', False,
     'Johan tittar på en halsduk av kashmir, men den är för dyr.', 'カシミアのマフラーは{高|たか}すぎたので、メリノウールのセーターを{買|か}いました。')])
conv = ('Ni pratar om skor och kläder till en fest.',
 ['Vilka skor har du på en fest eller ett bröllop?', 'Kan du gå länge i skor med klack?',
  'Vilka material tycker du om i kläder? Varför?', 'Vad har man på sig på ett bröllop i Japan?'])
v4(5, 'skor-till-fest-och-mjuk-ull', 'Skor till fest och mjuk ull', 'パーティー{用|よう}の{靴|くつ}と{柔|やわ}らかいウール',
   'Lär dig välja och jämföra skor till en fest och berätta vilket material du vill ha i varma kläder.',
   'パーティー{用|よう}の{靴|くつ}を{比|くら}べて{選|えら}び、{暖|あたた}かい{服|ふく}の{素材|そざい}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'kläder', 'skor'])
