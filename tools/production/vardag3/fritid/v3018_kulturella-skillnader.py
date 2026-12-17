import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.direkt.2', explanation={'sv': 'En direkt person säger sin åsikt tydligt, även när den inte är så trevlig att höra. Motsatsen är att man säger saker mer försiktigt och låter den andra förstå själv.',
    'ja': '「direkt」な{人|ひと}は、{聞|き}いてあまりうれしくない{意見|いけん}でもはっきり{言|い}います。{反対|はんたい}は、もっと{控|ひか}えめに{言|い}って、{相手|あいて}に{察|さっ}してもらう{言|い}い{方|かた}です。'})
fix('s.basar.1', explanation={'sv': 'En basar är en marknad med många små affärer som ligger tätt intill varandra. Den stora basaren i Istanbul började byggas på 1400-talet och har tusentals affärer.',
    'ja': '「basar」は、{小|ちい}さな{店|みせ}がぎっしりと{並|なら}ぶ{市場|いちば}です。イスタンブールのグランドバザールは15{世紀|せいき}に{建設|けんせつ}が{始|はじ}まり、{何千|なんぜん}もの{店|みせ}があります。'})
fix('s.kontanter.1', defSv='Pengar som man kan ta i handen, alltså inte pengar på ett kort eller i mobilen.',
    defJa='{手|て}に{持|も}てるお{金|かね}。カードやスマートフォンの{中|なか}のお{金|かね}ではない。',
    examples=[{'sv': 'Den lilla affären tar bara kontanter.', 'ja': 'その{小|ちい}さな{店|みせ}は{現金|げんきん}しか{受|う}け{付|つ}けません。'}])
reading = ('Små och stora skillnader', [
 'Saki har bott i Sverige i ett år. Mycket är annorlunda än i Japan, och i början blev hon ofta förvånad. På jobbet säger kollegorna rakt ut vad de tycker. Första gången en kollega var så direkt trodde hon att han var arg. Senare förstod hon att det bara är ett annat sätt att prata.',
 'Hennes svenska vän Johan har bott i Tokyo. Han säger att allt kändes främmande i början: seder och bruk, maten och språket. En gång kom han tio minuter för sent till ett möte, och alla såg förvånade ut. – Där kommer man alltid i tid. Det är självklart för alla, säger han.',
 'I somras reste Saki och Johan till Istanbul. Där gick de till den stora basaren, med tusentals små affärer under samma tak. Saki ville köpa en matta. Säljaren sa ett högt pris, och Johan kom med ett prisförslag på hälften. Efter en lång stund kom de överens.',
 '– I Sverige diskuterar man nästan aldrig priset i en affär, men här gör alla så, skrattade Saki. Säljaren ville ha kontanter, så Johan fick gå och ta ut pengar.',
 'Hemma i Stockholm märker Saki att hon har fått nya vanor. Nu fikar hon varje eftermiddag och betalar nästan allt med mobilen. – Kontanter använder jag bara när jag reser, säger hon.',
 ], [
  ch('q1', 'inference', 'Varför trodde Saki att kollegan var arg?', ['Han sa rakt ut vad han tyckte', 'Han kom för sent', 'Han glömde hennes namn', 'Han ville inte fika'],
     'Första gången en kollega var så direkt trodde hon att han var arg.', '{同僚|どうりょう}が{思|おも}ったことをはっきり{言|い}ったので、{怒|おこ}っていると{思|おも}いました。'),
  tf('q2', 'detail', 'Johan kom för sent till ett möte i Tokyo.', True,
     'En gång kom han tio minuter för sent till ett möte, och alla såg förvånade ut.', 'ヨハンは{会議|かいぎ}に10{分|ぷん}{遅|おく}れました。'),
  ch('q3', 'usage', 'Vad gjorde Johan när han kom med ett prisförslag?', ['Han sa vilket pris han ville betala', 'Han betalade det höga priset', 'Han frågade efter en annan matta', 'Han gick därifrån'],
     'Säljaren sa ett högt pris, och Johan kom med ett prisförslag på hälften.', 'ヨハンは、{自分|じぶん}が{払|はら}いたい{値段|ねだん}（{半額|はんがく}）を{言|い}いました。'),
  ch('q4', 'detail', 'Hur ville säljaren få betalt?', ['Med kontanter', 'Med mobilen', 'Med kort', 'Med en annan matta'],
     'Säljaren ville ha kontanter, så Johan fick gå och ta ut pengar.', '{売|う}り{手|て}は{現金|げんきん}を{欲|ほ}しがりました。'),
  tf('q5', 'inference', 'Saki använder ofta kontanter i Stockholm.', False,
     '– Kontanter använder jag bara när jag reser, säger hon.', 'サキが{現金|げんきん}を{使|つか}うのは{旅行|りょこう}のときだけです。'),
 ])
conv = ('Ni pratar om kulturella skillnader som ni har märkt när ni har rest eller bott utomlands.',
 ['Vad blev du förvånad över första gången du kom till ett nytt land?', 'Är du mer direkt eller mer försiktig när du säger vad du tycker?', 'Har du diskuterat priset på en marknad? Hur gick det?', 'Vilka vanor har du fått från en annan kultur?'])
v3(18, 'kulturella-skillnader', 'Kulturella skillnader', '{文化|ぶんか}の{違|ちが}い',
   'Lär dig berätta om kulturella skillnader du har märkt: hur människor säger vad de tycker, vad som är självklart på olika platser och hur man gör affärer på en marknad utomlands.',
   '{気|き}づいた{文化|ぶんか}の{違|ちが}いについて{話|はな}せるようになります。{意見|いけん}の{伝|つた}え{方|かた}、{場所|ばしょ}によって{当|あ}たり{前|まえ}のこと、{海外|かいがい}の{市場|いちば}での{買|か}い{物|もの}のしかたなどです。',
   'B1', reading, conv, tags=['resor', 'kultur', 'möten'])
