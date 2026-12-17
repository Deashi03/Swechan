import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.virveltrumma.1', explanation={
    'sv': 'Virveltrumman är den platta trumman som står mitt framför den som spelar ett trumset, eller som hänger på magen i en musikkår. Under det undre skinnet sitter tunna trådar av metall som skakar när man slår. Därför låter den skarpt och kort, inte djupt som en stor trumma.',
    'ja': 'スネアドラムは、ドラムセットでは{演奏|えんそう}する{人|ひと}の{真正面|ましょうめん}にある{平|ひら}たい{太鼓|たいこ}で、{音楽隊|おんがくたい}ではお{腹|なか}の{前|まえ}に{下|さ}げて{叩|たた}きます。{下|した}の{皮|かわ}に{細|ほそ}い{金属|きんぞく}の{線|せん}が{張|は}ってあり、{叩|たた}くとザッと{鳴|な}ります。そのため、{大|おお}きな{太鼓|たいこ}のように{低|ひく}くはなく、{鋭|するど}く{短|みじか}い{音|おと}がします。'})
reading = ('Japanska trummor i Malmö', [
 'Saki kommer från Osaka och bor i Malmö. Varje torsdag leder hon en grupp som spelar japanska trummor på ett studieförbund. Gruppen har tolv medlemmar, och de flesta är svenskar.',
 'På den första lektionen trummar alla med händerna på knäna. – Först måste ni känna rytmen i kroppen, säger Saki. Sedan får de slå på de stora trummorna med tjocka pinnar.',
 'En av medlemmarna, Jonas, spelar slagverk i en orkester. – Jag spelar alla slags slagverk, berättar han. Under en konsert kan jag spela pukor, cymbaler, xylofon och triangel. Ibland springer jag mellan instrumenten!',
 'Hemma har Jonas ett trumset. Han spelar jazz med visp och rock med trumstockar. Hans dotter Elsa har en tamburin och ett par kastanjetter.',
 'I december spelar gruppen på en julmarknad. Före den första låten slår Jonas en lång virvel på en virveltrumma, och Saki slår på en gonggong. Publiken blir tyst – och sedan börjar de stora trummorna.'],
 [ch('q1', 'detail', 'Var spelar Sakis grupp?', ['På ett studieförbund', 'I en skola', 'I en kyrka', 'På en julmarknad varje vecka'],
     'Varje torsdag leder hon en grupp som spelar japanska trummor på ett studieförbund.', '{毎週|まいしゅう}{木曜日|もくようび}に{成人教育団体|せいじんきょういくだんたい}で{練習|れんしゅう}しています。'),
  ch('q2', 'usage', 'Hur trummar alla på den första lektionen?', ['Med händerna på knäna', 'Med tjocka pinnar på stora trummor', 'Med trumstockar på en virveltrumma', 'Med visp på en cymbal'],
     'På den första lektionen trummar alla med händerna på knäna.', '{最初|さいしょ}のレッスンでは、みんな{手|て}で{膝|ひざ}を{叩|たた}きます。'),
  ch('q3', 'detail', 'Vad spelar Jonas med när han spelar jazz?', ['Med visp', 'Med trumstockar', 'Med händerna', 'Med tjocka pinnar'],
     'Han spelar jazz med visp och rock med trumstockar.', 'ジャズはブラシで{演奏|えんそう}します。'),
  tf('q4', 'detail', 'Jonas spelar bara ett instrument på en konsert.', False,
     'Under en konsert kan jag spela pukor, cymbaler, xylofon och triangel.', 'コンサートではいろいろな{打楽器|だがっき}を{演奏|えんそう}します。'),
  tf('q5', 'inference', 'Virveln och gonggongen visar publiken att konserten snart börjar.', True,
     'Publiken blir tyst – och sedan börjar de stora trummorna.', 'ロールとどらの{音|おと}で{観客|かんきゃく}は{静|しず}かになり、そのあと{大|おお}きな{太鼓|たいこ}が{始|はじ}まります。')])
conv = ('Ni pratar om trummor och andra slagverk.',
 ['Har du hört japanska trummor spela live?', 'Vilket slagverk skulle du vilja prova?', 'Trummar du med fingrarna när du väntar eller tänker?', 'Vad tror du är svårast med att spela trumset?'])
v4(102, 'trummor-och-slagverk', 'Trummor och slagverk', '{打楽器|だがっき}',
   'Du lär dig att prata om trummor och andra slagverk: vad instrumenten heter, vad man slår med och hur de låter, från ett trumset och en orkesters pukor till japanska trummor.',
   '{太鼓|たいこ}などの{打楽器|だがっき}について{話|はな}せるようになります。{楽器|がっき}の{名前|なまえ}、{何|なに}で{叩|たた}くか、どんな{音|おと}がするかを、ドラムセットやオーケストラのティンパニから{和太鼓|わだいこ}まで{学|まな}びます。',
   'B1', reading, conv, tags=['musik', 'instrument', 'kultur'])
