import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.trädtopp.1', examples=[{'sv': 'En fågel sitter högst upp i trädtoppen.', 'ja': '{鳥|とり}が{木|き}のてっぺんにとまっています。'}])
reading = ('Ett träd från rot till topp', [
 'Takeshi följer med på en tur i skogen utanför Umeå. Guiden Maria stannar vid ett stort och gammalt träd. – Ett träd har tre huvuddelar, säger hon: rötterna, stammen och trädkronan.',
 'Hon börjar nerifrån. – Under marken har trädet ett stort rotsystem. Tallen har en lång pålrot som går rakt ner, och därför står den stadigt. Granen har sina rötter nära ytan, så när det stormar faller den lättare. En bit bort ligger ett träd som har fallit, med rötterna i luften.',
 'Sedan lägger hon handen på stammen. – Barken skyddar trädet. Under barken går vatten och näring upp och ner i trädet.',
 'Högt upp delar sig stammen i grenar, och grenarna delar sig i kvistar. På kvistarna sitter knoppar, där nya löv och barr kommer ut på våren. Alla grenar tillsammans bildar trädkronan. I en björk bredvid sjunger en fågel i trädtoppen, och solen lyser igenom det gröna lövverket.',
 'Till sist visar Maria en gammal ihålig asp och en stubbe där någon har tagit ner ett träd. – Även döda träd är viktiga, säger hon. Fåglar, insekter och svampar bor i dem.'],
 [ch('q1', 'detail', 'Vilka tre huvuddelar har ett träd, enligt Maria?', ['Rötterna, stammen och trädkronan', 'Barken, grenarna och knopparna', 'Grenarna, kvistarna och löven', 'Toppen, stubben och barken'],
     'Ett träd har tre huvuddelar, säger hon: rötterna, stammen och trädkronan.', '{根|ね}、{幹|みき}、{樹冠|じゅかん}の{三|みっ}つです。'),
  ch('q2', 'detail', 'Varför står tallen stadigt?', ['Den har en lång pålrot', 'Den har tjock bark', 'Den har många grenar', 'Den växer nära andra träd'],
     'Tallen har en lång pålrot som går rakt ner, och därför står den stadigt.', 'マツには{長|なが}い{主根|しゅこん}があるので、しっかり{立|た}っています。'),
  ch('q3', 'usage', 'Vad betyder lövverket i texten?', ['Alla löv på trädet tillsammans', 'En gren utan löv', 'Barken på stammen', 'Rötterna under marken'],
     'I en björk bredvid sjunger en fågel i trädtoppen, och solen lyser igenom det gröna lövverket.', '「lövverk」は{木|き}の{葉|は}{全体|ぜんたい}のことです。{日|ひ}の{光|ひかり}が{緑|みどり}の{葉|は}のあいだから{差|さ}し{込|こ}みます。'),
  tf('q4', 'detail', 'Nya löv och barr kommer ut ur knopparna på våren.', True,
     'På kvistarna sitter knoppar, där nya löv och barr kommer ut på våren.', '{春|はる}になると、{芽|め}から{新|あたら}しい{葉|は}や{針葉|しんよう}が{出|で}てきます。'),
  tf('q5', 'inference', 'Maria tycker att döda träd ska tas bort från skogen.', False,
     '– Även döda träd är viktiga, säger hon.', 'マリアは、{枯|か}れた{木|き}も{鳥|とり}や{虫|むし}、キノコのすみかとして{大切|たいせつ}だと{言|い}っています。')])
conv = ('Ni pratar om träd och vad de betyder för er.',
 ['Finns det ett träd som du minns från när du var barn?', 'Har du klättrat i träd? Hur högt kom du?',
  'Varför tror du att döda träd är viktiga i skogen?', 'Vilka träd är vanliga i Japan och i Sverige?'])
v3(200, 'tradets-delar', 'Trädets delar', '{木|き}の{部分|ぶぶん}',
   'Lär dig vad trädets delar heter från roten till toppen, vad varje del gör och varför även döda träd är viktiga i skogen.',
   '{根|ね}から{木|き}のてっぺんまで、{木|き}の{各部分|かくぶぶん}の{名前|なまえ}とそれぞれの{働|はたら}き、そして{枯|か}れた{木|き}も{森|もり}にとって{大切|たいせつ}な{理由|りゆう}を{学|まな}びます。',
   'B1', reading, conv, tags=['natur', 'växter', 'träd'])
