import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.arrangemang.2', explanation={'sv': 'Samma melodi kan låta helt olika med olika arrangemang: lugnt med bara ett piano eller stort och starkt med många instrument. Den som skriver arrangemanget bestämmer vilka instrument som spelar och när.',
    'ja': '{同|おな}じメロディーでも、アレンジによってまったく{違|ちが}って{聞|き}こえます。ピアノだけで{静|しず}かにすることも、たくさんの{楽器|がっき}で{大|おお}きく{力強|ちからづよ}くすることもできます。アレンジを{書|か}く{人|ひと}が、どの{楽器|がっき}がいつ{演奏|えんそう}するかを{決|き}めます。'})

reading = ('Från replokal till topplista', [
 'Efter spelningen på kaféet spelar Kenjis band in en demo i replokalen. De lägger ut den på nätet. Några veckor senare hör en producent, Lisa, av sig. Hon har producerat skivor åt flera kända band och vill arbeta med dem.',
 'Lisa skickar demon till ett litet skivbolag i Stockholm. Skivbolaget tycker om låtarna, och i maj skriver bandet på ett skivkontrakt. – Nu är vi riktiga musiker, säger Maja och skrattar.',
 'Lisa gör ett nytt arrangemang av den bästa låten, med piano och trummor. Skivbolaget vill släppa den som singel först, och sedan en hel skiva i höst.',
 'Nästan ingen köper skivor i dag. De flesta streamar musiken i mobilen. Därför är det viktigt att komma med på en stor spellista. Två veckor efter släppet har singeln hundratusen lyssnare och ligger på plats tolv på topplistan.',
 'Bandet får inte mycket pengar varje gång någon lyssnar. Men eftersom Kenji har skrivit låten får han också pengar på ett annat sätt. Organisationen Stim betalar ut pengar till låtskrivare när deras musik spelas på radio och i butiker. – Det blir kanske ingen hitlåt, säger Kenji. Men det är vår låt.',
 ], [
  ch('q1', 'detail', 'Var spelar bandet in sin demo?', ['I replokalen', 'I en stor kyrka', 'På kaféet', 'Hemma hos Lisa'],
     'Efter spelningen på kaféet spelar Kenjis band in en demo i replokalen.', '{練習室|れんしゅうしつ}で{録音|ろくおん}します。'),
  ch('q2', 'detail', 'Vad gör Lisa med demon?', ['Hon skickar den till ett skivbolag', 'Hon släpper den som singel', 'Hon lägger ut den på nätet', 'Hon gör den till en film'],
     'Lisa skickar demon till ett litet skivbolag i Stockholm.', 'ストックホルムの{小|ちい}さなレコード{会社|がいしゃ}に{送|おく}ります。'),
  ch('q3', 'inference', 'Varför är det viktigt att komma med på en spellista?', ['De flesta streamar musiken', 'Skivor är för dyra', 'Radion spelar inga nya låtar', 'Bandet vill inte ha en skiva'],
     'De flesta streamar musiken i mobilen. Därför är det viktigt att komma med på en stor spellista.', 'ほとんどの{人|ひと}がスマートフォンで{音楽|おんがく}をストリーミングするからです。'),
  tf('q4', 'detail', 'Singeln kom på första plats på topplistan.', False,
     '… ligger på plats tolv på topplistan.', 'ヒットチャートの12{位|い}でした。'),
  tf('q5', 'inference', 'Kenji får pengar när låten spelas på radio.', True,
     'Organisationen Stim betalar ut pengar till låtskrivare när deras musik spelas på radio och i butiker.', '{作曲|さっきょく}をしたので、ラジオで{流|なが}れるとお{金|かね}がもらえます。'),
 ])
conv = ('Ni pratar om hur musik görs, släpps och lyssnas på i dag.',
 ['Hur lyssnar du mest på musik: på skiva, på radio eller i en app?', 'Har du någon egen spellista? Vad finns på den?', 'Vilken var den största hitlåten när du var ung?', 'Tycker du att musiker får betalt nog för sin musik?'])
v3(22, 'musikproduktion', 'Musikproduktion', '{音楽制作|おんがくせいさく}',
   'Lär dig berätta om vägen från en enkel inspelning i replokalen till en låt som alla kan höra, vad en producent och ett skivbolag gör och hur ny musik når sina lyssnare i dag.',
   '{練習室|れんしゅうしつ}での{簡単|かんたん}な{録音|ろくおん}から、{誰|だれ}でも{聞|き}ける{曲|きょく}になるまでの{道|みち}のり、プロデューサーとレコード{会社|がいしゃ}の{仕事|しごと}、{今|いま}の{新|あたら}しい{音楽|おんがく}がリスナーに{届|とど}くしくみについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['musik', 'kultur', 'fritid'],
   factSources=[{'text': 'Stim betalar ut ersättning till upphovspersoner när deras musik spelas offentligt, till exempel på radio och i butiker.', 'source': 'Stim (Svenska tonsättares internationella musikbyrå)', 'checked': '2026-11-26', 'recheck': 'årligen'}])
