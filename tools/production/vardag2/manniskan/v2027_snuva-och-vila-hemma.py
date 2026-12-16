import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.nysning.1', defSv='När luft plötsligt kommer ut genom näsan och munnen med ett högt ljud.',
    defJa='{空気|くうき}が{急|きゅう}に{大|おお}きな{音|おと}を{立|た}てて{鼻|はな}や{口|くち}から{出|で}ること。')
fix('s.Vårdguiden.1', usageNote={'sv': 'Vårdguiden är namnet på tjänsten. När man ringer dit får man råd av en sjuksköterska. I dag säger de flesta bara 1177.',
    'ja': '「Vårdguiden」はサービスの{名前|なまえ}です。{電話|でんわ}すると、{看護師|かんごし}からアドバイスをもらえます。{今|いま}ではほとんどの{人|ひと}が「1177」とだけ{言|い}います。'},
    synonyms=[{'senseId': 's.sjukvårdsrådgivning.1', 'relation': 'near'}])

reading = ('Jonas blir förkyld', [
 'På måndag morgon vaknar Jonas med snuva. Han är täppt i näsan och har ont i halsen. Han tänker först gå till jobbet ändå.',
 'Men på bussen har han rinnande näsa, och han har glömt näsdukar. Han sitter och snörvlar. En kvinna bredvid honom flyttar till en annan plats efter hans tredje nysning.',
 'På jobbet säger hans chef Eva: – Du ska inte vara här. Gå hem och vila upp dig. Om man är sjuk ska man stanna hemma, så att inte fler blir sjuka.',
 'Hemma får Jonas feber. Han ligger till sängs i två dagar. Han läser på Vårdguiden vad han kan göra själv: dricka mycket, vila och ta det lugnt. Där står också när man ska ringa 1177.',
 'Hans syster Elsa skickar ett meddelande: ”Krya på dig! Säg till om du behöver mat.” På torsdagen är febern borta, och på måndagen är Jonas tillbaka på jobbet.',
 ], [
  ch('q1', 'detail', 'Hur mår Jonas på måndag morgon?', ['Han har snuva och ont i halsen.', 'Han har ont i magen.', 'Han har ont i benet.', 'Han mår bra.'],
     'Han är täppt i näsan och har ont i halsen.', 'ヨナスは{鼻|はな}が{詰|つ}まっていて、のどが{痛|いた}いです。'),
  ch('q2', 'inference', 'Varför flyttar kvinnan på bussen?', ['Hon vill inte bli sjuk.', 'Hon ska gå av.', 'Hon vill sitta vid fönstret.', 'Hon känner Jonas.'],
     'En kvinna bredvid honom flyttar till en annan plats efter hans tredje nysning.', 'ヨナスが3{回|かい}くしゃみをしたので、{女|おんな}の{人|ひと}は{風邪|かぜ}がうつらないように{席|せき}を{移|うつ}りました。'),
  tf('q3', 'detail', 'Eva vill att Jonas ska stanna på jobbet.', False,
     'Gå hem och vila upp dig.', 'エヴァは「{家|いえ}に{帰|かえ}って{休|やす}みなさい」と{言|い}っています。'),
  ch('q4', 'detail', 'Var läser Jonas råd om vad han kan göra själv?', ['På Vårdguiden', 'I tidningen', 'I en bok från biblioteket', 'I ett meddelande från Elsa'],
     'Han läser på Vårdguiden vad han kan göra själv: dricka mycket, vila och ta det lugnt.', 'ヨナスはVårdguidenで、{自分|じぶん}でできること（たくさん{飲|の}む、{休|やす}む、のんびりする）を{読|よ}みます。'),
  tf('q5', 'usage', 'När Elsa skriver ”Krya på dig!” hoppas hon att Jonas blir frisk snart.', True,
     '”Krya på dig!', '「Krya på dig!」は「お{大事|だいじ}に、{早|はや}くよくなってね」という{意味|いみ}です。'),
 ])
conv = ('Ni pratar om att vara förkyld och om vad man gör när man är sjuk.',
 ['Vad gör du när du är förkyld?', 'Går man till jobbet eller skolan med snuva i Japan? Och i Sverige?', 'Är det oartigt att snörvla eller att snyta sig bland andra? Vad tycker du?', 'Vad säger man till någon som är sjuk på japanska?'])
v2(27, 'snuva-och-vila-hemma', 'Snuva och vila hemma', '{鼻風邪|はなかぜ}と{家|いえ}での{休養|きゅうよう}',
   'Lär dig berätta att du är förkyld, säga att du stannar hemma och önska någon att den blir frisk snart.',
   '{風邪|かぜ}をひいたことを{伝|つた}え、{家|いえ}で{休|やす}むと{言|い}い、{病気|びょうき}の{人|ひと}に「お{大事|だいじ}に」と{言|い}えるようになります。',
   'B1', reading, conv, tags=['vardag', 'hälsa', 'sjukdom'])
