import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Tvätt inför besöket', [
 'Aiko har en fin tröja av ylle från sin mamma. Innan hon tvättar den läser hon tvättråden på lappen. Tvättsymbolen visar en hand i vatten. – Den måste jag handtvätta, säger hon.',
 'Eriks favorittröja har fått en fläck av rödvin. Han har på fläckmedel innan han lägger den i maskinen. Tröjan är av syntet, så den torkar snabbt.',
 'Efter tvätten är skjortorna skrynkliga. Erik ställer fram strykbrädan och stryker dem. Aiko tycker inte om att stryka, så hon viker handdukarna i stället.',
 'På lördag kommer Eriks kusin Johan och sover över. Han ska sova på bäddsoffan i vardagsrummet. Klädseln på soffan har fått fläckar, men den går att ta av och tvätta i maskin.',
 'Johan har just köpt en lägenhet i stan. På söndag hyr han och Erik en flyttbil och kör alla hans saker dit. Aiko lånar ut några förvaringslådor till hans kläder och böcker.'],
 [ch('q1', 'detail', 'Vad visar tvättsymbolen på Aikos tröja?', ['En hand i vatten', 'En maskin', 'En sol', 'Ett strykjärn'],
     'Tvättsymbolen visar en hand i vatten.', '{洗濯|せんたく}マークには、{水|みず}の{中|なか}の{手|て}が{描|か}いてあります。'),
  ch('q2', 'usage', 'Vad använder man fläckmedel till?', ['Att ta bort fläckar innan man tvättar', 'Att stryka kläder', 'Att göra tröjor torra', 'Att läsa tvättråd'],
     'Han har på fläckmedel innan han lägger den i maskinen.', 'しみ{抜|ぬ}き{剤|ざい}は、{洗|あら}う{前|まえ}にしみを{取|と}るために{使|つか}います。'),
  tf('q3', 'detail', 'Aiko tycker om att stryka.', False,
     'Aiko tycker inte om att stryka, så hon viker handdukarna i stället.', 'アイコはアイロンがけが{好|す}きではないので、かわりにタオルをたたみます。'),
  tf('q4', 'inference', 'Johan behöver inte ta med sig någon säng när han sover över.', True,
     'Han ska sova på bäddsoffan i vardagsrummet.', 'ヨハンはリビングのソファベッドで{寝|ね}るので、ベッドは{必要|ひつよう}ありません。'),
  ch('q5', 'detail', 'Vad gör Johan och Erik på söndag?', ['De kör Johans saker med en flyttbil.', 'De tvättar klädseln.', 'De köper en bäddsoffa.', 'De handtvättar tröjor.'],
     'På söndag hyr han och Erik en flyttbil och kör alla hans saker dit.', '{日曜日|にちようび}には、ヨハンとエリックが{引|ひ}っ{越|こ}し{用|よう}トラックを{借|か}りて、{荷物|にもつ}を{全部|ぜんぶ}{運|はこ}びます。')])
conv = ('Ni pratar om att ta hand om kläder och textilier hemma: tvättråd, fläckar, att stryka och att tvätta soffan.',
 ['Läser du tvättråden innan du tvättar?', 'Stryker du dina kläder?', 'Hur tar du bort fläckar?', 'Har du en bäddsoffa för gäster hemma?'])
v3(17, 'tvatta-klader-och-textilier', 'Tvätta kläder och textilier', '{衣類|いるい}・{布製品|ぬのせいひん}の{洗濯|せんたく}',
   'Du lär dig att läsa tvättråden i kläderna och att prata om hur man tvättar, stryker och tar hand om olika tyger hemma.',
   '{服|ふく}の{洗濯表示|せんたくひょうじ}を{読|よ}み、いろいろな{生地|きじ}をどう{洗|あら}い、アイロンをかけ、{家|いえ}で{手入|てい}れするかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hemmet', 'städning'])
