import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# s.sträcka.2 hör till tiomodul 159 men visas på ordkortet här; ”punkt” är ännu inte känt.
fix('s.sträcka.2', defSv='En rak linje som har en början och ett slut.',
    defJa='{始|はじ}まりと{終|お}わりがある、まっすぐな{線|せん}。')
fix('s.förflyttning.1',
    defSv='Hur långt och åt vilket håll något har flyttats, räknat i en rak linje från början till slut.',
    defJa='{始|はじ}めから{終|お}わりまでをまっすぐ{結|むす}んで{数|かぞ}えた、どれだけ、どちらの{向|む}きに{移|うつ}ったか。',
    examples=[{'sv': 'Förflyttningen är bara 300 meter, men vi gick mycket längre.', 'ja': '{変位|へんい}は300メートルだけですが、{私|わたし}たちはもっと{長|なが}い{距離|きょり}を{歩|ある}きました。'},
              {'sv': 'När man springer runt en sjö och kommer tillbaka till samma plats, är förflyttningen noll.', 'ja': '{湖|みずうみ}の{周|まわ}りを{走|はし}って{同|おな}じ{場所|ばしょ}に{戻|もど}ってくると、{変位|へんい}はゼロです。'}],
    explanation={'sv': 'I vardagen betyder förflyttning att man flyttar sig eller något. I fysiken visar förflyttningen hur långt och åt vilket håll man har kommit från platsen där man började. Vilken väg man har tagit spelar ingen roll. Om du går till affären och hem igen, har du kanske gått två kilometer, men förflyttningen är noll.',
                 'ja': '{日常|にちじょう}では「förflyttning」は{移動|いどう}することを{意味|いみ}します。{物理|ぶつり}では、{始|はじ}めた{場所|ばしょ}からどれだけ、どちらの{向|む}きに{移|うつ}ったか（{変位|へんい}）を{表|あらわ}します。どの{道|みち}を{通|とお}ったかは{関係|かんけい}ありません。お{店|みせ}まで{行|い}って{家|いえ}に{帰|かえ}ると、{歩|ある}いたのは2キロでも、{変位|へんい}はゼロです。'})
fix('s.startpunkt.1',
    defSv='Det ställe där något börjar, till exempel en resa, ett lopp eller en linje.',
    defJa='{何|なに}かが{始|はじ}まる{場所|ばしょ}。たとえば{旅行|りょこう}、レース、{線|せん}の{始|はじ}まるところ。',
    examples=[{'sv': 'Startpunkten för loppet är vid skolan.', 'ja': 'レースの{出発点|しゅっぱつてん}は{学校|がっこう}のそばです。'}],
    explanation={'sv': 'Startpunkten är det ställe där något börjar, till exempel en resa, ett lopp eller en linje. I matematik och fysik ritar man ofta en pil från en startpunkt. Man kan också säga att en idé är startpunkten för ett arbete.',
                 'ja': '「startpunkt」は、{旅行|りょこう}、レース、{線|せん}などが{始|はじ}まる{場所|ばしょ}です。{数学|すうがく}や{物理|ぶつり}では、{始点|してん}から{矢印|やじるし}をよく{描|か}きます。アイデアが{仕事|しごと}の{出発点|しゅっぱつてん}になる、のようにも{使|つか}います。'})
fix('s.slutpunkt.1', defSv='Det ställe där en rörelse, en väg eller en linje slutar.',
    defJa='{動|うご}きや{道|みち}、{線|せん}が{終|お}わる{場所|ばしょ}。')
fix('s.fågelvägen.1', explanation={
    'sv': 'Fågelvägen betyder avståndet i en rak linje, som om man kunde flyga som en fågel. Det är oftast kortare än vägen man måste gå eller köra, eftersom vägarna sällan är raka. Man hör det när någon vill förklara att två platser egentligen ligger nära varandra.',
    'ja': '「fågelvägen」は、{鳥|とり}のように{飛|と}べるとしたときの、まっすぐな{線|せん}での{距離|きょり}です。{道|みち}はまっすぐなことが{少|すく}ないので、ふつう{実際|じっさい}に{歩|ある}いたり{車|くるま}で{行|い}ったりする{距離|きょり}より{短|みじか}くなります。{二|ふた}つの{場所|ばしょ}が{本当|ほんとう}は{近|ちか}いと{説明|せつめい}したいときによく{聞|き}きます。'})
fix('s.tur-och-retur.1', examples=[{'sv': 'Jag åker tur och retur till Uppsala i dag.', 'ja': '{今日|きょう}はウプサラまで{往復|おうふく}します。'}])
reading = ('Hur långt har Sara gått?', [
 'Sara bor i Uppsala. En lördag går hon från sitt hus till en affär för att köpa bröd. Huset är startpunkten för hennes promenad, och affären är slutpunkten.',
 'Vägen är inte rak. Hon går runt en park och tar en liten omväg över ett torg. Hennes telefon visar att hon har gått 1 200 meter. Det är sträckan som hon har gått, alltså hela vägen.',
 'Men avståndet mellan huset och affären är bara 600 meter fågelvägen. I fysiken kallar man den raka linjen från startpunkten till slutpunkten för förflyttning. Förflyttningen har både en storlek och en riktning, till exempel 600 meter mot norr.',
 'Sträckan har ingen riktning. Den är bara ett tal, till exempel 1 200 meter. Förflyttningen visar däremot också åt vilket håll man har kommit. När man beskriver en rörelse i fysiken, behöver man ofta veta båda.',
 'Sara köper bröd och går samma väg hem. Promenaden tur och retur blir 2 400 meter. Men eftersom hon är tillbaka vid huset, är förflyttningen noll.'],
 [ch('q1', 'detail', 'Hur lång sträcka går Sara till affären?', ['1 200 meter', '600 meter', '2 400 meter', 'Noll meter'],
     'Hennes telefon visar att hon har gått 1 200 meter.', '{彼女|かのじょ}の{電話|でんわ}は、1200メートル{歩|ある}いたことを{示|しめ}しています。'),
  tf('q2', 'detail', 'Avståndet fågelvägen mellan huset och affären är 600 meter.', True,
     'Men avståndet mellan huset och affären är bara 600 meter fågelvägen.', '{家|いえ}と{店|みせ}の{直線距離|ちょくせんきょり}は600メートルだけです。'),
  tf('q3', 'inference', 'Saras förflyttning är störst när hon har kommit hem igen.', False,
     'Men eftersom hon är tillbaka vid huset, är förflyttningen noll.', '{家|いえ}に{戻|もど}ったので、{変位|へんい}はゼロです。{歩|ある}いた{距離|きょり}は{長|なが}くなっても、{変位|へんい}は{大|おお}きくなりません。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Bron var stängd, så vi fick ta en …”', ['omväg', 'startpunkt', 'riktning', 'rörelse'],
     'Hon går runt en park och tar en liten omväg över ett torg.', '「omväg」はふつうより{長|なが}い{道|みち}、つまり{遠回|とおまわ}りのことです。'),
  ch('q5', 'inference', 'Vad har förflyttningen som sträckan inte har?', ['En riktning', 'En längd i meter', 'En startpunkt', 'Ett tal'],
     'Sträckan har ingen riktning.', '{道|みち}のりには{向|む}きがありません。{変位|へんい}には{大|おお}きさと{向|む}きの{両方|りょうほう}があります。')])
conv = ('Ni pratar om hur ni rör er i vardagen.',
 ['Hur lång sträcka går du en vanlig dag?', 'Brukar du ta en omväg ibland? Varför?',
  'Hur långt är det fågelvägen från ditt hem till jobbet eller skolan?', 'När har din förflyttning varit noll, fast du har gått långt?'])
gk(27, 'stracka-och-forflyttning', 'Sträcka och förflyttning', '{道|みち}のりと{変位|へんい}',
   'Lär dig skilja mellan sträckan, alltså hela vägen som man har gått, och förflyttningen, den raka linjen från början till slut med en riktning.',
   '{歩|ある}いた{道|みち}{全体|ぜんたい}である{道|みち}のりと、{始|はじ}めから{終|お}わりまでの{向|む}きのあるまっすぐな{線|せん}である{変位|へんい}を{区別|くべつ}できるようになります。',
   'B1', reading, conv, tags=['fysik', 'mekanik'])
