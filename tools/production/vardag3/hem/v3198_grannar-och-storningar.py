import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Ett lyhört hus', [
 'Johan har flyttat in i en lägenhet i ett gammalt hus i Örebro. Han tycker om den, men huset är mycket lyhört. Han hör när grannen går i trappan och när någon spolar på toaletten.',
 'En fredag kväll står han vid tvättstället och borstar tänderna. Då börjar musik dunka genom väggen. Basen är så hög att han inte kan sova. Samtidigt skäller en hund någonstans i huset.',
 'Nästa morgon går han ner till trapphuset. På anslagstavlan sitter husets ordningsregler. Där står att det ska vara tyst kvällstid, efter klockan tio.',
 'Johan knackar på hos grannen, en ung man som heter Simon. – Förlåt om jag stör, säger Johan, men musiken hördes i går kväll. Simon blir röd. – Oj, jag trodde inte att det hördes. Det ska inte hända igen.',
 'På lördagen städar Johan badrummet. Han gör rent toaletten med toalettborsten och hänger upp en ren handduk. På kvällen är det tyst i huset, och han sover gott för första gången på en vecka.',
 ], [
  ch('q1', 'usage', 'Vad betyder det att huset är lyhört?', ['Man hör mycket ljud från grannarna.', 'Huset är mycket gammalt.', 'Det är kallt i huset.', 'Huset ligger nära en väg.'],
     'Han hör när grannen går i trappan och när någon spolar på toaletten.', '{建物|たてもの}が「lyhört」だと、{隣人|りんじん}の{音|おと}がよく{聞|き}こえます。'),
  ch('q2', 'detail', 'Var står Johan när musiken börjar?', ['Vid tvättstället', 'I trapphuset', 'I köket', 'Hos Simon'],
     'En fredag kväll står han vid tvättstället och borstar tänderna.', 'ヨハンは{洗面台|せんめんだい}の{前|まえ}で{歯|は}をみがいています。'),
  tf('q3', 'detail', 'Enligt ordningsreglerna ska det vara tyst efter klockan tio.', True,
     'Där står att det ska vara tyst kvällstid, efter klockan tio.', '{規則|きそく}には、{夜|よる}10{時|じ}{以降|いこう}は{静|しず}かにすると{書|か}いてあります。'),
  tf('q4', 'inference', 'Simon visste att hans musik hördes hos Johan.', False,
     '– Oj, jag trodde inte att det hördes.', 'シモンは、{音楽|おんがく}が{聞|き}こえているとは{思|おも}っていませんでした。'),
  ch('q5', 'inference', 'Varför sover Johan gott på lördagen?', ['Det är tyst i huset.', 'Han har flyttat.', 'Hunden har slutat skälla för alltid.', 'Han har städat sovrummet.'],
     'På kvällen är det tyst i huset, och han sover gott för första gången på en vecka.', 'その{夜|よる}は{建物|たてもの}が{静|しず}かだったので、ヨハンはよく{眠|ねむ}れました。'),
 ])
conv = ('Ni pratar om att bo nära grannar.',
 ['Har du bott i ett lyhört hus? Vad hörde du?', 'Vad gör du om en granne stör dig?', 'Vilka ordningsregler finns där du bor?', 'Är det olika att vara granne i Japan och i Sverige?'])
v3(198, 'grannar-och-storningar', 'Grannar och störningar', '{近所|きんじょ}の{人|ひと}と{騒音|そうおん}',
   'Lär dig berätta om ljud från grannar och säga till på ett vänligt sätt när någon stör.',
   '{近所|きんじょ}の{騒音|そうおん}について{話|はな}し、{迷惑|めいわく}なときに{丁寧|ていねい}に{伝|つた}えられるようになります。',
   'B1', reading, conv, tags=['vardag', 'boende', 'grannar'])
