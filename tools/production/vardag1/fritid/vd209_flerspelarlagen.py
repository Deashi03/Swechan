import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Fredagskväll på nätet', [
 'När Markus och hans bror Simon var barn spelade de alltid med delad skärm, bredvid varandra i soffan. Nu bor Simon i Umeå, och de ses mest på nätet. Varje fredag klockan nio spelar de tillsammans.',
 'Spelet har ett enspelarläge med en lång berättelse, men bröderna väljer alltid flerspelarläget. Ibland kör de samarbetsläget, där de samarbetar mot spelet. Oftast spelar de i lag mot andra.',
 'Markus bjuder in Simon och två lagkamrater, och alla går in i samma lobby. Där väntar de tills spelet har hittat fyra personer att spela mot. I röstchatten bestämmer de vem som gör vad.',
 'I kväll spelar de rankade matcher. Efter varje match visar poängtavlan vem som var bäst. Den första matchen går bra. Men i den andra börjar det lagga hos Simon. Hans figur står stilla i flera sekunder, och sedan hoppar den plötsligt framåt.',
 '– Förlåt, det är min syster som tittar på film! ropar han. De förlorar matchen. Sedan avslutar bröderna kvällen som de alltid gör: med en duell, bara de två. Simon vinner, trots sitt dåliga internet.'],
 [ch('q1', 'detail', 'Hur spelade bröderna när de var barn?', ['Med delad skärm i soffan', 'På nätet från olika städer', 'Bara i enspelarläget', 'I rankade matcher'],
     'När Markus och hans bror Simon var barn spelade de alltid med delad skärm, bredvid varandra i soffan.', '{子|こ}どものころは、ソファーに{並|なら}んで{画面分割|がめんぶんかつ}で{遊|あそ}んでいました。'),
  ch('q2', 'detail', 'Var väntar spelarna innan matchen börjar?', ['I en lobby', 'I röstchatten', 'På poängtavlan', 'I enspelarläget'],
     'Markus bjuder in Simon och två lagkamrater, och alla går in i samma lobby.', 'みんな{同|おな}じロビーに{入|はい}り、そこで{待|ま}ちます。'),
  ch('q3', 'inference', 'Varför laggar spelet hos Simon?', ['Hans syster använder internet till film', 'Hans dator är för gammal', 'Markus har stängt av spelet', 'De är för många i lobbyn'],
     '– Förlåt, det är min syster som tittar på film! ropar han.', 'シモンの{姉妹|しまい}が{映画|えいが}を{見|み}ているので、インターネットが{遅|おそ}くなったからです。'),
  tf('q4', 'detail', 'Bröderna väljer oftast enspelarläget.', False,
     'Spelet har ett enspelarläge med en lång berättelse, men bröderna väljer alltid flerspelarläget.', '{兄弟|きょうだい}はいつもマルチプレイを{選|えら}びます。'),
  ch('q5', 'usage', 'Vad betyder det att bröderna avslutar med en duell?', ['De spelar bara mot varandra', 'De spelar med fyra andra', 'De slutar spela', 'De samarbetar mot spelet'],
     'Sedan avslutar bröderna kvällen som de alltid gör: med en duell, bara de två.', '「duell」は{二人|ふたり}だけの{対決|たいけつ}で、{兄弟|きょうだい}が{一対一|いったいいち}で{対戦|たいせん}します。')])
conv = ('Ni ska spela på nätet i kväll och bestämmer hur ni ska spela.',
 ['Spelar du hellre ensam eller tillsammans med andra?', 'Tycker du bäst om att samarbeta eller att spela mot andra?',
  'Vad gör du när spelet börjar lagga?', 'Vilka spel spelade du med delad skärm när du var barn?'])
vd(209, 'flerspelarlagen', 'Flerspelarlägen', 'マルチプレイのモード',
   'Lär dig att prata om att spela tillsammans med andra på nätet: att samarbeta eller tävla, att samlas före en match och att förklara när internet är för långsamt.',
   'オンラインでほかの{人|ひと}と{一緒|いっしょ}に{遊|あそ}ぶことについて、{協力|きょうりょく}するか{対戦|たいせん}するか、{試合|しあい}の{前|まえ}に{集|あつ}まること、インターネットが{遅|おそ}いときの{説明|せつめい}を{話|はな}せるようになります。',
   'B1', reading, conv, tags=['spel', 'datorspel'])
