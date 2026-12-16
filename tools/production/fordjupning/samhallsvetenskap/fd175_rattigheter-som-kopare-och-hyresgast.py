import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Två lagar som skyddar den svagare parten', [
 'I svensk rätt finns det flera lagar som skyddar den part som oftast är svagast. Två exempel är konsumentköplagen, som gäller när man köper en vara av ett företag, och hyreslagen, som gäller när man hyr en bostad.',
 'När en konsument köper en vara av ett företag har hon reklamationsrätt i tre år. Det gäller även om affären inte har gett någon garanti. Säljaren ansvarar för ursprungliga fel, alltså fel som fanns i varan redan från början, även om de syns först senare. Om ett fel visar sig inom två år räknas det som ett ursprungligt fel, om inte affären kan visa något annat.',
 'Om varan är felaktig kan köparen först kräva att säljaren lagar den eller gör en omleverans, alltså ger henne en ny likadan vara. Om inget av det händer kan hon få ett prisavdrag och betala mindre. Om felet är stort kan hon också häva köpet. Då lämnar hon tillbaka varan och får alla pengarna tillbaka. Den som köper något begagnat av en privatperson har ett svagare skydd, särskilt om saken säljs i befintligt skick.',
 'Hyreslagen säger vad hyresvärden och hyresgästen måste göra. Den som hyr i första hand har oftast besittningsskydd. Det betyder att hyresvärden inte kan få hyresgästen att flytta utan ett bra skäl, till exempel att hyran inte betalas. Den som hyr i andra hand har oftast inte besittningsskydd de första två åren.',
 'Om hyresvärden och hyresgästen inte är överens kan de vända sig till hyresnämnden. Nämnden kan till exempel pröva om en hyra är för hög. Det kostar inget att ansöka. I städer där det är svårt att få en lägenhet säljer en del människor sina kontrakt för mycket pengar. Ett sådant svartkontrakt är förbjudet, både att sälja och att köpa, och den som har köpt det kan förlora lägenheten.'],
 [ch('q1', 'detail', 'Hur länge har en konsument reklamationsrätt?', ['I tre år', 'I två månader', 'I ett år', 'I fem år'],
     'När en konsument köper en vara av ett företag har hon reklamationsrätt i tre år.', '{消費者|しょうひしゃ}が{会社|かいしゃ}から{品物|しなもの}を{買|か}うと、3{年間|ねんかん}クレームを{申|もう}し{立|た}てる{権利|けんり}があります。'),
  tf('q2', 'detail', 'Det kostar pengar att ansöka hos hyresnämnden.', False,
     'Det kostar inget att ansöka.', '{申|もう}し{立|た}てには{費用|ひよう}がかかりません。'),
  ch('q3', 'usage', 'Affären byter ut en trasig tröja mot en ny likadan. Vad kallas det?', ['Omleverans', 'Prisavdrag', 'Svartkontrakt', 'Besittningsskydd'],
     'Om varan är felaktig kan köparen först kräva att säljaren lagar den eller gör en omleverans, alltså ger henne en ny likadan vara.', '{欠陥品|けっかんひん}を{同|おな}じ{新|あたら}しい{品|しな}と{交換|こうかん}することを「omleverans」と{言|い}います。'),
  tf('q4', 'inference', 'En person som hyr i andra hand sedan ett år kan oftast inte vägra att flytta.', True,
     'Den som hyr i andra hand har oftast inte besittningsskydd de första två åren.', '{又貸|またが}しで{借|か}りている{人|ひと}は、{最初|さいしょ}の2{年間|ねんかん}はたいてい{居住権|きょじゅうけん}の{保護|ほご}がありません。'),
  ch('q5', 'inference', 'Varför kan det vara riskabelt att köpa en begagnad cykel i befintligt skick?', ['Man har ett svagare skydd om den har fel', 'Man får inte använda den', 'Den är alltid stulen', 'Man måste betala courtage'],
     'Den som köper något begagnat av en privatperson har ett svagare skydd, särskilt om saken säljs i befintligt skick.', '{個人|こじん}から{現状|げんじょう}のまま{中古品|ちゅうこひん}を{買|か}うと、{欠陥|けっかん}があっても{保護|ほご}が{弱|よわ}いです。')])
conv = ('Ni pratar om dina rättigheter när du handlar och när du hyr.',
 ['Har du reklamerat en vara någon gång? Hur gick det?', 'Vad är bäst för dig: att få en ny vara, ett prisavdrag eller pengarna tillbaka?',
  'Varför tror du att svartkontrakt finns i stora städer?', 'Hur hittar man en bostad i Japan, jämfört med i Sverige?'])
fd(175, 'rattigheter-som-kopare-och-hyresgast', 'Rättigheter som köpare och hyresgäst', '{買|か}い{手|て}と{借|か}り{主|ぬし}の{権利|けんり}',
   'Lär dig vilka krav du kan ställa när en vara är trasig och vilket skydd du har när du hyr en bostad i Sverige.',
   '{品物|しなもの}に{欠陥|けっかん}があるときにどんな{要求|ようきゅう}ができるか、スウェーデンで{住|す}まいを{借|か}りるときにどんな{保護|ほご}があるかがわかるようになります。',
   'C1', reading, conv, tags=['samhälle', 'juridik'],
   factSources=[('Reklamationsrätt i tre år och tvåårsregeln för ursprungliga fel', 'konsumentköplagen (2022:260), Konsumentverket', 'årligen')])
