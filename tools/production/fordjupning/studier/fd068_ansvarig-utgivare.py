import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *

fix('s.Justitiekanslern.1',
    defSv='En hög tjänsteman som är regeringens jurist. Det är Justitiekanslern som bestämmer om ett tryckfrihetsbrott ska tas upp i domstol.',
    examples=[
        {'sv': 'Justitiekanslern beslutade att inte gå vidare med anmälan mot tidningen.', 'ja': '{司法長官|しほうちょうかん}は、その{新聞|しんぶん}への{告発|こくはつ}を{取|と}り{上|あ}げないことに{決|き}めました。'},
        {'sv': 'Hon skickade ett brev till Justitiekanslern om artikeln.', 'ja': '{彼女|かのじょ}はその{記事|きじ}について{司法|しほう}{長官|ちょうかん}に{手紙|てがみ}を{送|おく}りました。'}],
    explanation={
        'sv': 'Justitiekanslern har funnits sedan 1713. Hen är regeringens ombud i juridiska frågor och kontrollerar också att myndigheterna följer lagarna. I mål om tryckfrihet och yttrandefrihet är det Justitiekanslern som bestämmer om staten ska ta en text till domstol. Det gör att lagen inte kan användas mot medierna hur som helst.',
        'ja': '{司法長官|しほうちょうかん}は1713{年|ねん}から{存在|そんざい}します。{法律|ほうりつ}の{問題|もんだい}で{政府|せいふ}を{代表|だいひょう}し、{役所|やくしょ}が{法律|ほうりつ}を{守|まも}っているかも{監督|かんとく}します。{出版|しゅっぱん}や{表現|ひょうげん}の{自由|じゆう}に{関|かん}する{事件|じけん}では、{国|くに}がある{文章|ぶんしょう}を{裁判|さいばん}にかけるかどうかを{決|き}めるのは{司法長官|しほうちょうかん}です。そのため、{法律|ほうりつ}をメディアに{対|たい}して{好|す}き{勝手|かって}に{使|つか}うことはできません。'})
fix('s.jury.1', explanation={
    'sv': 'I en svensk tryckfrihetsjury sitter nio personer. Om juryn säger att texten inte är brottslig blir den anklagade fri, och domarna kan inte ändra på det. Ordet jury används också om en grupp som bestämmer vem som vinner i ett program på tv, till exempel när människor sjunger.',
    'ja': 'スウェーデンの{出版事件|しゅっぱんじけん}の{陪審|ばいしん}は9{人|にん}です。{陪審|ばいしん}が{文章|ぶんしょう}は{犯罪|はんざい}ではないと{判断|はんだん}すれば{訴|うった}えられた{人|ひと}は{無罪|むざい}になり、{裁判官|さいばんかん}はそれを{変|か}えられません。jury は、テレビ{番組|ばんぐみ}で{歌|うた}などの{優勝者|ゆうしょうしゃ}を{決|き}めるグループにも{使|つか}われます。'})

reading = ('Vem bär ansvaret?', [
 'Karin är chefredaktör på en dagstidning i Örebro. Hon är också tidningens ansvariga utgivare. Det är tidningens ägare som har utsett henne, och hennes namn står i tidningen varje dag. – Det är jag som bestämmer vad vi publicerar, säger hon.',
 'En kväll kommer reportern Jonas till henne med en artikel om en företagsledare som har lurat sina kunder. Jonas har fått uppgifterna av en uppgiftslämnare, en anställd på företaget som vill vara anonym. Källskyddet gör att varken Jonas eller Karin får berätta vem det är. Karin gör en förhandsgranskning av texten tillsammans med redaktionen. Är uppgifterna sanna? Kan artikeln vara förtal? Till slut godkänner hon artikeln, och den publiceras nästa morgon.',
 'Företagsledaren blir arg. Han vill att Jonas ska straffas. Men i Sverige gäller ensamansvar: om artikeln är ett tryckfrihetsbrott är det bara Karin som kan straffas, inte Jonas. Först anmäler företagsledaren artikeln till Justitiekanslern, men Justitiekanslern väljer att inte gå vidare. Då går han själv till domstol och anklagar Karin för förtal.',
 'Samtidigt får Jonas hot i mejl och på nätet. Karin är orolig. – Många journalister som får hot börjar välja lättare ämnen, säger hon. Den sortens självcensur är farlig för pressfriheten.',
 'Det blir ett tryckfrihetsmål i tingsrätten. Där finns det en jury med nio personer från olika delar av samhället. Juryn ska bestämma om artikeln är brottslig.',
 'Efter två dagar kommer beskedet: juryn tycker inte att artikeln är brottslig. Domstolen kan alltså inte fälla Karin. På redaktionen firar de med tårta. Samtidigt startar Jonas en egen nyhetssajt. Han tänker söka ett utgivningsbevis, så att den också skyddas av yttrandefrihetsgrundlagen.',
 ], [
  ch('q1', 'detail', 'Vem har utsett Karin till ansvarig utgivare?', ['Tidningens ägare', 'Justitiekanslern', 'Reportern Jonas', 'Kommunen'],
     'Det är tidningens ägare som har utsett henne, och hennes namn står i tidningen varje dag.', '{新聞社|しんぶんしゃ}の{所有者|しょゆうしゃ}です。'),
  ch('q2', 'detail', 'Varför får Jonas inte berätta vem uppgiftslämnaren är?', ['Det skulle bryta mot källskyddet', 'Karin har bestämt det', 'Juryn har bestämt det', 'Han vet inte vem det är'],
     'Källskyddet gör att varken Jonas eller Karin får berätta vem det är.', '{取材源|しゅざいげん}の{秘匿|ひとく}があるため、ヨナスもカーリンも{誰|だれ}なのかを{明|あ}かしてはいけません。'),
  tf('q3', 'detail', 'Jonas kan straffas om artikeln är ett tryckfrihetsbrott.', False,
     'Men i Sverige gäller ensamansvar: om artikeln är ett tryckfrihetsbrott är det bara Karin som kan straffas, inte Jonas.', '{単独責任|たんどくせきにん}の{原則|げんそく}により、{罰|ばっ}せられるのはカーリンだけです。'),
  ch('q4', 'usage', 'Vad menar Karin med självcensur?', ['Att journalister själva låter bli att skriva om svåra saker', 'Att staten läser tidningen innan den kommer ut', 'Att chefredaktören stoppar en artikel', 'Att en jury bestämmer vad som får skrivas'],
     '– Många journalister som får hot börjar välja lättare ämnen, säger hon.', '{脅迫|きょうはく}を{受|う}けた{記者|きしゃ}が、{自分|じぶん}から{難|むずか}しいテーマを{避|さ}けるようになることです。'),
  ch('q5', 'inference', 'Varför firar redaktionen med tårta?', ['De är glada över att Karin inte blev fälld', 'Jonas har startat en nyhetssajt', 'Karin fyller år', 'Tidningen har fått fler läsare'],
     'Domstolen kan alltså inte fälla Karin.', 'カーリンが{有罪|ゆうざい}にならなかったので、{編集部|へんしゅうぶ}は{喜|よろこ}んでいると{考|かんが}えられます。'),
 ])
conv = ('Ni pratar om ansvar för det som publiceras i medier.',
 ['Är det rättvist att bara den ansvariga utgivaren kan straffas?', 'Vem har ansvaret för det som publiceras i medier i ditt hemland?', 'Varför är källskyddet viktigt för en uppgiftslämnare?', 'Tycker du att det är bra att vanliga människor sitter i en jury?'])

fd(68, 'ansvarig-utgivare', 'Ansvarig utgivare', '{発行責任者|はっこうせきにんしゃ}',
   'Du lär dig hur ansvaret för det som publiceras fungerar i svenska medier. Du får veta vad en ansvarig utgivare gör, vad ensamansvar och källskydd betyder och hur ett tryckfrihetsmål med jury går till.',
   'スウェーデンのメディアで、{掲載|けいさい}された{内容|ないよう}への{責任|せきにん}がどのような{仕組|しく}みになっているかを{学|まな}びます。{発行|はっこう}{責任者|せきにんしゃ}が{何|なに}をするのか、{単独|たんどく}{責任|せきにん}と{取材源|しゅざいげん}の{秘匿|ひとく}とは{何|なに}か、{陪審|ばいしん}のある{出版|しゅっぱん}の{自由|じゆう}に{関|かん}する{裁判|さいばん}がどう{進|すす}むのかがわかります。',
   'C1', reading, conv, tags=['medier', 'juridik', 'yttrandefrihet'])
