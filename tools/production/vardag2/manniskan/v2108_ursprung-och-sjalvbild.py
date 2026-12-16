import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Svensk eller japansk?', [
 'Saki är tjugotre år och född och uppvuxen i Malmö. Hennes mamma kommer från Japan och hennes pappa från Sverige. Hon har svensk nationalitet, men hon har ett japanskt ursprung.',
 'Hon hade en lycklig uppväxt. Hemma pratade de både svenska och japanska. Varje kväll sjöng mamma en japansk vaggvisa. Saki kan den fortfarande utantill.',
 'Som tonåring hade Saki en svår självbild. I skolan tyckte hon att hon var för japansk, och i Japan kände hon sig för svensk. Hon visste inte vilket land hon kunde identifiera sig med.',
 'När hon var tjugo bodde hon ett år i Osaka för att hitta sig själv. Där läste hon en bok av en författare med samma bakgrund. Hon kände igen sig i nästan varje sida.',
 'I dag tänker Saki annorlunda. – Jag behöver inte välja, säger hon. Jag är både svensk och japansk. Med mina vänner i Malmö och med min mormor i Osaka kan jag vara mig själv. Det viktigaste är att få vara sig själv.',
 ], [
  ch('q1', 'detail', 'Var är Saki född?', ['I Malmö', 'I Osaka', 'I Tokyo', 'I Stockholm'],
     'Saki är tjugotre år och född och uppvuxen i Malmö.', 'サキはマルメで{生|う}まれ{育|そだ}ちました。'),
  tf('q2', 'detail', 'Sakis mamma sjöng en svensk vaggvisa varje kväll.', False,
     'Varje kväll sjöng mamma en japansk vaggvisa.', 'お{母|かあ}さんが{毎晩歌|まいばんうた}ったのは{日本|にほん}の{子守唄|こもりうた}です。'),
  ch('q3', 'inference', 'Varför hade Saki en svår självbild som tonåring?', ['Hon kände sig inte riktigt hemma i något av länderna.', 'Hon hade inga vänner.', 'Hon tyckte inte om skolan.', 'Hon ville bo i ett tredje land.'],
     'I skolan tyckte hon att hon var för japansk, och i Japan kände hon sig för svensk.', 'サキは{学校|がっこう}では{日本人|にほんじん}すぎると、{日本|にほん}ではスウェーデン{人|じん}すぎると{感|かん}じていました。'),
  ch('q4', 'usage', 'Vad betyder det att Saki ”kände igen sig” i boken?', ['Boken liknade hennes eget liv.', 'Hon hade läst boken förut.', 'Hon kände författaren.', 'Boken var på svenska.'],
     'Hon kände igen sig i nästan varje sida.', '{本|ほん}のほとんどどのページにも、{自分|じぶん}と{似|に}たところがありました。'),
  tf('q5', 'inference', 'I dag tycker Saki att hon måste välja ett land.', False,
     '– Jag behöver inte välja, säger hon.', 'サキは{今|いま}、どちらかを{選|えら}ぶ{必要|ひつよう}はないと{思|おも}っています。'),
 ])
conv = ('Ni pratar om var man kommer ifrån och vem man är.',
 ['Var är du född och uppvuxen?', 'Vilken plats identifierar du dig mest med?', 'Har du läst en bok eller sett en film där du kände igen dig?', 'När kan du vara dig själv mest?'])
v2(108, 'ursprung-och-sjalvbild', 'Ursprung och självbild', 'ルーツと{自己像|じこぞう}',
   'Lär dig berätta var du kommer ifrån, hur din uppväxt var och hur du ser på dig själv.',
   '{自分|じぶん}がどこから{来|き}たか、どんなふうに{育|そだ}ったか、{自分|じぶん}をどう{見|み}ているかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'identitet', 'familj'])
