import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.amorteringskrav.1', defSv='Regler om hur mycket man minst måste betala tillbaka på ett bolån varje år.',
    explanation={'sv': 'Amorteringskravet är regler från staten. Om bolånet är mer än hälften av bostadens värde måste man betala tillbaka minst en procent av lånet per år, och om det är mer än 70 procent minst två procent. Reglerna ska göra att familjer inte får för stora skulder.',
                 'ja': '「amorteringskrav」は{国|くに}の{規則|きそく}です。{住宅|じゅうたく}ローンが{住宅|じゅうたく}の{価値|かち}の{半分|はんぶん}を{超|こ}えると{毎年|まいとし}{最低|さいてい}1パーセント、70パーセントを{超|こ}えると{最低|さいてい}2パーセントを{返済|へんさい}しなければなりません。{家庭|かてい}が{借金|しゃっきん}を{抱|かか}えすぎないための{規則|きそく}です。'})
reading = ('En vecka med ny lägenhet', [
 'Kenji och Sara har köpt en lägenhet i Uppsala. Den första veckan har de mycket att göra, både med flytten och med banken.',
 'Kenji jobbar hemma två dagar i veckan. Han ansluter sin bärbara dator till en dockningsstation på skrivbordet. Då kan han använda en stor skärm, för datorn själv har bara två portar. Mobilen laddar han med en USB-kabel.',
 'Saras gamla stationära dator startar inte alls. – Det är nog nätaggregatet, säger Kenji. I en butik erbjuder de en ny dator med räntefri delbetalning. – Vi läser villkoren först, säger Sara.',
 'Innan Sara lämnar in den gamla datorn sparar hon sina bilder. Sedan tar hon bort gamla filer och tömmer papperskorgen.',
 'På eftermiddagen ska de träffa en rådgivare på banken. Kenji slår på platstjänsten i mobilen, så att kartappen hittar vägen till kontoret. Där förklarar rådgivaren amorteringskravet. Eftersom lånet är mer än hälften av lägenhetens värde, måste de betala tillbaka en del av det varje år. – Amorteringen gör skulden mindre, säger hon. Räntan är priset för att låna.'],
 [ch('q1', 'detail', 'Varför använder Kenji en dockningsstation?', ['Datorn har bara två portar.', 'Datorn startar inte.', 'Mobilen behöver laddas.', 'Han vill hitta vägen till banken.'],
     'Då kan han använda en stor skärm, för datorn själv har bara två portar.', 'パソコン{自体|じたい}にはポートが{二|ふた}つしかないので、ドッキングステーションを{使|つか}うと{大|おお}きな{画面|がめん}が{使|つか}えます。'),
  tf('q2', 'inference', 'Sara vill veta mer innan hon köper en ny dator.', True,
     '– Vi läser villkoren först, säger Sara.', 'サラは「まず{条件|じょうけん}を{読|よ}もう」と{言|い}っているので、{買|か}う{前|まえ}によく{知|し}りたいのだとわかります。'),
  ch('q3', 'usage', 'Vad gör man för att ta bort filer helt från datorn?', ['Man tömmer papperskorgen.', 'Man laddar mobilen.', 'Man slår på platstjänsten.', 'Man byter nätaggregat.'],
     'Sedan tar hon bort gamla filer och tömmer papperskorgen.', 'ファイルを{消|け}したあと、ごみ{箱|ばこ}を{空|から}にすると{完全|かんぜん}に{消|き}えます。'),
  tf('q4', 'detail', 'Kenji använder kartappen för att hitta en butik.', False,
     'Kenji slår på platstjänsten i mobilen, så att kartappen hittar vägen till kontoret.', 'ケンジが{地図|ちず}アプリで{探|さが}しているのは、{店|みせ}ではなく{銀行|ぎんこう}の{事務所|じむしょ}への{道|みち}です。'),
  ch('q5', 'detail', 'Vad gör amorteringen enligt rådgivaren?', ['Den gör skulden mindre.', 'Den är priset för att låna.', 'Den gör lägenheten dyrare.', 'Den är räntefri.'],
     '– Amorteringen gör skulden mindre, säger hon.', 'アドバイザーによると、{元金返済|がんきんへんさい}によって{借金|しゃっきん}が{減|へ}ります。')])
conv = ('Du har flyttat och pratar med en vän om dator, mobil och lån.',
 ['Vad gör du när datorn plötsligt inte startar?', 'Har du platstjänster på i mobilen? När behöver du dem?',
  'Vad tycker du om erbjudanden med räntefri delbetalning?', 'Hur fungerar bolån och amortering i Japan jämfört med Sverige?'])
v4(14, 'datorn-mobilen-och-bolanet', 'Datorn, mobilen och bolånet', 'パソコン、スマホと{住宅|じゅうたく}ローン',
   'Lär dig prata om tekniska problem med dator och mobil, och förstå vad banken säger om att betala tillbaka ett bolån.',
   'パソコンやスマートフォンのトラブルについて{話|はな}し、{住宅|じゅうたく}ローンの{返済|へんさい}について{銀行|ぎんこう}の{説明|せつめい}を{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['vardag', 'dator', 'bolån'])
