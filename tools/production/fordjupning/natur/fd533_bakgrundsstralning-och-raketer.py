import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.nedräkning.1', defSv='När man räknar bakåt mot noll, till exempel innan en raket skjuts upp eller när det blir nytt år.',
    defJa='ゼロに{向|む}かって{数|かず}を{逆|ぎゃく}に{数|かぞ}えること。ロケットの{打|う}ち{上|あ}げの{前|まえ}や{大|おお}みそかなどに{行|おこな}う。')
reading = ('Att lyssna på universum och resa ut i det', [
 'År 1965 hörde två amerikanska forskare ett svagt brus i sin stora antenn. Det kom från alla håll på himlen, dag och natt. De hade hittat den kosmiska bakgrundsstrålningen, en efterglöd från universums första tid. Strax efter big bang var universum mycket hett och lyste starkt. När universum har expanderat har ljuset blivit svagare och förändrats, och i dag är det mikrovågor.',
 'Den som har sett en gammal tv utan program har faktiskt sett lite av den. En liten del av myrornas krig, det grå bruset på skärmen, kommer från den kosmiska bakgrundsstrålningen.',
 'Mycket svaga signaler från rymden är lätta att störa. Därför bygger man ibland underjordiska laboratorier, där berget skyddar mätinstrumenten. Ett känt exempel finns djupt under ett berg i Japan. För att mäta bakgrundsstrålningen exakt har man också skickat upp satelliter ovanför atmosfären.',
 'För att komma ut i rymden behövs en raket. En raketmotor blåser ut het gas bakåt, och då trycks raketen framåt. En stor raket är byggd av flera raketsteg. När bränslet i ett steg är slut, släpper steget och faller bort. På så sätt blir raketen lättare och kan nå högre fart. Längst upp sitter nyttolasten, till exempel en satellit.',
 'Före varje uppskjutning kommer nedräkningen: tre, två, ett … Sedan lyfter raketen. Många satelliter för tv och väder hamnar i en geostationär bana, ungefär 36 000 kilometer ovanför ekvatorn. Där går de runt jorden lika fort som jorden snurrar, så att de alltid är över samma plats.'],
 [ch('q1', 'detail', 'Vad är den kosmiska bakgrundsstrålningen?', ['En efterglöd från universums första tid', 'Ljus från solen', 'Ljud från en gammal tv', 'Strålning från en raketmotor'],
     'De hade hittat den kosmiska bakgrundsstrålningen, en efterglöd från universums första tid.', '{二人|ふたり}は{宇宙背景放射|うちゅうはいけいほうしゃ}、つまり{宇宙|うちゅう}の{初期|しょき}の{名残|なごり}の{光|ひかり}を{見|み}つけたのです。'),
  tf('q2', 'detail', 'En liten del av myrornas krig på en gammal tv kommer från rymden.', True,
     'En liten del av myrornas krig, det grå bruset på skärmen, kommer från den kosmiska bakgrundsstrålningen.', '{古|ふる}いテレビの{砂|すな}あらしの{一部|いちぶ}は、{宇宙背景放射|うちゅうはいけいほうしゃ}から{来|き}ています。'),
  ch('q3', 'usage', 'Varför bygger man underjordiska laboratorier?', ['Berget skyddar mätinstrumenten mot störningar', 'Det är billigare än att bygga på marken', 'Raketerna skjuts upp därifrån', 'Det är varmare under jorden'],
     'Därför bygger man ibland underjordiska laboratorier, där berget skyddar mätinstrumenten.', '{山|やま}の{岩|いわ}が{測定器|そくていき}を{守|まも}るので、{地下|ちか}に{研究所|けんきゅうじょ}をつくることがあります。'),
  ch('q4', 'inference', 'Varför släpper ett raketsteg när bränslet är slut?', ['Raketen blir lättare och kan nå högre fart', 'Steget ska landa på månen', 'Nyttolasten behöver mer plats', 'Nedräkningen är slut'],
     'På så sätt blir raketen lättare och kan nå högre fart.', 'そうすることでロケットは{軽|かる}くなり、より{速|はや}く{進|すす}めます。'),
  tf('q5', 'inference', 'En geostationär satellit syns alltid på samma ställe på himlen från jorden.', True,
     'Där går de runt jorden lika fort som jorden snurrar, så att de alltid är över samma plats.', '{静止衛星|せいしえいせい}は{地球|ちきゅう}の{自転|じてん}と{同|おな}じ{速|はや}さで{回|まわ}るので、いつも{同|おな}じ{場所|ばしょ}の{上|うえ}にあります。')])
conv = ('Ni pratar om upptäckter i rymden och om rymdresor.',
 ['Minns du myrornas krig på en gammal tv? Vad kallas det på japanska?', 'Vilken upptäckt om universum tycker du är mest fantastisk?',
  'Skulle du vilja se en raketuppskjutning? Var?', 'Vad använder du satelliter till i din vardag, utan att tänka på det?'])
fd(533, 'bakgrundsstralning-och-raketer', 'Bakgrundsstrålning och raketer', '{宇宙背景放射|うちゅうはいけいほうしゃ}とロケット',
   'Lär dig förklara vad den kosmiska bakgrundsstrålningen är och hur den upptäcktes, och beskriva hur en raket tar sig ut i rymden.',
   '{宇宙背景放射|うちゅうはいけいほうしゃ}とは{何|なに}か、どのように{発見|はっけん}されたかを{説明|せつめい}し、ロケットがどのように{宇宙|うちゅう}へ{出|で}るかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['astronomi', 'rymdfart'])
