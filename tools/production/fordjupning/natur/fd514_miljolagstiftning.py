import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Lagen som skyddar miljön', [
 'För att veta om miljön blir bättre eller sämre behövs mätningar. Miljöövervakningen i Sverige mäter regelbundet luft, vatten, mark, djur och växter. Vissa saker fungerar som en indikator, ett tecken som visar hur det går. Om det kläcks fler ungar hos havsörnen, betyder det till exempel att det finns mindre gift i Östersjön.',
 'Den viktigaste lagen om miljön är miljöbalken. Den samlar de flesta regler om natur, utsläpp, kemikalier och avfall. Lagen gäller alla, men den ställer särskilda krav på verksamhetsutövaren, alltså den som driver en verksamhet, till exempel en fabrik, en bensinstation eller en bilverkstad.',
 'Två principer är centrala i miljöbalken. Den första är försiktighetsprincipen: man ska skydda miljön redan när det finns risk för skada, även om forskarna inte är helt säkra. Den andra brukar kallas förorenaren betalar. Den som har orsakat en skada ska också betala för att rätta till den, inte skattebetalarna.',
 'Någon måste också kontrollera att reglerna följs. Den kontrollen kallas tillsyn, och för mindre verksamheter är det oftast kommunen som har ansvaret. En miljöinspektör besöker till exempel en bilverkstad, tittar på hur man tar hand om olja och farligt avfall och tar ibland prover.',
 'Hittar miljöinspektören ett problem, kan kommunen skriva ett föreläggande. Det är ett beslut om att ägaren måste göra något, till exempel ta bort en läckande behållare, före ett visst datum. Ofta har föreläggandet ett vite. Det betyder att ägaren måste betala en summa pengar om han eller hon inte gör det som har bestämts.'],
 [ch('q1', 'detail', 'Vad kan det betyda att det kläcks fler ungar hos havsörnen?', ['Att det finns mindre gift i Östersjön', 'Att det finns fler fiskar', 'Att vädret har blivit kallare', 'Att det finns fler fåglar i skogen'],
     'Om det kläcks fler ungar hos havsörnen, betyder det till exempel att det finns mindre gift i Östersjön.', 'オジロワシのひなが{増|ふ}えれば、バルト{海|かい}の{毒|どく}が{減|へ}ったことを{意味|いみ}します。'),
  ch('q2', 'usage', 'Vem är verksamhetsutövare?', ['Den som driver en verksamhet', 'Den som kontrollerar en verksamhet', 'Den som skriver lagen', 'Den som mäter luften'],
     'Lagen gäller alla, men den ställer särskilda krav på verksamhetsutövaren, alltså den som driver en verksamhet, till exempel en fabrik, en bensinstation eller en bilverkstad.', '{事業者|じぎょうしゃ}とは、{工場|こうじょう}や{自動車修理工場|じどうしゃしゅうりこうじょう}などの{事業|じぎょう}を{営|いとな}む{人|ひと}のことです。'),
  tf('q3', 'detail', 'Enligt försiktighetsprincipen måste man vara helt säker på en skada innan man skyddar miljön.', False,
     'Den första är försiktighetsprincipen: man ska skydda miljön redan när det finns risk för skada, även om forskarna inte är helt säkra.', '{予防原則|よぼうげんそく}では、{研究者|けんきゅうしゃ}が{完全|かんぜん}に{確|たし}かでなくても、{害|がい}のおそれがあれば{環境|かんきょう}を{守|まも}ります。'),
  tf('q4', 'detail', 'För mindre verksamheter är det oftast kommunen som har tillsyn.', True,
     'Den kontrollen kallas tillsyn, och för mindre verksamheter är det oftast kommunen som har ansvaret.', '{小|ちい}さな{事業|じぎょう}の{監督|かんとく}は、ふつう{市町村|しちょうそん}が{担当|たんとう}します。'),
  ch('q5', 'inference', 'Varför har ett föreläggande ofta ett vite?', ['För att ägaren ska göra det som har bestämts', 'För att kommunen ska få mer pengar', 'För att miljöinspektören ska komma tillbaka', 'För att ägaren ska slippa göra något'],
     'Det betyder att ägaren måste betala en summa pengar om han eller hon inte gör det som har bestämts.', '{決|き}められたことをしないと{所有者|しょゆうしゃ}はお{金|かね}を{払|はら}わなければならないので、{命令|めいれい}が{守|まも}られやすくなります。')])
conv = ('Ni pratar om lagar och kontroller som ska skydda miljön.',
 ['Tycker du att försiktighetsprincipen är rimlig? Ge ett exempel.', 'Är det rätt att förorenaren betalar, även om skadan hände för länge sedan?',
  'Vilket arbete gör en miljöinspektör, tror du? Skulle du vilja arbeta så?', 'Hur kontrolleras miljöregler i Japan?'])
fd(514, 'miljolagstiftning', 'Miljölagstiftning', '{環境法|かんきょうほう}',
   'Lär dig förklara hur miljön övervakas, vilka principer miljöbalken bygger på och vad som händer när ett företag inte följer reglerna.',
   '{環境|かんきょう}がどのように{監視|かんし}されているか、{環境法典|かんきょうほうてん}がどんな{原則|げんそく}にもとづいているか、{企業|きぎょう}がルールを{守|まも}らないとどうなるかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['miljö', 'lag'])
