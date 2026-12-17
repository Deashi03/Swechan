import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Ett hus med plats över', [
 'I augusti flyttade Lenas yngsta son till Umeå för att studera. Nu bor Lena och hennes man Per ensamma i det stora huset. – Det tomma boet, säger Per och ler lite. Lena tycker inte att det är roligt. Det är så tyst.',
 'Lena är 55 och mitt i övergångsåldern. På nätterna vaknar hon av värmevallningar och måste sparka av sig täcket. Hennes läkare kallar det klimakteriet och har gett henne råd om hur hon kan sova bättre.',
 'Per har snart pensionsålder. Han har arbetat på samma företag i trettio år och pratar ofta om sin pensionering. – Då ska jag måla om huset och fiska varje dag, säger han. Lena tror inte riktigt på det.',
 'Men varje onsdag blir huset fullt igen. Då kommer barnbarnet Ida, sju år, efter skolan. Hon går på kulturskolan och spelar fiol. Sedan sitter hon och Lena vid köksbordet och pysslar med papper och lim.',
 'En onsdag visar Ida stolt att hon har tappat en tand. Men hon är också ledsen. – Några i klassen mobbar en flicka, säger hon. Lena lyssnar noga och säger att hon ska berätta det för sin lärare. Efteråt tänker Lena att huset kanske inte är så tomt ändå.'],
 [ch('q1', 'detail', 'Varför bor Lena och Per ensamma nu?', ['Sonen har flyttat för att studera.', 'Sonen har gift sig.', 'De har flyttat till ett mindre hus.', 'Sonen arbetar utomlands.'],
     'I augusti flyttade Lenas yngsta son till Umeå för att studera.', '{末|すえ}の{息子|むすこ}がウメオの{大学|だいがく}へ{行|い}くために{引|ひ}っ{越|こ}したからです。'),
  ch('q2', 'usage', 'Vad betyder ordet klimakteriet i texten?', ['Samma sak som övergångsåldern', 'En sorts medicin', 'Ett problem med hjärtat', 'En kurs för att sova'],
     'Hennes läkare kallar det klimakteriet och har gett henne råd om hur hon kan sova bättre.', '「klimakterium」は{医者|いしゃ}が{使|つか}う{言葉|ことば}で、「övergångsålder（{更年期|こうねんき}）」と{同|おな}じ{意味|いみ}です。'),
  tf('q3', 'detail', 'Per har redan gått i pension.', False,
     'Per har snart pensionsålder.', 'ペールはもうすぐ{定年|ていねん}の{年齢|ねんれい}になりますが、まだ{働|はたら}いています。'),
  ch('q4', 'detail', 'Vad gör Ida på kulturskolan?', ['Hon spelar fiol.', 'Hon dansar.', 'Hon målar.', 'Hon spelar teater.'],
     'Hon går på kulturskolan och spelar fiol.', 'イーダは{子|こ}ども{向|む}け{芸術教室|げいじゅつきょうしつ}でバイオリンを{弾|ひ}いています。'),
  tf('q5', 'inference', 'Ida är orolig för en flicka i klassen.', True,
     '– Några i klassen mobbar en flicka, säger hon.', 'クラスでいじめられている{女|おんな}の{子|こ}がいるので、イーダは{悲|かな}しんでいます。')],
)
conv = ('Ni pratar om olika skeden i livet.',
 ['Vad tror du att föräldrar känner när barnen flyttar hemifrån?', 'Vad skulle du vilja göra när du går i pension?',
  'Vad gjorde du på fritiden när du var skolbarn?', 'Hur pratar man om övergångsåldern i Sverige och i Japan?'])
v4(67, 'fran-skolbarn-till-pension', 'Från skolbarn till pension', '{小学生|しょうがくせい}から{定年|ていねん}まで',
   'Lär dig prata om olika skeden i livet: barnens vardag i skolan, kroppens förändringar runt 50 och tiden när barnen flyttar och pensionen närmar sig.',
   '{学校|がっこう}での{子|こ}どもの{日常|にちじょう}、50{歳前後|さいぜんご}の{体|からだ}の{変化|へんか}、{子|こ}どもが{巣立|すだ}ち{定年|ていねん}が{近|ちか}づく{時期|じき}など、{人生|じんせい}のさまざまな{段階|だんかい}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'familj', 'livet'])
