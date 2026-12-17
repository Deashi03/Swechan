import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.fuskpäls.1', explanation={
    'sv': 'Fuskpäls ser ut och känns ungefär som päls från djur, men är gjord av ett konstgjort material. Den är alltså inte äkta. Många väljer fuskpäls för att de tycker om djur.',
    'ja': 'フェイクファーは{動物|どうぶつ}の{毛皮|けがわ}のように{見|み}えて、{手触|てざわ}りも{似|に}ていますが、{人工|じんこう}の{素材|そざい}でできています。つまり{本物|ほんもの}ではありません。{動物|どうぶつ}が{好|す}きなので、フェイクファーを{選|えら}ぶ{人|ひと}がたくさんいます。'})
reading = ('Vinterkläder på loppis', [
 'Det är november, och Lisa och Anders går på en stor loppis i Västerås. Det har blivit kallt, och de vill hitta varma kläder utan att betala för mycket.',
 'Anders hittar en brun skinnjacka. Den är gammal men fin. Bredvid hänger en jacka av konstläder som är mycket billigare. – Den riktiga skinnjackan håller längre, säger Lisa. Anders köper den.',
 'Lisa provar ett par kängor av nubuck och ett par skor av mocka. Hon tar kängorna. – Men glöm inte att impregnera dem, säger försäljaren. Annars blir de fläckiga i snön.',
 'Längre bort finns en gammal päls och en pälsmössa. Lisa vill inte ha äkta päls. Hon väljer i stället en mössa av fuskpäls, som ser nästan likadan ut.',
 'Till sist hittar de ett stort, ulligt fårskinn. – Det kan ligga på stolen ute på balkongen, säger Anders. Då kan vi sitta ute och dricka kaffe även i december.'],
 [ch('q1', 'detail', 'Varför väljer Anders den riktiga skinnjackan?', ['Den håller längre.', 'Den är billigare.', 'Den är ny.', 'Den är av konstläder.'],
     '– Den riktiga skinnjackan håller längre, säger Lisa.', '{本物|ほんもの}の{革|かわ}ジャケットのほうが{長持|ながも}ちするからです。'),
  ch('q2', 'usage', 'Varför ska Lisa impregnera kängorna?', ['Så att vatten inte kommer igenom.', 'Så att de blir mjukare.', 'Så att de blir blanka.', 'Så att de blir varmare.'],
     'Annars blir de fläckiga i snön.', '{防水加工|ぼうすいかこう}をすると{水|みず}が{通|とお}りにくくなり、{雪|ゆき}でしみができません。'),
  tf('q3', 'detail', 'Lisa köper en mössa av äkta päls.', False,
     'Hon väljer i stället en mössa av fuskpäls, som ser nästan likadan ut.', 'リサは{本物|ほんもの}の{毛皮|けがわ}ではなく、フェイクファーの{帽子|ぼうし}を{選|えら}びます。'),
  tf('q4', 'inference', 'Lisa tycker inte om att man använder djur till päls.', True,
     'Lisa vill inte ha äkta päls.', '{本物|ほんもの}の{毛皮|けがわ}がほしくないので、フェイクファーを{選|えら}んでいます。'),
  ch('q5', 'inference', 'Varför vill Anders ha fårskinnet på balkongen?', ['Det är varmt att sitta på.', 'Det är vackert att titta på.', 'Det var billigt.', 'Det tål regn.'],
     'Då kan vi sitta ute och dricka kaffe även i december.', '{暖|あたた}かいムートンを{敷|し}けば、12{月|がつ}でも{外|そと}に{座|すわ}れるからです。')])
conv = ('Ni pratar om varma kläder och material.',
 ['Har du kläder eller skor av läder eller mocka?', 'Vad tycker du om äkta päls och fuskpäls?',
  'Brukar du köpa saker på loppis?', 'Hur gör du så att skorna klarar regn och snö?'])
v4(15, 'lader-och-mocka', 'Läder och mocka', '{革|かわ}とスエード',
   'Lär dig prata om kläder och skor av läder, päls och konstgjort material och om hur man sköter dem.',
   '{革|かわ}や{毛皮|けがわ}、{人工|じんこう}の{素材|そざい}の{服|ふく}や{靴|くつ}と、その{手入|てい}れについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'kläder', 'material'])
