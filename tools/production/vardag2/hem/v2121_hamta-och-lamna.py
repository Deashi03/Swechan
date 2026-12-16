import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.ta-hem.1', examples=[{'sv': 'Ta hem kläderna från idrotten och tvätta dem.', 'ja': '{体育|たいいく}の{服|ふく}を{家|いえ}に{持|も}ち{帰|かえ}って{洗|あら}いなさい。'}])

reading = ('Vem hämtar i dag?', [
 'Hemma hos Aiko och Erik har de en enkel regel: Erik lämnar av barnen på morgonen, och Aiko har hämtningen på eftermiddagen.',
 'På morgonen skjutsar Erik Mia och Leo. Mia vill att han släpper av henne vid hörnet, en bit från skolan. Hon vill inte att kompisarna ska se henne i pappas bil. Men Leo lämnar han av vid skolans dörr.',
 'Efter skolan är Leo på fritids till fem. Klockan kvart i fem åker Aiko för att hämta upp honom. – Glöm inte att ta hem dina gamla skor, säger en fröken. De har stått här i flera veckor.',
 'Mia har träning på kvällen, men Aiko och Erik måste båda jobba sent. Därför ringer Mia sin kompis Ida. – Kan jag få skjuts med er till träningen? Idas mamma säger ja.',
 'När Aiko kommer hem med Leo hjälper han henne att bära in matkassarna. Sedan går han och bär ut soporna, utan att någon har bett honom.',
 '– Vad har hänt med dig? frågar Aiko och skrattar. – Ingenting, säger Leo. Jag vill bara ha lördagsgodis.',
 ], [
  ch('q1', 'detail', 'Vem har hämtningen på eftermiddagen?', ['Aiko', 'Erik', 'Idas mamma', 'Mia'],
     'Hemma hos Aiko och Erik har de en enkel regel: Erik lämnar av barnen på morgonen, och Aiko har hämtningen på eftermiddagen.', '{午後|ごご}のお{迎|むか}えはアイコの{担当|たんとう}です。'),
  ch('q2', 'inference', 'Varför vill Mia bli avsläppt vid hörnet?', ['Hon vill inte att kompisarna ser henne i pappas bil.', 'Hon vill gå längre.', 'Bilen kan inte köra fram till skolan.', 'Leo vill gå med henne.'],
     'Hon vill inte att kompisarna ska se henne i pappas bil.', 'ミアは、お{父|とう}さんの{車|くるま}に{乗|の}っているのを{友|とも}だちに{見|み}られたくないのです。'),
  tf('q3', 'detail', 'Leo har lämnat kvar sina skor på fritids.', True,
     'De har stått här i flera veckor.', 'レオの{靴|くつ}は{何週間|なんしゅうかん}も{学童|がくどう}に{置|お}いたままでした。'),
  ch('q4', 'usage', 'Vad frågar Mia när hon vill ha skjuts?', ['Om hon kan åka med i Idas bil', 'Om hon kan låna en cykel', 'Om Ida kan komma hem till henne', 'Om träningen är inställd'],
     '– Kan jag få skjuts med er till träningen?', '「skjuts」は{車|くるま}で{送|おく}ってもらうことです。ミアはイーダの{家族|かぞく}の{車|くるま}に{乗|の}せてもらいたいのです。'),
  tf('q5', 'detail', 'Aiko ber Leo att bära ut soporna.', False,
     'Sedan går han och bär ut soporna, utan att någon har bett honom.', 'レオは{誰|だれ}にも{頼|たの}まれずに、{自分|じぶん}からごみを{出|だ}します。'),
 ])
conv = ('Ni pratar om att hämta och lämna barn, och om att få skjuts.',
 ['Vem hämtade och lämnade dig när du var barn?', 'Brukar du ge eller få skjuts? Vart?', 'Hur delar man upp hämtning och lämning i en familj, tycker du?', 'Går barn till skolan själva i Japan? Och i Sverige?'])
v2(121, 'hamta-och-lamna', 'Hämta och lämna', '{送|おく}り{迎|むか}え',
   'Lär dig prata om att lämna och hämta barn, ge och be om skjuts och dela upp sysslorna i familjen.',
   '{子|こ}どもの{送|おく}り{迎|むか}えや、{車|くるま}で{送|おく}ってもらうこと・{送|おく}ってあげること、{家族|かぞく}での{用事|ようじ}の{分担|ぶんたん}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['familj', 'vardag', 'barn'])
