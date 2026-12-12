import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.censur.1', explanation={
    'sv': 'Censur betyder att makthavarna bestämmer vad människor får läsa, se och höra. De stoppar böcker, filmer, nyheter eller sidor på internet som de inte tycker om. I Sverige får makthavarna inte använda censur enligt lagen, men i många diktaturer är censuren hård.',
    'ja': '「censur」は、{人々|ひとびと}が{何|なに}を{読|よ}み、{見|み}て、{聞|き}いてよいかを{権力者|けんりょくしゃ}が{決|き}めることです。{気|き}に{入|い}らない{本|ほん}、{映画|えいが}、ニュース、インターネットのページを{止|と}めてしまいます。スウェーデンでは{法律|ほうりつ}により{権力者|けんりょくしゃ}は{検閲|けんえつ}をしてはいけませんが、{多|おお}くの{独裁国家|どくさいこっか}では{検閲|けんえつ}が{厳|きび}しく{行|おこな}われています。'})
fix('s.fängsla.1', examples=[
    {'sv': 'Regimen fängslade flera ledare i oppositionen.', 'ja': 'その{政権|せいけん}は{野党|やとう}の{指導者|しどうしゃ}を{何人|なんにん}も{投獄|とうごく}しました。'},
    {'sv': 'Han fängslades efter att ha protesterat mot regimen.', 'ja': '{彼|かれ}は{政権|せいけん}に{抗議|こうぎ}したあとで{投獄|とうごく}されました。'}],
    explanation={'sv': 'Att fängsla någon betyder att låsa in personen som straff. I en demokrati kan man bara bli fängslad efter ett beslut som följer lagen. I en diktatur fängslar regimen ofta människor som protesterar eller säger emot makthavarna, fast de inte har gjort något fel.',
                 'ja': '「fängsla」は、{罰|ばつ}として{人|ひと}を{閉|と}じ{込|こ}めることです。{民主主義|みんしゅしゅぎ}の{国|くに}では、{法律|ほうりつ}に{従|したが}った{決定|けってい}がなければ{投獄|とうごく}されることはありません。{独裁国家|どくさいこっか}では、{政権|せいけん}が{抗議|こうぎ}する{人|ひと}や{権力者|けんりょくしゃ}に{反対|はんたい}する{人|ひと}を、{何|なに}も{悪|わる}いことをしていなくても{投獄|とうごく}することがよくあります。'})
fix('s.statskupp.1', examples=[
    {'sv': 'Efter statskuppen blev landet en diktatur.', 'ja': 'クーデターの{後|あと}、その{国|くに}は{独裁国家|どくさいこっか}になりました。'},
    {'sv': 'En liten grupp försökte göra en statskupp, men den lyckades inte.', 'ja': '{小|ちい}さなグループがクーデターを{起|お}こそうとしましたが、うまくいきませんでした。'}])
fix('s.avskaffa.1', explanation={
    'sv': 'Att avskaffa något betyder att man tar bort det helt, ofta genom ett beslut. Man kan avskaffa en lag, en skatt eller ett system. Ordet är lite formellt och vanligt i nyheter och i historia.',
    'ja': '「avskaffa」は、たいてい{決定|けってい}によって、{何|なに}かを{完全|かんぜん}になくすことです。{法律|ほうりつ}、{税金|ぜいきん}、しくみなどを{廃止|はいし}するときに{使|つか}います。{少|すこ}しかたい{言葉|ことば}で、ニュースや{歴史|れきし}の{話|はなし}によく{出|で}てきます。'})
fix('s.införa.1', explanation={
    'sv': 'Man inför något som inte fanns förut, till exempel en ny lag, en skatt eller ett nytt system. Motsatsen är avskaffa.',
    'ja': 'それまでなかったもの、たとえば{新|あたら}しい{法律|ほうりつ}や{税金|ぜいきん}、{新|あたら}しい{制度|せいど}を{始|はじ}めることです。{反対|はんたい}の{意味|いみ}の{言葉|ことば}は avskaffa です。'})
fix('s.medborgare.1', explanation={
    'sv': 'En medborgare är en person som enligt lagen hör till ett land. Medborgare kan till exempel rösta och få pass från landet. Man kan bli svensk medborgare om man har bott i Sverige länge. Ordet används mycket i lagar.',
    'ja': '「medborgare」は、{法律|ほうりつ}の{上|うえ}である{国|くに}に{属|ぞく}する{人|ひと}です。{例|たと}えば{選挙|せんきょ}で{投票|とうひょう}したり、その{国|くに}のパスポートをもらったりできます。スウェーデンに{長|なが}く{住|す}めば、スウェーデン{国民|こくみん}になることもできます。{法律|ほうりつ}でよく{使|つか}われる{言葉|ことば}です。'},
    usageNote={'sv': 'Medborgare är personen: Hon är japansk medborgare. Medborgarskap är det som personen har: Hon har japanskt medborgarskap.',
               'ja': '「medborgare」は{人|ひと}を{指|さ}します（Hon är japansk medborgare. {彼女|かのじょ}は{日本|にほん}{国民|こくみん}です）。「medborgarskap」はその{人|ひと}が{持|も}っているもの、つまり{国籍|こくせき}です（Hon har japanskt medborgarskap. {彼女|かのじょ}は{日本|にほん}{国籍|こくせき}を{持|も}っています）。'})
fix('s.medborgarskap.1', examples=[
    {'sv': 'Han har svenskt medborgarskap sedan förra året.', 'ja': '{彼|かれ}は{去年|きょねん}からスウェーデン{国籍|こくせき}を{持|も}っています。'},
    {'sv': 'Hon har dubbelt medborgarskap.', 'ja': '{彼女|かのじょ}は{二重|にじゅう}{国籍|こくせき}を{持|も}っています。'}],
    explanation={'sv': 'Medborgarskap betyder att man enligt lagen hör till ett land. I Sverige får man ha medborgarskap i flera länder samtidigt, men Japan tillåter oftast bara ett. Därför måste många japaner som bor i Sverige välja om de vill bli svenska medborgare.',
                 'ja': '「medborgarskap」は、{法律|ほうりつ}の{上|うえ}である{国|くに}に{属|ぞく}していることです。スウェーデンでは{複数|ふくすう}の{国籍|こくせき}を{同時|どうじ}に{持|も}てますが、{日本|にほん}は{原則|げんそく}として{一|ひと}つしか{認|みと}めていません。そのため、スウェーデンに{住|す}む{多|おお}くの{日本人|にほんじん}は、スウェーデン{国民|こくみん}になるかどうか{選|えら}ばなければなりません。'},
    usageNote={'sv': 'Medborgarskap betyder att man hör till ett land. Ett pass visar vilket medborgarskap man har. Den som bara har lov att bo i ett land en tid är inte medborgare där.',
               'ja': '「medborgarskap」は、ある{国|くに}に{属|ぞく}していることです。パスポートを{見|み}れば、どの{国|くに}の{国籍|こくせき}かがわかります。ある{国|くに}に{一定|いってい}の{期間|きかん}{住|す}む{許可|きょか}を{持|も}っているだけの{人|ひと}は、その{国|くに}の{国民|こくみん}ではありません。'})

reading = ('Vem får rösta?', [
 'En medborgare är en person som enligt lagen hör till ett land. Medborgarskap ger rätt till ett pass från landet, och i en demokrati ger det också rösträtt. I Sverige får alla svenska medborgare som har fyllt 18 år rösta i valet till riksdagen. Den som är medborgare i ett annat land kan ändå få rösta i valen till kommun och region, om hen har bott i Sverige en tid.',
 'Rösträtt för alla har inte alltid funnits. Länge fick bara män med pengar eller mark rösta i valen till riksdagen. I Sverige infördes rösträtt för både kvinnor och män i början av 1900-talet, och det första valet där alla vuxna fick rösta var 1921. Före dess hade många människor protesterat i många år.',
 'Men även när ett land har infört demokrati kan den försvinna. Ibland tar en liten grupp makten i en statskupp. De nya makthavarna avskaffar då ofta de fria valen, och folket förlorar sin rösträtt.',
 'I en diktatur finns det ofta censur. Det betyder att regimen bestämmer vad tidningar, böcker och sidor på internet får säga. Regimen fängslar ofta dem som protesterar, fast de inte har gjort något fel. Därför vågar många inte säga vad de tycker.',
 'I Sverige är det annorlunda. Lagen säger att det inte får finnas censur, och alla får protestera mot det som politikerna bestämmer. Men demokratin fungerar bara om medborgarna använder sin röst. Därför är det viktigt att rösta i varje val.'],
 [ch('q1', 'detail', 'Vem får rösta i valet till riksdagen i Sverige?', ['Svenska medborgare som har fyllt 18 år', 'Alla som bor i Sverige', 'Bara de som betalar skatt', 'Alla som har fyllt 16 år'],
     'I Sverige får alla svenska medborgare som har fyllt 18 år rösta i valet till riksdagen.', 'スウェーデンでは、18{歳|さい}{以上|いじょう}のスウェーデン{国民|こくみん}がみな{国会|こっかい}の{選挙|せんきょ}で{投票|とうひょう}できます。'),
  tf('q2', 'detail', 'Det första valet i Sverige där alla vuxna fick rösta var 1921.', True,
     'I Sverige infördes rösträtt för både kvinnor och män i början av 1900-talet, och det första valet där alla vuxna fick rösta var 1921.', 'すべての{大人|おとな}が{投票|とうひょう}できた{最初|さいしょ}の{選挙|せんきょ}は1921{年|ねん}でした。'),
  ch('q3', 'usage', 'Vilket ord passar? ”En liten grupp tog makten med våld i en …”', ['statskupp', 'rösträtt', 'censur', 'medborgarskap'],
     'Ibland tar en liten grupp makten i en statskupp.', '{小|ちい}さなグループが{力|ちから}で{権力|けんりょく}を{奪|うば}うことを「statskupp（クーデター）」と{言|い}います。'),
  ch('q4', 'inference', 'Varför vågar många människor i en diktatur inte säga vad de tycker?', ['De kan bli fängslade', 'De har inte rösträtt', 'De har inget pass', 'De bor inte i landet'],
     'Regimen fängslar ofta dem som protesterar, fast de inte har gjort något fel.', '{政権|せいけん}は、{何|なに}も{悪|わる}いことをしていない{人|ひと}でも、{抗議|こうぎ}すればよく{投獄|とうごく}するからです。'),
  tf('q5', 'inference', 'En medborgare i ett annat land kan aldrig rösta i något val i Sverige.', False,
     'Den som är medborgare i ett annat land kan ändå få rösta i valen till kommun och region, om hen har bott i Sverige en tid.', '{外国|がいこく}の{国民|こくみん}でも、スウェーデンにしばらく{住|す}んでいれば、{市町村|しちょうそん}や{地域|ちいき}の{選挙|せんきょ}で{投票|とうひょう}できます。')])
conv = ('Ni pratar om rösträtt och om vad som händer när friheten tas bort.',
 ['Vid vilken ålder får man rösta i ditt land? Är det en bra ålder, tycker du?', 'Varför ska man rösta, även om man tror att en röst inte betyder så mycket?',
  'Varför vill en regim använda censur?', 'Har du någon gång protesterat mot något? Hur gjorde du?'])
gk(24, 'medborgare-rostratt-och-censur', 'Medborgare, rösträtt och censur', '{国民|こくみん}、{選挙権|せんきょけん}、{検閲|けんえつ}',
   'Lär dig vem som får rösta, hur rösträtten kom till och hur medborgarnas frihet kan tas bort i en diktatur.',
   'だれが{投票|とうひょう}できるのか、{選挙権|せんきょけん}がどのように{生|う}まれたのか、そして{独裁国家|どくさいこっか}で{国民|こくみん}の{自由|じゆう}がどのように{奪|うば}われるのかを{学|まな}びます。',
   'B2', reading, conv, tags=['politik', 'demokrati'],
   factSources=[('Svenska medborgare som har fyllt 18 år senast på valdagen har rösträtt i riksdagsval.', 'Vallagen (2005:837) 4 kap. 2 § och Valmyndigheten (val.se)', 'årligen'),
                ('Medborgare i andra länder kan rösta i val till kommun och region om de är folkbokförda i Sverige (EU-, isländska och norska medborgare direkt, andra efter tre år i följd).', 'Valmyndigheten, val.se: Vem får rösta?', 'årligen'),
                ('Det första riksdagsvalet där kvinnor fick rösta var 1921.', 'Riksdagen, ”Kvinnor får rösta” (riksdagen.se)', 'aldrig'),
                ('Censur är förbjuden enligt tryckfrihetsförordningen och yttrandefrihetsgrundlagen.', 'Tryckfrihetsförordningen 1 kap. och yttrandefrihetsgrundlagen 1 kap. (riksdagen.se)', 'årligen'),
                ('Japan tillåter som regel inte dubbelt medborgarskap för vuxna.', 'Japans justitieministerium (moj.go.jp), nationalitetslagen', 'årligen')])
