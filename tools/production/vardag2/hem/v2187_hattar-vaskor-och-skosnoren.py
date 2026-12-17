import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.gympapåse.1', defSv='En påse för träningskläder och skor ofta till idrotten i skolan.',
    defJa='よく{学校|がっこう}の{体育|たいいく}で{使|つか}う、トレーニングウェアや{靴|くつ}を{入|い}れる{袋|ふくろ}。')
fix('s.innerficka.1', examples=[{'sv': 'Mobilen ligger i innerfickan.', 'ja': '{携帯|けいたい}は{内|うち}ポケットに{入|はい}っています。'}])
fix('s.brätte.1', examples=[
    {'sv': 'Hon köpte en hatt med brett brätte mot solen.', 'ja': '{彼女|かのじょ}は{日|ひ}よけに、つばの{広|ひろ}い{帽子|ぼうし}を{買|か}いました。'},
    {'sv': 'Hatten har ett smalt brätte.', 'ja': 'その{帽子|ぼうし}はつばが{狭|せま}いです。'}])

reading = ('Utflykt med klassen', [
 'I morgon ska Nils klass åka på utflykt till en sjö. Han är tolv år och packar själv kvällen innan. Hans mamma Maja tittar på.',
 'Han lägger badkläder och en handduk i gympapåsen. Matlådan och vattenflaskan lägger han i ryggsäcken, som har många fack. Mobilen stoppar han i innerfickan på jackan.',
 'På morgonen tar Nils på sig sin blå keps, men han har den bakfram. – Det ska bli sol hela dagen, säger Maja. Vänd kepsen, så att skärmen skyddar ögonen. Nils suckar, men han gör som hon säger.',
 'Vid bussen står läraren Elin. Hon har en stor hatt med brett brätte. Hennes kollega Per har en svart basker, som han alltid har på sig.',
 'Nils har nya skor. Under promenaden runt sjön går skosnöret upp två gånger, och han får knyta det igen. Efter en timme gör det ont i ena hälen.',
 '– Jag har fått skavsår, säger han till Elin. Hon har något mot skavsår med sig i sin väska. – Nya skor ska man gå in hemma först, säger hon.',
 ], [
  ch('q1', 'detail', 'Var lägger Nils mobilen?', ['I innerfickan på jackan', 'I gympapåsen', 'I ett fack i ryggsäcken', 'I kepsen'],
     'Mobilen stoppar han i innerfickan på jackan.', 'ニルスは{携帯|けいたい}を{上着|うわぎ}の{内|うち}ポケットに{入|い}れます。'),
  ch('q2', 'usage', 'Varför ska Nils vända kepsen?', ['Så att skärmen skyddar ögonen mot solen', 'Så att den inte blåser bort', 'För att den är smutsig', 'För att läraren vill det'],
     'Vänd kepsen, så att skärmen skyddar ögonen.', 'つばで{目|め}を{日差|ひざ}しから{守|まも}るために、キャップを{前|まえ}{向|む}きにします。'),
  tf('q3', 'detail', 'Elin har en basker.', False,
     'Hennes kollega Per har en svart basker, som han alltid har på sig.', 'ベレー{帽|ぼう}をかぶっているのはエリンではなく、{同僚|どうりょう}のペールです。'),
  ch('q4', 'inference', 'Varför får Nils skavsår?', ['Skorna är nya.', 'Han ramlar.', 'Skosnöret är för långt.', 'Han springer för fort.'],
     'Nils har nya skor.', '{新|あたら}しい{靴|くつ}が{足|あし}に{慣|な}れていなかったので、{靴|くつ}ずれができました。'),
  tf('q5', 'inference', 'Elin tycker att man ska använda nya skor hemma innan man går långt i dem.', True,
     'Nya skor ska man gå in hemma först, säger hon.', 'エリンは、{新|あたら}しい{靴|くつ}はまず{家|いえ}で{履|は}いて{慣|な}らすべきだと{言|い}っています。'),
 ])
conv = ('Du packar inför en utflykt en varm dag.',
 ['Vad har du på huvudet när det är sol?', 'Vad packar du i väskan när du ska på utflykt?', 'Har du fått skavsår någon gång? Vad gjorde du?', 'Vilka väskor har barn i skolan i Japan?'])
v2(187, 'hattar-vaskor-och-skosnoren', 'Hattar, väskor och skosnören', '{帽子|ぼうし}・かばん・{靴|くつ}ひも',
   'Lär dig prata om vad du packar och har på dig inför en utflykt, och berätta när skorna gör ont.',
   '{遠足|えんそく}の{前|まえ}に{何|なに}を{詰|つ}めて{何|なに}を{身|み}につけるかを{話|はな}し、{靴|くつ}で{足|あし}が{痛|いた}いときに{伝|つた}えられるようになります。',
   'B1', reading, conv, tags=['kläder', 'väskor', 'skor', 'utflykt'])
