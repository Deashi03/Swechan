import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.graviditetstest.1', examples=[{'sv': 'Hon köpte ett graviditetstest i affären.', 'ja': '{彼女|かのじょ}はお{店|みせ}で{妊娠検査薬|にんしんけんさやく}を{買|か}いました。'}])
reading = ('Ett barn är på väg', [
 'Karin och Kenji väntar barn. Det började en morgon i januari, när Karin kände illamående. Hon gjorde ett graviditetstest, och det var positivt. Graviditeten hade börjat!',
 'Några veckor senare träffade de en barnmorska på mödravårdscentralen. Hon svarade på alla deras frågor. På ultraljudet i vecka 18 såg de fostret för första gången. Det rörde på armarna.',
 'I september kom förlossningen. Värkarna började mitt i natten. Klockan tre sa Karin: – Jag tror att vattnet går! De åkte direkt till sjukhuset.',
 'Karin ville ha smärtlindring. Först fick hon lustgas, och den hjälpte mycket. Efter tio timmar var det dags att krysta. Läkaren hade pratat om kejsarsnitt, men det behövdes inte.',
 'Klockan sex på morgonen föddes en liten flicka. Kenji fick klippa navelsträngen, och sedan låg dottern hud mot hud med Karin. Kenji berättade för barnmorskan att man i Japan ofta sparar en liten bit av navelsträngen.'],
 [ch('q1', 'detail', 'Hur fick Karin veta att hon var gravid?', ['Hon gjorde ett graviditetstest', 'Läkaren ringde henne', 'Kenji såg det på henne', 'Hon gjorde ett ultraljud'],
     'Hon gjorde ett graviditetstest, och det var positivt.', '{妊娠検査薬|にんしんけんさやく}を{使|つか}って、{結果|けっか}が{陽性|ようせい}でした。'),
 tf('q2', 'detail', 'De såg fostret på ultraljudet i vecka 18.', True,
     'På ultraljudet i vecka 18 såg de fostret för första gången.', '18{週目|しゅうめ}の{超音波検査|ちょうおんぱけんさ}で{初|はじ}めて{胎児|たいじ}を{見|み}ました。'),
 ch('q3', 'inference', 'Varför åkte de till sjukhuset mitt i natten?', ['Värkarna hade börjat och vattnet gick', 'Karin hade ont i huvudet', 'De skulle göra ett ultraljud', 'Kenji mådde illa'],
     'Värkarna började mitt i natten.', '{夜中|よなか}に{陣痛|じんつう}が{始|はじ}まり、{破水|はすい}もしたので、すぐ{病院|びょういん}へ{行|い}きました。'),
 ch('q4', 'usage', 'Vad betyder krysta i texten?', ['Trycka hårt för att få ut barnet', 'Andas in en gas genom en mask', 'Sova en stund mellan värkarna', 'Ringa till sjukhuset'],
     'Efter tio timmar var det dags att krysta.', '「krysta」は、{赤|あか}ちゃんを{出|だ}すためにいきむことです。'),
 tf('q5', 'inference', 'Flickan föddes med kejsarsnitt.', False,
     'Läkaren hade pratat om kejsarsnitt, men det behövdes inte.', '{帝王切開|ていおうせっかい}の{話|はなし}は{出|で}ましたが、{必要|ひつよう}ありませんでした。')])
conv = ('Ni pratar om graviditet och födsel i Sverige och i Japan.',
 ['Hur tar man hand om gravida i ditt land?', 'Vad tycker du om smärtlindring vid en förlossning?', 'Ska partnern vara med på förlossningen, tycker du?', 'Vad gör man med navelsträngen i ditt land?'])
v3(78, 'graviditet-och-fodsel', 'Graviditet och födsel', '{妊娠|にんしん}と{出産|しゅっさん}',
   'Lär dig prata om en graviditet, om besöken hos barnmorskan och om vad som händer när ett barn föds.',
   '{妊娠|にんしん}について、また{助産師|じょさんし}の{健診|けんしん}や、{赤|あか}ちゃんが{生|う}まれるときに{起|お}こることについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['familj', 'graviditet', 'barn'])
