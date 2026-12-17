import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.kollektivavtal.1', defSv='Ett avtal mellan fackföreningar och arbetsgivare om löner och villkor för alla som arbetar inom ett område.')
reading = ('Tillsammans är vi starka', [
 'Med industrialiseringen växte en ny arbetarklass fram i Sverige. Arbetarna hade låga löner och långa arbetsdagar, och många familjer levde i fattigdom. En arbetare ensam kunde inte ändra något. Därför började arbetarna organisera sig.',
 'Så växte arbetarrörelsen fram. Arbetarna bildade fackföreningar, och 1898 bildades LO, som samlade de fackliga organisationerna. Ett vanligt sätt att ställa krav var att strejka. Arbetsgivarna svarade ibland med lockout, eller tog in strejkbrytare som gjorde arbetet i stället.',
 'År 1909 kom storstrejken, när omkring 300 000 arbetare slutade arbeta. Strejken gick inte bra för arbetarna, men rörelsen fortsatte att växa. Med tiden började fackföreningarna och arbetsgivarna skriva kollektivavtal om löner och arbetstider.',
 'År 1890 gick tiotusentals människor i en stor demonstration i Stockholm på första maj. De krävde att en arbetsdag skulle vara högst åtta timmar. Socialdemokratin blev arbetarrörelsens politiska idé, och Socialdemokraterna bildades 1889. En av de första ledarna var Hjalmar Branting. Arbetarrörelsen arbetade också för allmän rösträtt.',
 'Arbetarrörelsen var en av flera stora folkrörelser. En annan rörelse ville att folk skulle sluta dricka brännvin. I rörelserna lärde sig vanliga människor att hålla möten, läsa och diskutera. Känslan av gemenskap var stark: tillsammans var de starka.',
 ], [
  ch('q1', 'inference', 'Varför började arbetarna organisera sig?', ['En arbetare ensam kunde inte ändra något', 'De ville bli fabriksägare', 'De hade för mycket fritid', 'Kungen sa att de skulle göra det'],
     'En arbetare ensam kunde inte ändra något. Därför började arbetarna organisera sig.', '{一人|ひとり}では{何|なに}も{変|か}えられなかったからです。', correct=3),
  ch('q2', 'usage', 'Vad gjorde arbetsgivarna vid en lockout?', ['De lät inte arbetarna arbeta', 'De gav arbetarna högre lön', 'De gick med i facket', 'De demonstrerade på första maj'],
     'Arbetsgivarna svarade ibland med lockout, eller tog in strejkbrytare som gjorde arbetet i stället.', 'ロックアウトでは、{雇|やと}い{主|ぬし}が{労働者|ろうどうしゃ}を{働|はたら}かせませんでした。', correct=2),
  ch('q3', 'detail', 'Vad krävde människorna i demonstrationen på första maj 1890?', ['Högst åtta timmars arbete om dagen', 'En ny kung', 'Lägre skatter för fabriksägare', 'Mer brännvin'],
     'De krävde att en arbetsdag skulle vara högst åtta timmar.', '{一日|いちにち}の{労働|ろうどう}を{最大|さいだい}8{時間|じかん}にすることを{求|もと}めました。', correct=1),
  tf('q4', 'detail', 'Storstrejken 1909 gick mycket bra för arbetarna.', False,
     'Strejken gick inte bra för arbetarna, men rörelsen fortsatte att växa.', 'ゼネストは{労働者|ろうどうしゃ}にとってうまくいきませんでした。'),
  tf('q5', 'inference', 'Folkrörelserna gav vanliga människor kunskap som var bra för demokratin.', True,
     'I rörelserna lärde sig vanliga människor att hålla möten, läsa och diskutera.', '{会議|かいぎ}の{開|ひら}き{方|かた}や、{読|よ}んで{議論|ぎろん}することを{学|まな}びました。'),
 ])
conv = ('Ni pratar om arbetarrörelsen och om fackföreningar i dag.',
 ['Är det viktigt att vara med i en fackförening?', 'Är det rätt att strejka? När?', 'Vad gör man på första maj i ditt land?', 'Vilka folkrörelser finns det i dag?'])
fd(47, 'arbetarrorelsens-framvaxt', 'Arbetarrörelsens framväxt', '{労働運動|ろうどううんどう}の{誕生|たんじょう}',
   'Lär dig berätta om hur arbetarna i Sverige organiserade sig i fackföreningar och folkrörelser och kämpade för bättre villkor, kortare arbetsdagar och allmän rösträtt.',
   'スウェーデンの{労働者|ろうどうしゃ}たちが{労働組合|ろうどうくみあい}や{市民|しみん}{運動|うんどう}に{団結|だんけつ}し、よりよい{条件|じょうけん}、{短|みじか}い{労働時間|ろうどうじかん}、{普通選挙|ふつうせんきょ}を{求|もと}めて{闘|たたか}った{歴史|れきし}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'arbetarrörelsen'])
