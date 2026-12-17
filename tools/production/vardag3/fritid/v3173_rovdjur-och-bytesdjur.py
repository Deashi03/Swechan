import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.lodjur.1', defSv='Ett stort kattdjur med kort svans, mörka prickar på kroppen och svarta tofsar på öronen.',
    defJa='{短|みじか}い{尾|お}と{体|からだ}の{黒|くろ}っぽい{斑点|はんてん}、{耳|みみ}の{先|さき}の{黒|くろ}い{房毛|ふさげ}が{特徴|とくちょう}の{大|おお}きなネコ{科|か}の{動物|どうぶつ}。')
fix('s.tass.1', defSv='Foten på ett djur med hår på kroppen, till exempel en katt, en hund eller en björn.')
fix('s.fredad.2', defSv='Om en plats eller en tid: där man får vara i fred och lugn och ro.')

reading = ('De stora rovdjuren', [
 'I Sverige finns fyra stora rovdjur: björn, varg, lodjur och järv. De är alla köttätare utom björnen, som är en allätare. Björnen äter mycket bär och gräs, men ibland jagar den också.',
 'Det finns många fler björnar än vargar i landet. Vargen jagar oftast i grupp, och dess vanligaste bytesdjur är älg och rådjur. Med sina huggtänder kan den fånga ett byte som är mycket större än den själv.',
 'Lodjuret är Sveriges enda vilda kattdjur. Det har stora, mjuka tassar och vassa klor. Lodjuret smyger tyst fram mot sitt byte, ofta ett rådjur, och tar det med ett snabbt hopp. Järven lever mest i fjällen och äter bland annat ren. Den kan gå långt i djup snö.',
 'Alla fyra är skygga, och det är mycket ovanligt att de skadar människor. Men ibland tar vargar och björnar tamdjur, till exempel får. Därför är de stora rovdjuren en fråga som många i Sverige har starka åsikter om.',
 'Rovdjuren är fredade enligt lag. Men myndigheterna kan ibland tillåta licensjakt, till exempel på björn och lodjur. En del tycker att det finns för många rovdjur, andra att de behöver mer skydd. Bytesdjuren, som älg, rådjur och hare, är växtätare. Människor jagar också sådant vilt varje höst.',
 ], [
 ch('q1', 'detail', 'Vilket av de stora rovdjuren är en allätare?', ['Björnen', 'Vargen', 'Lodjuret', 'Järven'],
    'De är alla köttätare utom björnen, som är en allätare.', 'クマだけが{雑食動物|ざっしょくどうぶつ}です。'),
 ch('q2', 'detail', 'Vilka är vargens vanligaste bytesdjur?', ['Älg och rådjur', 'Får och kor', 'Ekorre och hare', 'Fisk och fåglar'],
    '… dess vanligaste bytesdjur är älg och rådjur.', 'オオカミのおもな{獲物|えもの}はヘラジカとノロジカです。'),
 ch('q3', 'usage', 'Hur jagar lodjuret?', ['Det smyger tyst fram och hoppar snabbt', 'Det springer långt efter bytet', 'Det jagar i stora grupper', 'Det väntar i vattnet'],
    'Lodjuret smyger tyst fram mot sitt byte … och tar det med ett snabbt hopp.', '{静|しず}かに{忍|しの}び{寄|よ}って、すばやく{跳|と}びかかります。'),
 tf('q4', 'detail', 'Det finns fler vargar än björnar i Sverige.', False,
    'Det finns många fler björnar än vargar i landet.', 'クマのほうがずっと{多|おお}いです。'),
 tf('q5', 'inference', 'Människor i Sverige har olika åsikter om licensjakt på rovdjur.', True,
    'En del tycker att det finns för många rovdjur, andra att de behöver mer skydd.', '{意見|いけん}が{分|わ}かれています。'),
 ])
conv = ('Ni pratar om rovdjur och bytesdjur i Sverige och i ert eget land.',
 ['Vilka rovdjur finns där du kommer ifrån?', 'Skulle du vilja se en varg eller en björn i naturen?', 'Vad tycker du om licensjakt på rovdjur?', 'Hur kan man skydda tamdjur mot rovdjur?'])
v3(173, 'rovdjur-och-bytesdjur', 'Rovdjur och bytesdjur', '{肉食獣|にくしょくじゅう}と{獲物|えもの}になる{動物|どうぶつ}',
   'Lär dig om Sveriges fyra stora rovdjur, vad de äter och hur de jagar, och varför rovdjuren och jakten på dem är en fråga som många har starka åsikter om.',
   'スウェーデンの4{種|しゅ}の{大型肉食獣|おおがたにくしょくじゅう}について、{何|なに}を{食|た}べ、どのように{狩|か}りをするのか、そしてなぜ{肉食獣|にくしょくじゅう}とその{狩猟|しゅりょう}について{多|おお}くの{人|ひと}が{強|つよ}い{意見|いけん}をもっているのかを{学|まな}びます。',
   'B1', reading, conv, tags=['natur', 'djur', 'däggdjur'])
