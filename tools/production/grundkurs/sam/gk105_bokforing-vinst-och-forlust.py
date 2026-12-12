import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.arbetsgivaravgift.1', explanation={
    'sv': 'Arbetsgivaravgifter är en sorts skatt som arbetsgivaren betalar till Skatteverket för varje anställd som får lön. Pengarna går bland annat till äldre som har slutat arbeta och till ersättning när man är sjuk eller hemma med sina barn. Avgiften är ungefär 31 procent av lönen, men för några grupper, till exempel äldre, är den lägre. Den som får lönen märker inte av avgiften, men för företaget är den en stor kostnad.',
    'ja': '「arbetsgivaravgifter」は、{雇用主|こようぬし}が{給料|きゅうりょう}を{受|う}け{取|と}る{従業員|じゅうぎょういん}{一人|ひとり}ひとりについてスウェーデン{税務庁|ぜいむちょう}に{払|はら}う、{税金|ぜいきん}の{一種|いっしゅ}です。このお{金|かね}は、{仕事|しごと}をやめたお{年寄|としよ}りのためのお{金|かね}や、{病気|びょうき}のときや{子|こ}どもと{家|いえ}にいるときの{手当|てあて}などに{使|つか}われます。{給料|きゅうりょう}のおよそ31パーセントですが、{高齢者|こうれいしゃ}など{一部|いちぶ}のグループでは{低|ひく}くなります。{給料|きゅうりょう}を{受|う}け{取|と}る{人|ひと}は{気|き}づきませんが、{会社|かいしゃ}にとっては{大|おお}きな{費用|ひよう}です。'})
fix('s.personalkostnad.1', explanation={
    'sv': 'Personalkostnader är alla kostnader för dem som arbetar i företaget. Det är inte bara lönen, utan också arbetsgivaravgifter och andra avgifter. För många tjänsteföretag är personalkostnaderna den största delen av alla kostnader. Ordet används oftast i plural.',
    'ja': '「personalkostnader」は、{会社|かいしゃ}で{働|はたら}く{人|ひと}たちにかかるすべての{費用|ひよう}です。{給料|きゅうりょう}だけでなく、{雇用主負担|こようぬしふたん}の{社会保険料|しゃかいほけんりょう}やそのほかの{負担金|ふたんきん}も{含|ふく}みます。{多|おお}くのサービス{業|ぎょう}の{会社|かいしゃ}では、{人件費|じんけんひ}が{費用|ひよう}の{中|なか}で{一番|いちばん}{大|おお}きな{部分|ぶぶん}です。たいてい{複数形|ふくすうけい}で{使|つか}います。'})
fix('s.bokföring.1', examples=[{'sv': 'Hon gör sin bokföring på datorn.', 'ja': '{彼女|かのじょ}はパソコンで{帳簿|ちょうぼ}をつけています。'}])

reading = ('Ett år med vinst', [
 'Johan driver ett kafé i Kalmar. Hans räkenskapsår är samma som kalenderåret, från januari till december. I februari räknade han ut hur det hade gått förra året. Kaféet sålde bra, men när han hade betalat alla kostnader var det nästan ingenting kvar. Kaféet gav ingen vinst.',
 'Året innan hade det varit sämre. Kaféet gick med förlust, eftersom hyran hade höjts och få kunder kom under vintern. Den största kostnaden var personalkostnaderna. För varje anställd betalar Johan inte bara lön utan också arbetsgivaravgift till staten.',
 'Johan gick igenom sin bokföring. Han bokför alla kvitton varje vecka, så det var lätt att se var pengarna tog vägen. Lunchen gav nästan inga pengar: maten kostade nästan lika mycket som kunderna betalade. Han slutade sälja lunch och hade färre personer i arbete mitt på dagen.',
 'I stället började han sälja kakor till företag. Han fakturerar företagen en gång i månaden. Innan han började gjorde han en kalkyl, så att han visste att priset var rätt.',
 'Nu har det vänt: i år ser kaféet ut att gå med vinst för första gången. – Men jag måste fortsätta att räkna noga, säger Johan.'],
 [ch('q1', 'detail', 'Hur gick det för kaféet förra året?', ['Det gav ingen vinst', 'Det gick med stor vinst', 'Det gick med stor förlust', 'Det stängde'],
     'Kaféet gav ingen vinst.', 'カフェは{利益|りえき}を{出|だ}しませんでした。'),
  ch('q2', 'inference', 'Varför gick kaféet med förlust året innan?', ['Hyran hade höjts och få kunder kom på vintern', 'Johan var sjuk', 'Kaffet var för billigt', 'Ett nytt kafé öppnade bredvid'],
     'Kaféet gick med förlust, eftersom hyran hade höjts och få kunder kom under vintern.', '{家賃|やちん}が{上|あ}がり、{冬|ふゆ}にお{客|きゃく}さんが{少|すく}なかったからです。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Johan skickar en faktura till företagen. Han … dem.”', ['fakturerar', 'bokför', 'räknar ut', 'sparar'],
     'Han fakturerar företagen en gång i månaden.', '{請求書|せいきゅうしょ}を{送|おく}ることを「fakturera」と{言|い}います。'),
  tf('q4', 'detail', 'Johan betalar bara lön för dem som arbetar i kaféet och inget annat.', False,
     'För varje anställd betalar Johan inte bara lön utan också arbetsgivaravgift till staten.', 'ヨハンは{従業員|じゅうぎょういん}{一人|ひとり}ひとりについて、{給料|きゅうりょう}だけでなく{雇用主負担|こようぬしふたん}の{社会保険料|しゃかいほけんりょう}も{国|くに}に{払|はら}っています。'),
  tf('q5', 'detail', 'Johan gjorde en kalkyl innan han började sälja kakor till företag.', True,
     'Innan han började gjorde han en kalkyl, så att han visste att priset var rätt.', '{始|はじ}める{前|まえ}に{試算|しさん}をして、{値段|ねだん}が{正|ただ}しいことを{確|たし}かめました。')])
conv = ('Ni pratar om hur man vet om ett företag går bra eller dåligt.',
 ['Varför kan ett företag sälja mycket men ändå inte gå med vinst?', 'Vilka kostnader tror du är störst för ett kafé?',
  'Gör du en kalkyl innan du köper något dyrt?', 'Skulle du vilja sköta bokföringen för ett företag? Varför eller varför inte?'])
gk(105, 'bokforing-vinst-och-forlust', 'Bokföring, vinst och förlust', '{簿記|ぼき}、{利益|りえき}、{損失|そんしつ}',
   'Lär dig hur ett litet företag håller ordning på sina pengar och räknar ut om året gav vinst eller förlust.',
   '{小|ちい}さな{会社|かいしゃ}がどのようにお{金|かね}を{記録|きろく}し、{一年|いちねん}が{黒字|くろじ}だったか{赤字|あかじ}だったかを{計算|けいさん}するのかを{学|まな}びます。',
   'B1', reading, conv, tags=['ekonomi', 'företagande'],
   factSources=[('Arbetsgivare betalar arbetsgivaravgifter till Skatteverket för de anställdas löner.', 'Skatteverket, skatteverket.se: Arbetsgivaravgifter', 'årligen'),
                ('En enskild näringsidkare ska ha kalenderår som räkenskapsår.', 'Bokföringslagen (1999:1078) 3 kap. (riksdagen.se)', 'årligen')])
