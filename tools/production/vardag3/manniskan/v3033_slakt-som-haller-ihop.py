import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Kusinträffen på landet', [
 'Varje sommar har Karins släkt en kusinträff på landet. I år kommer över trettio personer, från små barn till mormor Ingrid, som snart fyller nittio.',
 'Mormor sitter i solen och tittar på alla sina efterkommande: barn, barnbarn och några ännu mindre barn. – Tänk att allt det här började med mig och morfar, säger hon och ler.',
 'Karin leker med sina syskonbarn, hennes syster Saras två pojkar. De ser upp till sin moster och vill göra allt som hon gör. Senare träffar Karin också en syssling från Göteborg för första gången. Hennes mamma och Karins mamma är kusiner.',
 'På kvällen håller mormor ett litet tal. – Vår familj har alltid hållit ihop i vått och torrt, säger hon. Min man var trofast mot mig i sextio år, och jag kunde lita blint på honom.',
 '– Nu träffas vi inte så ofta, fortsätter hon. Men umgänget med släkten är viktigt. Lova att ni kommer nästa år också! Och alla lovar.'],
 [ch('q1', 'detail', 'Hur många kommer till kusinträffen i år?', ['Över trettio personer', 'Tio personer', 'Bara kusinerna', 'Nittio personer'],
     'I år kommer över trettio personer, från små barn till mormor Ingrid, som snart fyller nittio.', '{今年|ことし}は、{小|ちい}さな{子|こ}どもからもうすぐ90{歳|さい}になるイングリッドおばあさんまで、30{人|にん}{以上|いじょう}が{来|き}ます。'),
  ch('q2', 'usage', 'Vilka är Karins syskonbarn?', ['Barnen till hennes syster', 'Hennes kusiner', 'Hennes egna barn', 'Barnen till hennes kusin'],
     'Karin leker med sina syskonbarn, hennes syster Saras två pojkar.', '「syskonbarn」は{兄弟姉妹|きょうだいしまい}の{子|こ}ども、つまりおい・めいです。カリンの{場合|ばあい}は{姉妹|しまい}サラの{二人|ふたり}の{男|おとこ}の{子|こ}です。'),
  tf('q3', 'detail', 'Karin har träffat sin syssling många gånger förut.', False,
     'Senare träffar Karin också en syssling från Göteborg för första gången.', 'カリンはヨーテボリから{来|き}たまたいとこに、{初|はじ}めて{会|あ}います。'),
  tf('q4', 'inference', 'Mormor hade ett bra äktenskap.', True,
     'Min man var trofast mot mig i sextio år, och jag kunde lita blint på honom.', 'おじいさんは60{年|ねん}{間|かん}{誠実|せいじつ}で、おばあさんは{夫|おっと}を{全面的|ぜんめんてき}に{信頼|しんらい}できました。'),
  ch('q5', 'inference', 'Vad önskar mormor?', ['Att släkten fortsätter att träffas', 'Att alla flyttar till landet', 'Att hon får en stor fest', 'Att alla skriver brev till henne'],
     'Lova att ni kommer nästa år också!', 'おばあさんは、{来年|らいねん}もみんなに{来|き}てほしい、{親戚|しんせき}の{付|つ}き{合|あ}いを{続|つづ}けてほしいと{思|おも}っています。')])
conv = ('Ni pratar om släkten och om att hålla kontakten.',
 ['Hur ofta träffar du din släkt?', 'Har du syskonbarn eller sysslingar? Känner du dem?', 'Vem i din familj såg du upp till när du var liten?',
  'Finns det någon som du kan lita blint på?'])
v3(33, 'slakt-som-haller-ihop', 'Släkt som håller ihop', '{支|ささ}え{合|あ}う{親戚|しんせき}',
   'Lär dig prata om släkten, om vem som är släkt med vem och om att stå varandra nära genom åren.',
   '{親戚|しんせき}のこと、だれとだれがどんな{関係|かんけい}か、そして{長|なが}い{年月|ねんげつ}を{通|とお}して{支|ささ}え{合|あ}うことについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['familj', 'släkt'])
