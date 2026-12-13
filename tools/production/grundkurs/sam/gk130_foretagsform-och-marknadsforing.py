import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.mässa.1', usageNote={'sv': 'Mässa kan också betyda ett möte i kyrkan, där prästen läser och ber.',
                             'ja': '「mässa」は、{教会|きょうかい}で{司祭|しさい}が{聖書|せいしょ}を{読|よ}んだり{祈|いの}ったりする{集|あつ}まり（ミサ）という{意味|いみ}もあります。'})
fix('s.enskild-firma.1', examples=[
    {'sv': 'Det är enkelt och billigt att börja med en enskild firma.', 'ja': '{個人事業|こじんじぎょう}を{始|はじ}めるのは{簡単|かんたん}で、お{金|かね}もあまりかかりません。'}])

reading = ('Ett nytt företag tar form', [
 'Sara och Ali vill sälja te som de blandar själva. Först måste de bestämma vilken företagsform de ska ha. Företagsformen säger vem som äger företaget och vem som har ansvar om pengarna inte räcker.',
 'En enskild firma är lätt att börja med. Den har bara en ägare, och ägaren och firman räknas som samma person. Om firman inte kan betala, måste ägaren betala med sina egna pengar. Ett aktiebolag är annorlunda. Det räknas som en egen person, och ägarna kan bara förlora de pengar som de har satt in i bolaget. Därför väljer många ett aktiebolag när det finns en risk att förlora mycket. Sara och Ali är två, så de väljer ett bolag.',
 'Sedan måste företaget synas. Ett litet bolag har sällan mycket pengar till reklam. Sara skriver därför en kort slogan som är lätt att komma ihåg: ”Te som värmer hela dagen.” Ali lägger bilder på sociala medier för att nå ut till unga kunder.',
 'På hösten hyr de ett litet bord på en mässa. Där möter de hundratals människor på en dag, och flera butiker vill köpa deras te.',
 'Till sist handlar det om rykte. Ett företag med gott rykte får nya kunder, eftersom nöjda kunder berättar för andra. Ett dåligt rykte kan däremot vara svårt att bli av med. – Vi måste alltid hålla vad vi lovar, säger Ali.'],
 [ch('q1', 'detail', 'Vad händer om en enskild firma inte kan betala?', ['Ägaren måste betala med sina egna pengar', 'Staten betalar', 'Firman stänger utan att någon betalar', 'Kunderna betalar'],
     'Om firman inte kan betala, måste ägaren betala med sina egna pengar.', '{事業|じぎょう}が{払|はら}えないときは、{持|も}ち{主|ぬし}が{自分|じぶん}のお{金|かね}で{払|はら}わなければなりません。'),
  tf('q2', 'detail', 'Ägarna av ett aktiebolag kan bara förlora de pengar som de har satt in i bolaget.', True,
     'Det räknas som en egen person, och ägarna kan bara förlora de pengar som de har satt in i bolaget.', '{株式会社|かぶしきがいしゃ}は{独立|どくりつ}した{人|ひと}とみなされ、{持|も}ち{主|ぬし}が{失|うしな}うのは{出|だ}したお{金|かね}だけです。'),
  ch('q3', 'usage', 'Vad är en slogan?', ['En kort mening som är lätt att komma ihåg', 'Ett möte där företag visar sina varor', 'Det som många tycker om ett företag', 'Den som äger ett företag'],
     'Sara skriver därför en kort slogan som är lätt att komma ihåg: ”Te som värmer hela dagen.”', 'スローガンは{覚|おぼ}えやすい{短|みじか}い{言葉|ことば}です。サラは「{一日中|いちにちじゅう}{体|からだ}を{温|あたた}めるお{茶|ちゃ}」というスローガンを{作|つく}りました。'),
  ch('q4', 'inference', 'Varför valde Sara och Ali inte en enskild firma?', ['En enskild firma har bara en ägare', 'En enskild firma är för dyr', 'En enskild firma får inte sälja te', 'En enskild firma kan inte ha en slogan'],
     'Den har bara en ägare, och ägaren och firman räknas som samma person.', '{個人事業|こじんじぎょう}の{持|も}ち{主|ぬし}は{一人|ひとり}だけですが、サラとアリは{二人|ふたり}だからです。'),
  tf('q5', 'inference', 'Enligt texten är ett dåligt rykte lätt att ändra.', False,
     'Ett dåligt rykte kan däremot vara svårt att bli av med.', '{悪|わる}い{評判|ひょうばん}は、なかなか{消|け}すことができません。')])
conv = ('Ni pratar om att börja ett eget företag.',
 ['Vilket företag skulle du vilja ha, och vilken företagsform skulle du välja?', 'Vilken slogan kommer du ihåg från reklam i Japan eller Sverige?',
  'Har du varit på en mässa? Vad visade företagen där?', 'Hur får ett företag gott rykte, tycker du?'])
gk(130, 'foretagsform-och-marknadsforing', 'Företagsform och marknadsföring', '{企業形態|きぎょうけいたい}とマーケティング',
   'Lär dig skillnaden mellan en enskild firma och ett aktiebolag, och hur ett nytt företag kan bli känt och få ett gott rykte.',
   '{個人事業|こじんじぎょう}と{株式会社|かぶしきがいしゃ}の{違|ちが}いと、{新|あたら}しい{会社|かいしゃ}がどうやって{知|し}られ、よい{評判|ひょうばん}を{得|え}るのかを{学|まな}びます。',
   'B1', reading, conv, tags=['företag', 'ekonomi', 'marknadsföring'],
   factSources=[('I en enskild firma räknas ägaren och företaget som samma person, och ägaren svarar för skulderna med sina egna pengar.', 'Bolagsverket: Enskild näringsverksamhet (bolagsverket.se)', 'årligen'),
                ('I ett aktiebolag har ägarna i regel inte personligt ansvar för bolagets skulder.', 'Aktiebolagslagen (2005:551) 1 kap. 3 § (riksdagen.se)', 'årligen')])
