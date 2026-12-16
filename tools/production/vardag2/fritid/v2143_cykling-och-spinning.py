import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.landsvägscykel.1', defSv='En lätt cykel med smala däck och bockat styre, gjord för att cykla fort på släta vägar.',
    defJa='{細|ほそ}いタイヤと{曲|ま}がったハンドルがついた{軽|かる}い{自転車|じてんしゃ}。{平|たい}らな{道|みち}を{速|はや}く{走|はし}るためのもの。')

reading = ('Från spinning till Vätternrundan', [
 'Lars började med cykling när han slutade spela fotboll. Först gick han på spinning på gymmet två kvällar i veckan. På spinningcykeln vrider man själv upp motståndet, och ledaren ropar: ”Nu kommer en lång backe – stå upp och trampa!”',
 'Efter ett år ville Lars cykla ute. Han köpte en landsvägscykel med smala däck och lärde sig att växla i tid före backarna. Han har alltid cykelhjälm.',
 'Hans kompis Per har en terrängcykel och cyklar hellre på stigar i skogen. Där är det stenigt, och i nedförsbackarna måste man bromsa försiktigt.',
 'I juni cyklade Lars Vätternrundan, ett långt lopp runt sjön Vättern. Han körde i en grupp från sin klubb. De turades om att ligga först, och de andra låg på hjul bakom och sparade kraft. Ibland hamnade de i en stor klunga med andra cyklister.',
 '– Det var det jobbigaste jag har gjort, säger Lars efteråt. – Men nästa år vill jag göra det igen.',
 ], [
  ch('q1', 'detail', 'Hur började Lars träna?', ['Han gick på spinning på gymmet.', 'Han cyklade på stigar i skogen.', 'Han cyklade Vätternrundan.', 'Han spelade fotboll med Per.'],
     'Först gick han på spinning på gymmet två kvällar i veckan.', '{最初|さいしょ}は{週|しゅう}に{二回|にかい}、ジムでスピニングに{通|かよ}いました。'),
  ch('q2', 'usage', 'Vad händer när man vrider upp motståndet på en spinningcykel?', ['Det blir tyngre att trampa.', 'Sadeln blir högre.', 'Musiken blir högre.', 'Cykeln åker framåt.'],
     'På spinningcykeln vrider man själv upp motståndet, och ledaren ropar: ”Nu kommer en lång backe – stå upp och trampa!”', '{負荷|ふか}を{上|あ}げると、ペダルが{重|おも}くなります。だから{長|なが}い{坂|さか}のように{感|かん}じます。'),
  ch('q3', 'detail', 'Var cyklar Per helst?', ['På stigar i skogen', 'Inomhus på gymmet', 'På stora vägar', 'Runt en sjö'],
     'Hans kompis Per har en terrängcykel och cyklar hellre på stigar i skogen.', 'ペールはマウンテンバイクで{森|もり}の{小道|こみち}を{走|はし}るほうが{好|す}きです。'),
  tf('q4', 'inference', 'Lars cyklade ensam hela vägen runt Vättern.', False,
     'Han körde i en grupp från sin klubb.', 'ラーシュはクラブの{仲間|なかま}とグループで{走|はし}りました。'),
  tf('q5', 'usage', 'Den som ligger på hjul behöver mindre kraft än den som ligger först.', True,
     'De turades om att ligga först, och de andra låg på hjul bakom och sparade kraft.', '{後|うし}ろにぴったりつくと{風|かぜ}が{弱|よわ}くなるので、{先頭|せんとう}の{人|ひと}より{力|ちから}を{節約|せつやく}できます。'),
 ])
conv = ('Ni pratar om cykling: att cykla till jobbet, på gymmet och som tävling.',
 ['Hur ofta cyklar du? Vart cyklar du?', 'Har du provat spinning? Vad tyckte du?', 'Skulle du hellre ha en landsvägscykel eller en terrängcykel? Varför?', 'Finns det stora cykellopp i Japan som Vätternrundan?'])
v2(143, 'cykling-och-spinning', 'Cykling och spinning', 'サイクリングとスピニング',
   'Lär dig prata om olika sorters cykling, från spinning på gymmet till långa lopp i grupp, och förstå hur cyklister sparar kraft.',
   'ジムでのスピニングからグループで{走|はし}る{長|なが}いレースまで、いろいろなサイクリングについて{話|はな}し、{選手|せんしゅ}が{力|ちから}を{節約|せつやく}する{方法|ほうほう}を{理解|りかい}できるようになります。',
   'B1', reading, conv, tags=['fritid', 'cykling', 'träning'])
