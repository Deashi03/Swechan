import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.totalförsvarsplikt.1', explanation={
    'sv': 'Totalförsvarsplikt betyder att man kan bli kallad att hjälpa till om Sverige hamnar i krig eller i en mycket svår situation. Man kan få många olika uppgifter, till exempel i vården.',
    'ja': '「totalförsvarsplikt」は、スウェーデンが{戦争|せんそう}やとても{深刻|しんこく}な{状況|じょうきょう}に{陥|おちい}ったとき、{手助|てだす}けのために{呼|よ}び{出|だ}される{可能性|かのうせい}があるという{義務|ぎむ}です。{医療|いりょう}など、さまざまな{仕事|しごと}を{任|まか}されることがあります。'})
fix('s.uppdrag.1', examples=[
    {'sv': 'Hon har fått ett nytt uppdrag av sin chef.', 'ja': '{彼女|かのじょ}は{上司|じょうし}から{新|あたら}しい{仕事|しごと}を{頼|たの}まれました。'},
    {'sv': 'Målaren tar inga nya uppdrag före jul.', 'ja': 'そのペンキ{屋|や}さんはクリスマスまで{新|あたら}しい{仕事|しごと}を{受|う}けません。'}],
    explanation={'sv': 'Ett uppdrag är ett arbete som någon har bett en att göra, ofta mot betalning. En målare kan ha många uppdrag samtidigt. Ett uppdrag kan också vara en viktig uppgift som man har fått, till exempel av sin chef.',
                 'ja': '「uppdrag」は、{誰|だれ}かに{頼|たの}まれた、よく{報酬|ほうしゅう}のある{仕事|しごと}です。ペンキ{屋|や}さんは{一度|いちど}にたくさんの{仕事|しごと}を{抱|かか}えていることがあります。{上司|じょうし}などから{任|まか}された{重要|じゅうよう}な{任務|にんむ}という{意味|いみ}もあります。'},
    usageNote={'sv': 'Den som köper arbetet tar hjälp av någon. Den som gör arbetet får ett uppdrag.',
               'ja': '{仕事|しごと}を{頼|たの}む{側|がわ}は{誰|だれ}かの{助|たす}けを{借|か}ります。{仕事|しごと}をする{側|がわ}は「uppdrag（{依頼|いらい}された{仕事|しごと}）」を{受|う}けます。'})

reading = ('Folket och de folkvalda', [
 'I en demokrati väljer folket representanter i val. De folkvalda ska representera väljarna och arbeta för det som väljarna vill. Man säger också att de företräder folket. Att sitta i riksdagen är ett uppdrag som man får av folket för fyra år.',
 'För att uppdraget ska fungera behövs förtroende. Väljarna måste kunna lita på att de folkvalda gör det som de har lovat. Om väljarna förlorar förtroendet, kan de välja någon annan i nästa val.',
 'Men vad tycker folket mellan valen? Det visar opinionsundersökningar. Man frågar till exempel tusen personer vad de tycker eller vilket parti de vill rösta på. Tidningarna skriver sedan om hur opinionen förändras. Resultatet är ändå aldrig helt säkert.',
 'Medborgarna kan också själva påverka. Man kan skriva i en tidning eller ordna en namninsamling. I dag gör många det på internet. Om tusentals människor skriver på, blir det svårare för politikerna att inte lyssna.',
 'Den som bor i Sverige har också skyldigheter mot landet. Ett exempel är totalförsvarsplikt. Den gäller för alla mellan 16 och 70 år och betyder att man kan behöva hjälpa till om det blir krig.'],
 [ch('q1', 'detail', 'Hur länge gäller uppdraget att sitta i riksdagen?', ['Fyra år', 'Ett år', 'Sex år', 'Hela livet'],
     'Att sitta i riksdagen är ett uppdrag som man får av folket för fyra år.', '{国会議員|こっかいぎいん}の{仕事|しごと}は、{国民|こくみん}から4{年間|ねんかん}{任|まか}されるものです。'),
  tf('q2', 'inference', 'Om väljarna inte litar på de folkvalda, kan de välja någon annan i nästa val.', True,
     'Om väljarna förlorar förtroendet, kan de välja någon annan i nästa val.', '{有権者|ゆうけんしゃ}は{信頼|しんらい}を{失|うしな}うと、{次|つぎ}の{選挙|せんきょ}でほかの{人|ひと}を{選|えら}べます。'),
  tf('q3', 'detail', 'En opinionsundersökning visar alltid helt säkert vad folket tycker.', False,
     'Resultatet är ändå aldrig helt säkert.', '{世論調査|よろんちょうさ}の{結果|けっか}は、{完全|かんぜん}に{確|たし}かなものではありません。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Över tusen personer skrev på …”', ['namninsamlingen', 'opinionen', 'förtroendet', 'uppdraget'],
     'Man kan skriva i en tidning eller ordna en namninsamling.', '{名前|なまえ}を{書|か}いて{同|おな}じ{意見|いけん}を{示|しめ}すのは「namninsamling（{署名運動|しょめいうんどう}）」です。'),
  ch('q5', 'detail', 'Vem har totalförsvarsplikt?', ['Alla som bor i Sverige och är mellan 16 och 70 år', 'Bara män mellan 18 och 30 år', 'Bara de folkvalda', 'Bara svenska medborgare'],
     'Den gäller för alla mellan 16 och 70 år och betyder att man kan behöva hjälpa till om det blir krig.', 'スウェーデンに{住|す}む16{歳|さい}から70{歳|さい}までのすべての{人|ひと}にあります。')])
conv = ('Ni pratar om hur folket kan påverka politiken mellan valen.',
 ['Har du skrivit på en namninsamling? Vad handlade den om?', 'Litar du på opinionsundersökningar? Varför eller varför inte?',
  'Vad kan en folkvald politiker göra för att få väljarnas förtroende?', 'Finns det något som liknar totalförsvarsplikt i Japan?'])
gk(68, 'opinion-och-representation', 'Opinion och representation', '{世論|よろん}と{代表制|だいひょうせい}',
   'Lär dig hur de folkvalda företräder folket, hur man mäter vad folket tycker och hur medborgarna kan påverka mellan valen.',
   '{選挙|せんきょ}で{選|えら}ばれた{人|ひと}がどのように{国民|こくみん}を{代表|だいひょう}するのか、{国民|こくみん}の{考|かんが}えをどう{測|はか}るのか、そして{選挙|せんきょ}と{選挙|せんきょ}の{間|あいだ}に{市民|しみん}がどう{影響|えいきょう}を{与|あた}えられるのかを{学|まな}びます。',
   'B2', reading, conv, tags=['politik', 'demokrati'],
   factSources=[('Riksdagens ledamöter väljs för fyra år.', 'Regeringsformen 3 kap. 3 § (riksdagen.se)', 'årligen'),
                ('Totalförsvarsplikt gäller för alla som bor i Sverige från 16 till 70 års ålder.', 'Lag (1994:1809) om totalförsvarsplikt 1 kap. 2 § (riksdagen.se)', 'årligen')])
