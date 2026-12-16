import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('De första åren i ett nytt land', [
 'Den som får uppehållstillstånd i Sverige får också ett uppehållstillståndskort från Migrationsverket. Kortet har ett foto och visar hur länge tillståndet gäller och om man får arbeta. Det är varken ett pass eller ett id-kort. Ofta är tillståndet tidsbegränsat. Senare kan man söka permanent uppehållstillstånd, som inte har något slutdatum. Den som får avslag kan i stället få ett beslut om utvisning och måste då lämna landet.',
 'Integration betyder att nya invånare blir en del av samhället. Det handlar om arbete, språk och kontakt med andra människor, men också om att samhället är öppet för dem som är nya. Både den som kommer och de som redan bor här har alltså en roll.',
 'Många nyanlända vuxna deltar i ett etableringsprogram hos Arbetsförmedlingen. Det varar oftast i högst två år. Under den tiden läser man svenska, gör praktik och går samhällsorientering. Samhällsorienteringen är en kurs om livet i Sverige: lagar, rättigheter och skyldigheter, skola, vård och arbete. Den ges ofta på deltagarnas eget språk.',
 'Den som redan har ett yrke från ett annat land behöver inte alltid gå hela utbildningen igen. Vid en validering får man visa vad man redan kan, till exempel som snickare eller kock. Då kan man snabbare börja arbeta i sitt gamla yrke.',
 'Svenska blir för de flesta ett andraspråk. Ett andraspråk lär man sig i det land där man bor, i vardagen och på kurser. Att prata mycket är viktigt, men det kan vara svårt att hitta någon att prata med. Därför ordnar till exempel bibliotek och föreningar träffar där man kan få en språkvän. Man ses en gång i veckan, fikar och pratar svenska.'],
 [ch('q1', 'detail', 'Hur länge varar etableringsprogrammet oftast?', ['I högst två år', 'I högst sex månader', 'I fyra år', 'Tills man får jobb'],
     'Det varar oftast i högst två år.', 'たいてい{最長|さいちょう}2{年間|ねんかん}です。'),
  tf('q2', 'detail', 'Ett uppehållstillståndskort kan användas som pass.', False,
     'Det är varken ett pass eller ett id-kort.', '{在留|ざいりゅう}カードはパスポートでも{身分証明書|みぶんしょうめいしょ}でもありません。'),
  ch('q3', 'usage', 'Omar var kock i sitt hemland och får visa vad han kan i ett kök. Vad gör han?', ['En validering', 'En utvisning', 'En samhällsorientering', 'En språkvän'],
     'Vid en validering får man visa vad man redan kan, till exempel som snickare eller kock.', '{能力|のうりょく}の{認定|にんてい}では、すでにできることを{実際|じっさい}に{見|み}せます。'),
  tf('q4', 'inference', 'Enligt texten är integration inte bara de nyanländas ansvar.', True,
     'Både den som kommer och de som redan bor här har alltså en roll.', '{新|あたら}しく{来|き}た{人|ひと}も、もともと{住|す}んでいる{人|ひと}も、{役割|やくわり}を{持|も}っています。'),
  ch('q5', 'inference', 'Varför kan en språkvän vara till hjälp?', ['Man får någon att prata svenska med', 'Man får permanent uppehållstillstånd', 'Man slipper gå på kurs', 'Man får ett uppehållstillståndskort'],
     'Att prata mycket är viktigt, men det kan vara svårt att hitta någon att prata med.', 'たくさん{話|はな}すことが{大切|たいせつ}ですが、{話|はな}す{相手|あいて}を{見|み}つけるのは{難|むずか}しいことがあります。')])
conv = ('Ni pratar om att börja ett nytt liv i ett annat land.',
 ['Vad är svårast när man flyttar till ett nytt land, tror du?', 'Har du haft en språkvän? Hur var det?',
  'Vad skulle du vilja lära dig i en samhällsorientering om Japan?', 'Vad kan samhället göra för att integrationen ska bli bättre?'])
fd(179, 'integration-och-sprakinlarning', 'Integration och språkinlärning', '{社会|しゃかい}への{統合|とうごう}と{言語学習|げんごがくしゅう}',
   'Lär dig förstå vilket stöd nyanlända kan få de första åren i Sverige och diskutera vad integration betyder för både individen och samhället.',
   'スウェーデンに{来|き}たばかりの{人|ひと}が{最初|さいしょ}の{数年|すうねん}にどんな{支援|しえん}を{受|う}けられるかを{理解|りかい}し、{社会|しゃかい}への{統合|とうごう}が{個人|こじん}と{社会|しゃかい}の{両方|りょうほう}にとって{何|なに}を{意味|いみ}するかを{話|はな}し{合|あ}えるようになります。',
   'B2', reading, conv, tags=['samhälle', 'migration'],
   factSources=[('Etableringsprogrammet varar oftast i högst två år', 'Arbetsförmedlingen', 'årligen')])
