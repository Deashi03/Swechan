import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.magbesvär.1', defSv='Problem med magen, till exempel att det gör ont eller att man ofta måste gå på toaletten.',
    defJa='おなかが{痛|いた}い、{何度|なんど}もトイレに{行|い}かなければならないなど、おなかの{調子|ちょうし}が{悪|わる}いこと。')
fix('s.uppkastning.1', examples=[
    {'sv': 'Om man har många uppkastningar ska man kontakta vården.', 'ja': '{何度|なんど}も{吐|は}くときは、{医療機関|いりょうきかん}に{連絡|れんらく}してください。'},
    {'sv': 'Medicinen kan ge illamående och uppkastningar.', 'ja': 'この{薬|くすり}は{吐|は}き{気|け}や{嘔吐|おうと}を{起|お}こすことがあります。'}])
fix('s.lös-i-magen.1', defSv='Som ofta och snabbt måste gå på toaletten, eftersom magen inte fungerar som den ska.',
    defJa='おなかの{調子|ちょうし}が{悪|わる}くて（{下痢|げり}で）、{何度|なんど}も{急|いそ}いでトイレに{行|い}かなければならない。',
    explanation={
    'sv': 'Lös i magen är ett vanligt och lite mjukare sätt att säga att man ofta måste springa till toaletten för att magen inte fungerar som den ska. Man säger: Jag är lös i magen.',
    'ja': '「lös i magen」は、おなかの{調子|ちょうし}が{悪|わる}くて{何度|なんど}もトイレに{駆|か}け{込|こ}まなければならないこと（{下痢|げり}）を{言|い}う、よく{使|つか}われる{少|すこ}しやわらかい{言|い}い{方|かた}です。Jag är lös i magen.（おなかがゆるいです）のように{言|い}います。'})
reading = ('En jobbig natt', [
 'På lördagen är Ida på kalas hos en kompis. Hon äter tårta, glass och kakor och dricker mycket saft. När hon kommer hem på kvällen säger hon att hon har magont. – Jag mår illa, säger hon och lägger sig på soffan.',
 'Hennes pappa Per ger henne ett glas vatten, men illamåendet går inte över. Mitt i natten vaknar Ida och ropar: – Pappa, jag ska spy! Per hinner inte fram i tid, och Ida kräks på golvet.',
 'Ida kräks tre gånger till under natten. Per sitter hos henne och torkar hennes ansikte. På morgonen är hon också lös i magen och springer till toaletten hela tiden.',
 'Idas mamma Lena läser på vårdens sida på nätet. Där står det att man ska kontakta vården om barnet har många uppkastningar och inte kan dricka. Efter varje kräkning ger Lena henne lite vatten. Ida kan dricka lite i taget, så de stannar hemma.',
 'På söndagskvällen mår Ida bättre. Men nu har Per magbesvär. – Det var nog inte tårtan, säger Lena. På måndagen har Ida fortfarande lite orolig mage, så hon äter bara en smörgås till frukost.'],
 [ch('q1', 'detail', 'Vad äter Ida på kalaset?', ['Tårta, glass och kakor', 'Pizza och korv', 'Bara frukt', 'Ingenting'],
     'Hon äter tårta, glass och kakor och dricker mycket saft.', 'ケーキとアイスクリームとクッキーを{食|た}べ、ジュースをたくさん{飲|の}みます。'),
  tf('q2', 'detail', 'Per hinner fram till Ida innan hon kräks.', False,
     'Per hinner inte fram i tid, och Ida kräks på golvet.', 'ペールは{間|ま}に{合|あ}わず、イーダは{床|ゆか}に{吐|は}いてしまいます。'),
  ch('q3', 'usage', 'Ida säger att hon ska ”spy”. Vilket ord betyder samma sak men är mindre vardagligt?', ['Kräkas', 'Må illa', 'Ha magont', 'Vara lös i magen'],
     'Per hinner inte fram i tid, och Ida kräks på golvet.', '「spy」はくだけた{言|い}い{方|かた}で、{普通|ふつう}は「kräkas（{吐|は}く）」と{言|い}います。'),
  ch('q4', 'inference', 'Varför stannar familjen hemma och åker inte till vården?', ['Ida kan dricka lite i taget', 'Vårdcentralen är stängd', 'Per är sjuk', 'Ida vill inte åka'],
     'Ida kan dricka lite i taget, så de stannar hemma.', 'イーダは{少|すこ}しずつ{水|みず}を{飲|の}めるので、{家|いえ}にいることにします。'),
  tf('q5', 'inference', 'Per blir också sjuk.', True,
     'Men nu har Per magbesvär.', '{今度|こんど}はペールのおなかの{調子|ちょうし}が{悪|わる}くなります。')])
conv = ('Ni pratar om att vara sjuk i magen.',
 ['Vad brukar du äta och dricka när du har ont i magen?', 'När tycker du att man ska kontakta vården om ett barn är sjukt?',
  'Mår du illa när du åker bil eller båt?', 'Vilka ord använder man i Japan när man pratar om att kräkas, och vilka är mer vardagliga?'])
vd(135, 'illamaende-och-krakningar', 'Illamående och kräkningar', '{吐|は}き{気|け}と{嘔吐|おうと}',
   'Lär dig berätta hur det känns när man är dålig i magen, och välja mellan vardagliga och mer formella ord för det.',
   'おなかの{調子|ちょうし}が{悪|わる}いときにどう{感|かん}じるかを{話|はな}し、くだけた{言葉|ことば}とかたい{言葉|ことば}を{使|つか}い{分|わ}けられるようになります。',
   'B1', reading, conv, tags=['hälsa', 'mage', 'sjukdom'])
