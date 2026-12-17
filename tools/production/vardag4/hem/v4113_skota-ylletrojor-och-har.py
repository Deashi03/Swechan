import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('En söndag med ull och hår', [
 'Det är söndag, och Yuki har bestämt sig för att ta hand om sina ylletröjor. Förra vintern tvättade hon en mössa i för varmt vatten. Den filtade sig och blev så liten att den bara passar ett litet barn nu.',
 'Nu tvättar hon tröjorna för hand i kallt vatten med ett ylletvättmedel som innehåller lanolin. Sedan ska hon krama ur vattnet försiktigt. – Man får aldrig vrida ur ull, sa hennes mamma alltid. Då tappar tröjan formen.',
 'När tröjorna har torkat tar hon fram noppborttagaren. Den gamla grå tröjan är full av små bollar, men efter fem minuter ser den nästan ny ut. Kappan borstar hon med en klädborste.',
 'Då ser hon något tråkigt: hennes favoritkofta har tre små malhål på ena ärmen. – Nu måste jag laga koftan och lägga ullkläderna i påsar i garderoben, säger hon.',
 'Efteråt är det dags för håret. Hon har en hårinpackning i håret i tio minuter och sköljer sedan ur den. Till sist har hon lite hårolja i topparna och sätter upp håret med en hårsnodd.',
 'På kvällen sätter hon sig i soffan med en kopp te. Både tröjorna och håret känns mjuka igen.'],
 [ch('q1', 'detail', 'Varför är Yukis mössa så liten nu?', ['Den filtade sig i för varmt vatten.', 'Den var gjord för ett barn.', 'Mal har ätit av den.', 'Hon vred ur den för hårt.'],
     'Den filtade sig och blev så liten att den bara passar ett litet barn nu.', '{熱|あつ}すぎるお{湯|ゆ}で{洗|あら}ったため、ニット{帽|ぼう}がフェルトのようになって{縮|ちぢ}み、{小|ちい}さな{子|こ}どもにしか{合|あ}わなくなりました。'),
  ch('q2', 'usage', 'Hur ska man få ut vattnet ur en ylletröja?', ['Man kramar ur det försiktigt.', 'Man vrider ur det hårt.', 'Man borstar det med en klädborste.', 'Man lägger tröjan i varmt vatten.'],
     'Sedan ska hon krama ur vattnet försiktigt.', 'ウールはねじって{絞|しぼ}らず、そっと{押|お}して{水|みず}を{出|だ}します。ねじると{形|かたち}が{崩|くず}れてしまいます。'),
  tf('q3', 'detail', 'Yuki använder noppborttagaren på kappan.', False,
     'Kappan borstar hon med en klädborste.', '{毛玉取|けだまと}りを{使|つか}うのは{古|ふる}いセーターで、コートには{洋服|ようふく}ブラシをかけます。'),
  tf('q4', 'inference', 'Det finns troligen mal i Yukis garderob.', True,
     'Då ser hon något tråkigt: hennes favoritkofta har tre små malhål på ena ärmen.', 'カーディガンに{虫食|むしく}いの{穴|あな}があるので、クローゼットに{衣蛾|いが}がいると{考|かんが}えられます。'),
  ch('q5', 'detail', 'Var har Yuki håroljan?', ['I topparna', 'På hela huvudet', 'På ylletröjan', 'På händerna'],
     'Till sist har hon lite hårolja i topparna och sätter upp håret med en hårsnodd.', 'ユキはヘアオイルを{毛先|けさき}に{少|すこ}しつけて、ヘアゴムで{髪|かみ}をまとめます。')])
conv = ('Ni pratar om hur ni tar hand om kläder av ull och om ert hår.',
 ['Hur tvättar du dina ylletröjor?', 'Har du varit med om att en tröja har filtat sig eller fått malhål?',
  'Vad gör du för att håret ska må bra?', 'Vilka produkter för kläder och hår är vanliga i Japan?'])
v4(113, 'skota-ylletrojor-och-har', 'Sköta ylletröjor och hår', 'ウールのセーターと{髪|かみ}の{手入|てい}れ',
   'Lär dig berätta hur du tvättar och sköter kläder av ull så att de inte förstörs, och hur du tar hand om håret hemma.',
   'ウールの{服|ふく}をだめにしないための{洗|あら}い{方|かた}や{手入|てい}れのしかたと、{家|いえ}での{髪|かみ}のケアについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['kläder', 'hygien'])
