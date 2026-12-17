import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.varningsläte.1', examples=[
    {'sv': 'När katten kom gjorde fågeln ett högt varningsläte.', 'ja': 'ネコが{来|く}ると、その{鳥|とり}は{大|おお}きな{警戒|けいかい}の{声|こえ}を{上|あ}げました。'},
    {'sv': 'Fågelns varningsläte fick alla småfåglar att gömma sig.', 'ja': 'その{鳥|とり}の{警戒|けいかい}の{声|こえ}で、{小鳥|ことり}たちはみんな{隠|かく}れました。'}])
fix('s.späck.1',
    defSv='Ett tjockt lager av fett under huden hos valar och andra djur i kalla hav. Det håller dem varma i det kalla vattnet.',
    defJa='クジラなど、{冷|つめ}たい{海|うみ}にすむ{動物|どうぶつ}の{皮膚|ひふ}の{下|した}にある{厚|あつ}い{脂肪|しぼう}の{層|そう}。{冷|つめ}たい{水|みず}の{中|なか}で{体|からだ}を{温|あたた}かく{保|たも}つ。',
    examples=[
    {'sv': 'Valen har ett tjockt lager späck under huden.', 'ja': 'クジラの{皮膚|ひふ}の{下|した}には{厚|あつ}い{脂肪|しぼう}の{層|そう}があります。'},
    {'sv': 'Djuren i Arktis lever på sitt späck när de inte hittar mat.', 'ja': '{北極|ほっきょく}の{動物|どうぶつ}は、{食|た}べ{物|もの}が{見|み}つからないとき、{皮下脂肪|ひかしぼう}をたくわえにして{生|い}きのびます。'}],
    explanation={
    'sv': 'Späck är det tjocka lagret av fett som valar och andra djur i kalla hav har under huden. Späcket isolerar mot kylan, ungefär som en varm jacka, och det är också ett förråd av energi när djuret inte hittar mat. Förr jagade människor valar för att få späcket och göra olja av det.',
    'ja': '「späck」は、クジラなど{冷|つめ}たい{海|うみ}にすむ{動物|どうぶつ}の{皮膚|ひふ}の{下|した}にある{厚|あつ}い{脂肪|しぼう}の{層|そう}です。{暖|あたた}かい{上着|うわぎ}のように{寒|さむ}さを{防|ふせ}ぎ、{食|た}べ{物|もの}が{見|み}つからないときのエネルギーの{蓄|たくわ}えにもなります。{昔|むかし}は、この{脂肪|しぼう}をとって{油|あぶら}を{作|つく}るために、クジラが{狩|か}られていました。'})
fix('s.bifångst.1', explanation={
    'sv': 'Bifångst betyder djur som hamnar i fiskarnas nät eller på krokar fast fiskarna egentligen ville fånga en annan art. Det kan vara fiskar, fåglar, tumlare eller andra däggdjur. Däggdjur och fåglar som fastnar i nät under vattnet kan inte komma upp och andas, och därför dör de. Med nya sorters nät och ljudsignaler försöker man minska bifångsten.',
    'ja': '「bifångst」は、{漁師|りょうし}が{本来|ほんらい}とろうとしていた{種|しゅ}とは{別|べつ}の{動物|どうぶつ}が、{網|あみ}や{釣|つ}り{針|ばり}にかかってしまうことです。{魚|さかな}や{鳥|とり}、ネズミイルカやほかの{哺乳類|ほにゅうるい}などがかかります。{水中|すいちゅう}で{網|あみ}にからまった{哺乳類|ほにゅうるい}や{鳥|とり}は、{息|いき}をしに{上|あ}がれないため{死|し}んでしまいます。{新|あたら}しい{種類|しゅるい}の{網|あみ}や{音|おと}の{信号|しんごう}を{使|つか}って、{混獲|こんかく}を{減|へ}らす{努力|どりょく}がされています。'})
reading = ('En lördag med djur', [
 'Jonas bor i ett gammalt hus på landet. Grannen har höns, och varje morgon gal tuppen tidigt. – Jag behöver ingen väckarklocka, brukar Jonas säga.',
 'Efter frukosten sitter han på trappan med en kopp kaffe och tittar på fåglarna. En koltrast letar mat i gräset, och en skata hackar i en gammal brödbit. Uppe på taket sitter två kråkor och tittar ner på dem.',
 'Plötsligt kommer grannens katt. Koltrasten gör ett högt varningsläte, och alla fåglar flaxar upp i träden. Bara kråkorna sitter kvar. De är inte rädda för en katt.',
 'På eftermiddagen tar Jonas sin dotter Elsa till ett museum i stan. Där finns en utställning om djur i havet. Elsa står länge framför en stor isbjörn. På en skylt står det att isbjörnar och valar har ett tjockt lager späck som håller dem varma i det kalla vattnet.',
 'I nästa rum handlar det om tumlare i Östersjön. Många av dem dör som bifångst, eftersom de fastnar i fiskarnas nät. – Det är synd om dem, säger Elsa. Kan man inte göra andra nät?'],
 [ch('q1', 'detail', 'Varför behöver Jonas ingen väckarklocka?', ['Tuppen gal tidigt varje morgon.', 'Han vaknar av kråkorna.', 'Elsa väcker honom.', 'Han sover aldrig länge.'],
     'Grannen har höns, och varje morgon gal tuppen tidigt.', 'となりの{家|いえ}のおんどりが{毎朝|まいあさ}{早|はや}く{鳴|な}くので、{目覚|めざ}まし{時計|どけい}はいりません。'),
  ch('q2', 'detail', 'Vad gör skatan?', ['Den hackar i en brödbit.', 'Den letar mat i gräset.', 'Den sitter på taket.', 'Den gör ett varningsläte.'],
     'En koltrast letar mat i gräset, och en skata hackar i en gammal brödbit.', 'カササギは{古|ふる}いパンのかけらをつついています。'),
  tf('q3', 'inference', 'Kråkorna är inte rädda för katten.', True,
     'De är inte rädda för en katt.', 'カラスはネコを{怖|こわ}がらず、{屋根|やね}にとまったままです。'),
  ch('q4', 'usage', 'Vad betyder det att fåglarna flaxar upp i träden?', ['De flyger snabbt upp med vingarna.', 'De sjunger i träden.', 'De hoppar långsamt upp.', 'De bygger bo i träden.'],
     'Koltrasten gör ett högt varningsläte, och alla fåglar flaxar upp i träden.', '「flaxa」は{翼|つばさ}をばたばたさせることです。{鳥|とり}たちは{急|いそ}いで{羽|は}ばたいて{木|き}に{飛|と}び{上|あ}がります。'),
  tf('q5', 'detail', 'Tumlarna i Östersjön dör för att de inte har späck.', False,
     'Många av dem dör som bifångst, eftersom de fastnar i fiskarnas nät.', 'ネズミイルカが{死|し}ぬのは、{漁師|りょうし}の{網|あみ}にかかってしまうからです。')])
conv = ('Ni pratar om fåglar där ni bor och om djur i havet.',
 ['Vilka fåglar ser du ofta där du bor?', 'Vaknar du av fåglar eller andra ljud på morgonen?',
  'Har du sett en val, en isbjörn eller en tumlare?', 'Vad kan man göra för att skydda djuren i havet?'])
v4(22, 'faglar-i-tradgarden-och-djur-i-havet', 'Fåglar i trädgården och djur i havet', '{庭|にわ}の{鳥|とり}と{海|うみ}の{動物|どうぶつ}',
   'Lär dig berätta om vanliga fåglar och vad de gör, och förstå enkla texter om djur i havet och hur de skyddas.',
   'よく{見|み}る{鳥|とり}とそのようすについて{話|はな}し、{海|うみ}の{動物|どうぶつ}とその{保護|ほご}についての{簡単|かんたん}な{文章|ぶんしょう}がわかるようになります。',
   'B1', reading, conv, tags=['vardag', 'fritid', 'natur'])
