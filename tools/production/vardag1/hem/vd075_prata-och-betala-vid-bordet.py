import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.avbryta.1', examples=[{'sv': 'Det är inte artigt att avbryta.', 'ja': '{人|ひと}の{話|はなし}をさえぎるのは{失礼|しつれい}です。'}])
reading = ('Middag med kollegorna', [
 'Saki går ut och äter med sina kollegor Markus och Anna. Restaurangen är gammal och har inga fönster. Det luktar lite unket där inne, men maten är god.',
 'Vid bordet pratar de om jobbet, om resor och om vädret. – Vädret är alltid ett bra samtalsämne i Sverige, säger Markus och skrattar.',
 'Markus pratar mycket. Han avbryter Anna flera gånger. – Låt mig prata klart, säger Anna till sist. Det är oartigt att avbryta. Saki håller med henne.',
 '– Ska vi dela på notan? frågar Markus. – Nej, vi betalar var för sig, säger Anna. Du har ätit mycket mer än vi! Saki betalar med kort och tar kvittot. Hon frågar om man ska ge dricks. – Man måste inte, men man kan ge lite om man är nöjd, säger Anna.',
 'Markus har glömt sitt kort, så Anna betalar för honom. – Jag swishar dig i kväll, säger han till Anna. Veckan efter bjuder Anna hem dem på middag. När de har ätit säger Saki: – Tack för maten! Det var mycket gott.'],
 [ch('q1', 'detail', 'Hur luktar det i restaurangen?', ['Lite unket', 'Som kaffe', 'Som blommor', 'Som bröd'],
     'Det luktar lite unket där inne, men maten är god.', '{窓|まど}のない{古|ふる}い{店|みせ}は{少|すこ}しかび{臭|くさ}いですが、{料理|りょうり}はおいしいです。'),
  ch('q2', 'usage', 'Vad betyder det att Markus avbryter Anna?', ['Han börjar prata när hon pratar.', 'Han lyssnar noga på henne.', 'Han går från bordet.', 'Han betalar för henne.'],
     'Han avbryter Anna flera gånger.', 'マルクスは、アンナが{話|はな}しているときに{話|はな}し{始|はじ}めて、{何度|なんど}も{話|はなし}をさえぎります。'),
  tf('q3', 'detail', 'De delar på notan.', False,
     'Nej, vi betalar var för sig, säger Anna.', '{割|わ}り{勘|かん}ではなく、{一人|ひとり}ひとりが{自分|じぶん}の{分|ぶん}を{払|はら}います。'),
  ch('q4', 'detail', 'Hur ska Markus betala tillbaka till Anna?', ['Han swishar henne.', 'Han ger henne kontanter.', 'Han betalar med kort nästa gång.', 'Han bjuder henne på middag.'],
     'Jag swishar dig i kväll, säger han till Anna.', '{今夜|こんや}スウィッシュでアンナにお{金|かね}を{送|おく}ると{言|い}っています。'),
  tf('q5', 'inference', 'Anna tycker att var och en ska betala för sin egen mat.', True,
     'Du har ätit mycket mer än vi!', 'マルクスがたくさん{食|た}べたので、アンナは{割|わ}り{勘|かん}より{別々|べつべつ}に{払|はら}うほうが{公平|こうへい}だと{考|かんが}えています。')])
conv = ('Ni pratar om att äta tillsammans: vad man pratar om vid bordet, vad som är artigt och hur man betalar.',
 ['Vilka samtalsämnen är vanliga vid bordet i Japan?', 'Vad är oartigt att göra vid bordet, tycker du?',
  'Delar ni på notan eller betalar ni var för sig när du äter ute med vänner?', 'Ger man dricks i Japan? Vad tycker du om dricks?'])
vd(75, 'prata-och-betala-vid-bordet', 'Prata och betala vid bordet', '{食卓|しょくたく}での{会話|かいわ}と{支払|しはら}い',
   'Lär dig prata vid bordet på ett artigt sätt, säga hur ni ska betala på restaurangen och tacka för maten.',
   '{食卓|しょくたく}で{礼儀正|れいぎただ}しく{話|はな}し、レストランでどう{支払|しはら}うかを{決|き}め、{食事|しょくじ}のお{礼|れい}を{言|い}えるようになります。',
   'B1', reading, conv, tags=['mat', 'restaurang', 'artighet'])
