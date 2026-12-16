import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Ett krig som förändrade vardagen', [
 'I juni 1914 sköts Franz Ferdinand, som skulle ta över makten i Österrike, i Sarajevo. Några veckor senare kom krigsutbrottet. Europas stormakter var bundna till varandra i två allianser, och flera länder mobiliserade snabbt sina arméer. Kriget blev ett världskrig.',
 'Många trodde att kriget skulle vara slut till jul. I stället pågick det i fyra år. Omkring tio miljoner soldater stupade, och många av dem som kom hem var krigsinvalider.',
 'Kriget fördes inte bara av soldaterna. På hemmafronten tog kvinnorna över många av männens jobb, ofta i krigsindustrin. Staten använde propaganda för att få folket att stödja kriget.',
 'Sverige höll fast vid sin neutralitet, men kriget påverkade ändå vardagen. Det blev brist på mat, och 1917 infördes ransonering på bröd. Man fick bara köpa så mycket som stod på ransoneringskortet. Samma vår protesterade hungriga människor på gatorna i flera städer. I andra delar av Europa var livsmedelsbristen ännu värre.',
 'Hösten 1918 kom en ny fara: spanska sjukan. Den dödade miljontals människor i hela världen. Den 11 november 1918 började en vapenvila, och året efter skrev man under ett fredsavtal i Versailles.',
 ], [
  ch('q1', 'detail', 'Vad hände i Sarajevo i juni 1914?', ['Franz Ferdinand blev skjuten', 'Kriget tog slut', 'Ett fredsavtal skrevs under', 'Spanska sjukan började'],
     'I juni 1914 sköts Franz Ferdinand, som skulle ta över makten i Österrike, i Sarajevo.', 'オーストリアの{次|つぎ}の{君主|くんしゅ}になるはずだったフランツ・フェルディナントが{撃|う}たれました。', correct=0),
  ch('q2', 'usage', 'Vad betyder det att soldaterna stupade?', ['De dog i kriget', 'De kom hem från kriget', 'De blev sjuka', 'De fick ett nytt jobb'],
     'Omkring tio miljoner soldater stupade, och många av dem som kom hem var krigsinvalider.', '「stupa」は{戦闘|せんとう}で{死|し}ぬという{意味|いみ}です。', correct=1),
  ch('q3', 'detail', 'Vem gjorde männens jobb på hemmafronten?', ['Kvinnorna', 'Soldaterna', 'Barnen', 'Krigsinvaliderna'],
     'På hemmafronten tog kvinnorna över många av männens jobb, ofta i krigsindustrin.', '{女性|じょせい}たちが{男性|だんせい}の{仕事|しごと}を{引|ひ}き{継|つ}ぎました。', correct=1),
  tf('q4', 'detail', 'Sverige var med i kriget på Tysklands sida.', False,
     'Sverige höll fast vid sin neutralitet, men kriget påverkade ändå vardagen.', 'スウェーデンは{中立|ちゅうりつ}でした。'),
  tf('q5', 'inference', 'Människor protesterade eftersom det var brist på mat.', True,
     'Samma vår protesterade hungriga människor på gatorna i flera städer.', '{食|た}べ{物|もの}が{足|た}りなかったので、{同|おな}じ{年|とし}の{春|はる}、いくつもの{町|まち}で{飢|う}えた{人々|ひとびと}が{通|とお}りで{抗議|こうぎ}しました。'),
 ])
conv = ('Ni pratar om hur första världskriget påverkade vanliga människors liv.',
 ['Hur tror du att livet på hemmafronten var?', 'Vad skulle du sakna mest om det blev ransonering i dag?', 'Varför tror du att staten använde propaganda?', 'Är det bra att ett land är neutralt i ett krig?'])
fd(67, 'forsta-varldskrigets-samhallen', 'Första världskrigets samhällen', '{第一次世界大戦期|だいいちじせかいたいせんき}の{社会|しゃかい}',
   'Lär dig berätta om första världskriget och hur det förändrade vardagen, både för soldaterna vid fronten och för människorna på hemmafronten, och om hur det neutrala Sverige påverkades.',
   '{第一次世界大戦|だいいちじせかいたいせん}が、{前線|ぜんせん}の{兵士|へいし}と{銃後|じゅうご}の{人々|ひとびと}の{日常|にちじょう}をどう{変|か}えたか、そして{中立国|ちゅうりつこく}スウェーデンがどんな{影響|えいきょう}を{受|う}けたかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', '1900-talet', 'krig'])
