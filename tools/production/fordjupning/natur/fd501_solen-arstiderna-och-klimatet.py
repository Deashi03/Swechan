import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Varför vi har årstider', [
 'Jordens axel lutar ungefär 23 grader. När jorden går runt solen under ett år, lutar därför norra halvklotet ibland mot solen och ibland bort från den. Det är orsaken till årstiderna, inte avståndet till solen.',
 'Vid sommarsolståndet i juni lutar norra halvklotet som mest mot solen. Solen står då som högst på himlen, och dagen är som längst. Norr om polcirkeln går solen inte ner alls. Vid vintersolståndet i december är det tvärtom: solen står lågt, och längst i norr kommer den inte upp över horisonten. Mellan de två solstånden kommer dagjämningarna. Vid höstdagjämningen i september är dag och natt ungefär lika långa över hela jorden.',
 'När solen står högt, kommer solstrålningen in rakt mot marken, och samma energi värmer en mindre yta. När solen står lågt, sprids energin över en större yta, och det blir kallare. Därför blir det varmt på sommaren och kallt på vintern.',
 'Jorden skickar också ut energi igen, som värmestrålning. Vissa gaser i luften, till exempel koldioxid och vattenånga, stoppar en del av värmestrålningen, så att den inte går ut i rymden. Det fungerar ungefär som i ett växthus, där glaset håller kvar värmen. Utan den här effekten skulle jorden vara över trettio grader kallare.',
 'Klimatet beror också på höjden. Högt uppe i bergen är det kallare, det blåser mer och luften är tunnare. Ett sådant bergsklimat finns på högfjället i Sverige, ovanför trädgränsen. Vid forskningsstationer i fjällen, till exempel i Abisko, mäter forskarna hur snön, isen och växterna förändras när klimatet blir varmare.'],
 [ch('q1', 'detail', 'Vad är orsaken till årstiderna?', ['Att jordens axel lutar', 'Avståndet till solen', 'Att solen blir varmare', 'Att månen går runt jorden'],
     'Det är orsaken till årstiderna, inte avståndet till solen.', '{季節|きせつ}があるのは{地軸|ちじく}が{傾|かたむ}いているからで、{太陽|たいよう}との{距離|きょり}のためではありません。'),
  tf('q2', 'detail', 'Vid höstdagjämningen är dag och natt ungefär lika långa.', True,
     'Vid höstdagjämningen i september är dag och natt ungefär lika långa över hela jorden.', '9{月|がつ}の{秋分|しゅうぶん}には、{地球|ちきゅう}のどこでも{昼|ひる}と{夜|よる}の{長|なが}さがほぼ{同|おな}じになります。'),
  ch('q3', 'inference', 'Varför blir det kallare när solen står lågt?', ['Energin sprids över en större yta', 'Solen skickar ut mindre ljus', 'Det blir mer koldioxid', 'Jorden kommer längre bort från solen'],
     'När solen står lågt, sprids energin över en större yta, och det blir kallare.', '{太陽|たいよう}が{低|ひく}いと、エネルギーが{広|ひろ}い{面|めん}に{広|ひろ}がるので{寒|さむ}くなります。'),
  ch('q4', 'usage', 'Vad gör koldioxid och vattenånga med värmestrålningen?', ['De stoppar en del av den', 'De gör den starkare', 'De gör den till ljus', 'De skickar den till solen'],
     'Vissa gaser i luften, till exempel koldioxid och vattenånga, stoppar en del av värmestrålningen, så att den inte går ut i rymden.', '{二酸化炭素|にさんかたんそ}や{水蒸気|すいじょうき}は、{熱放射|ねつほうしゃ}の{一部|いちぶ}が{宇宙|うちゅう}に{出|で}ていかないように{止|と}めます。'),
  tf('q5', 'detail', 'På högfjället är luften tjockare än längre ner.', False,
     'Högt uppe i bergen är det kallare, det blåser mer och luften är tunnare.', '{高|たか}い{山|やま}の{上|うえ}は{寒|さむ}く、{風|かぜ}が{強|つよ}く、{空気|くうき}が{薄|うす}いです。')])
conv = ('Ni pratar om ljus, mörker och årstider.',
 ['Hur firar man sommarsolståndet eller midsommar i Sverige och i Japan?', 'Hur skulle det vara att leva där solen inte går ner på sommaren?',
  'Vilken årstid tycker du bäst om? Varför?', 'Skulle du vilja arbeta på en forskningsstation i fjällen?'])
fd(501, 'solen-arstiderna-och-klimatet', 'Solen, årstiderna och klimatet', '{太陽|たいよう}、{季節|きせつ}、{気候|きこう}',
   'Lär dig förklara varför vi har årstider, vad som händer vid solstånden och dagjämningarna och hur solens strålning värmer jorden.',
   'なぜ{季節|きせつ}があるのか、{夏至|げし}・{冬至|とうじ}や{春分|しゅんぶん}・{秋分|しゅうぶん}に{何|なに}が{起|お}きるのか、そして{太陽|たいよう}の{放射|ほうしゃ}がどう{地球|ちきゅう}を{温|あたた}めるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['klimat', 'astronomi'])
