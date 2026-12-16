import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.upprustning.2', examples=[
    {'sv': 'Regeringen vill lägga mer pengar på upprustning av försvaret.', 'ja': '{政府|せいふ}は{防衛力|ぼうえいりょく}の{増強|ぞうきょう}に、もっとお{金|かね}をかけたいと{考|かんが}えています。'}])
reading = ('Ett bostadsområde byggs och rustas upp', [
 'Ett stort bygge börjar ofta med en liten ceremoni. En politiker tar det första spadtaget, och någon tar bilder till tidningen. Sedan blir platsen en byggarbetsplats.',
 'På byggarbetsplatsen står flera höga byggkranar som lyfter tunga saker. Runt husen sätter man upp byggställningar, så att byggarbetarna kan stå säkert när de arbetar högt upp. Byggarbetarna börjar ofta tidigt på morgonen.',
 'Innan husen är klara vill byggherren sälja eller hyra ut lägenheterna. Därför gör man i ordning en visningslägenhet med möbler, där de som är intresserade kan titta. När husen är inflyttningsklara, och kommunen har gett slutbesked, kan inflyttningen börja.',
 'Men städerna består inte bara av nya hus. Många bostadsområden byggdes för femtio eller sextio år sedan och har blivit slitna. I stället för att riva dem kan man rusta upp husen, gårdarna och parkerna.',
 'En upprustning kan betyda nya fönster, ett nytt tak och bättre lekplatser. Men den kan också göra hyrorna högre. Därför är det viktigt att de som bor i området får vara med och säga vad de tycker innan arbetet börjar.'],
 [ch('q1', 'detail', 'Vem tar ofta det första spadtaget?', ['En politiker', 'En byggarbetare', 'De som ska bo där', 'En granne'],
     'En politiker tar det första spadtaget, och någon tar bilder till tidningen.', '{政治家|せいじか}が{起工|きこう}の{最初|さいしょ}のひと{掘|ほ}りをすることがよくあります。'),
  ch('q2', 'usage', 'Vad lyfter tunga saker på en byggarbetsplats?', ['Byggkranar', 'Byggställningar', 'Visningslägenheter', 'Spadtag'],
     'På byggarbetsplatsen står flera höga byggkranar som lyfter tunga saker.', '{重|おも}いものを{持|も}ち{上|あ}げるのはクレーンです。'),
  tf('q3', 'detail', 'Man kan flytta in innan kommunen har gett slutbesked.', False,
     'När husen är inflyttningsklara, och kommunen har gett slutbesked, kan inflyttningen börja.', '{完了検査|かんりょうけんさ}の{合格通知|ごうかくつうち}が{出|で}てから{入居|にゅうきょ}が{始|はじ}まります。'),
  ch('q4', 'inference', 'Varför gör man i ordning en visningslägenhet?', ['Så att de som är intresserade kan titta innan de köper eller hyr', 'Så att byggarbetarna kan bo där', 'Så att kommunen kan ge slutbesked', 'Så att huset blir billigare'],
     'Därför gör man i ordning en visningslägenhet med möbler, där de som är intresserade kan titta.', '{買|か}ったり{借|か}りたりする{前|まえ}に{見学|けんがく}できるようにするためです。'),
  tf('q5', 'inference', 'En upprustning kan ha både goda och dåliga följder för dem som bor i området.', True,
     'Men den kan också göra hyrorna högre.', '{住|す}まいはよくなりますが、{家賃|やちん}が{上|あ}がることもあります。')])
conv = ('Ert bostadsområde ska rustas upp, och ni diskuterar vad som borde göras.',
 ['Vad borde göras först i ett slitet bostadsområde?', 'Är det bättre att rusta upp gamla hus eller att bygga nya? Varför?',
  'Skulle du vilja bo nära en stor byggarbetsplats?', 'Hur ska de som bor i området få säga vad de tycker?'])
fo(225, 'fran-spadtag-till-inflyttning', 'Från spadtag till inflyttning', '{起工|きこう}から{入居|にゅうきょ}まで',
   'Lär dig beskriva hur ett nytt bostadsområde byggs och vad som händer när ett gammalt område rustas upp.',
   '{新|あたら}しい{住宅地|じゅうたくち}がどう{建|た}てられるか、また{古|ふる}い{地区|ちく}を{改修|かいしゅう}するときに{何|なに}が{起|お}きるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['boende', 'stad'])
