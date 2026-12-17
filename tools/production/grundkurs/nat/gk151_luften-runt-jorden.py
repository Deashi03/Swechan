import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.halt.2', defSv='Ett kort stopp under en resa eller en lång promenad.',
    defJa='{旅|たび}や{長|なが}い{散歩|さんぽ}の{途中|とちゅう}の{短|みじか}い{休|やす}み。')
fix('s.atmosfär.1', explanation={
    'sv': 'Atmosfären är all den luft som finns runt jorden. Den är tjockast nära marken och blir tunnare ju högre upp man kommer. Atmosfären ger oss den luft som vi behöver för att leva, skyddar oss mot farligt ljus från solen och håller kvar värme. Ordet används också om stämningen i ett rum: en trevlig atmosfär.',
    'ja': '「atmosfär」は{地球|ちきゅう}のまわりにある{空気|くうき}{全体|ぜんたい}のことです。{地面|じめん}の{近|ちか}くでいちばん{濃|こ}く、{高|たか}く{上|あ}がるほど{薄|うす}くなります。{大気|たいき}は{生|い}きるために{必要|ひつよう}な{空気|くうき}を{与|あた}え、{太陽|たいよう}の{有害|ゆうがい}な{光|ひかり}から{守|まも}り、{熱|ねつ}を{保|たも}ちます。{部屋|へや}の「{雰囲気|ふんいき}」という{意味|いみ}でも{使|つか}います：en trevlig atmosfär（{楽|たの}しい{雰囲気|ふんいき}）。'})
fix('s.växthusgas.1',
    defSv='En gas i luften som håller kvar värme och gör jorden varmare, till exempel en del av de gaser som kommer från bilar.',
    defJa='{空気|くうき}の{中|なか}で{熱|ねつ}をとどめて{地球|ちきゅう}を{暖|あたた}かくするガス。たとえば{車|くるま}から{出|で}るガスの{一部|いちぶ}。',
    explanation={'sv': 'Växthusgaser är gaser i luften som släpper in solens ljus men håller kvar värmen, ungefär som glaset i ett växthus. Människor släpper ut dem framför allt när de bränner kol, gas och bensin. Utan växthusgaser skulle jorden vara mycket kall, men när människor släpper ut mer av dem blir klimatet varmare.',
                 'ja': '「växthusgas（{温室効果|おんしつこうか}ガス）」は、{温室|おんしつ}のガラスのように、{太陽|たいよう}の{光|ひかり}は{通|とお}すけれど{熱|ねつ}をとどめる、{空気|くうき}の{中|なか}のガスです。{人間|にんげん}は{主|おも}に{石炭|せきたん}やガス、ガソリンを{燃|も}やすときにこれを{出|だ}します。{温室効果|おんしつこうか}ガスがなければ{地球|ちきゅう}はとても{寒|さむ}くなりますが、{人間|にんげん}がそれを{多|おお}く{出|だ}すと{気候|きこう}が{暖|あたた}かくなります。'})
fix('s.halt.1', explanation={
    'sv': 'Halt visar hur stor del av något som består av ett visst ämne. Man talar om halten järn i en sten, halten socker i en dryck eller halten alkohol i blodet. Ju högre halt av metall en sten har, desto mer värd är den.',
    'ja': '「halt」は、あるものの{中|なか}の{特定|とくてい}の{物質|ぶっしつ}の{割合|わりあい}を{表|あらわ}します。{石|いし}の{中|なか}の{鉄|てつ}の{含有量|がんゆうりょう}、{飲|の}み{物|もの}の{糖分|とうぶん}、{血中|けっちゅう}アルコール{濃度|のうど}などに{使|つか}います。{金属|きんぞく}の{含有量|がんゆうりょう}が{高|たか}い{石|いし}ほど、{価値|かち}があります。'})
fix('s.luktfri.1', explanation={
    'sv': 'Luktfri betyder att något inte har någon lukt alls. Man ser ordet ofta på tvål och kräm för den som mår dåligt av parfym.',
    'ja': '「luktfri」は、においがまったくないという{意味|いみ}です。{香料|こうりょう}で{具合|ぐあい}が{悪|わる}くなる{人|ひと}のための{石|せっ}けんやクリームによく{書|か}いてあります。'})
fix('s.lufttryck.2', explanation={
    'sv': 'Lufttryck är den kraft som luften ovanför oss trycker med, eftersom luften har en vikt. Ju högre upp man kommer, desto lägre blir lufttrycket, eftersom det finns mindre luft ovanför. När lufttrycket ändras, ändras ofta också vädret. Samma ord används om luften i ett hjul.',
    'ja': '「lufttryck」は、{空気|くうき}に{重|おも}さがあるために、{上|うえ}にある{空気|くうき}が{押|お}す{力|ちから}のことです。{高|たか}く{上|あ}がるほど{上|うえ}にある{空気|くうき}が{少|すく}なくなるので、{気圧|きあつ}は{低|ひく}くなります。{気圧|きあつ}が{変|か}わると、{天気|てんき}も{変|か}わることがよくあります。タイヤの「{空気圧|くうきあつ}」も{同|おな}じ{言葉|ことば}です。'})
fix('s.lufttryck.1', defSv='Hur mycket luft det finns i ett hjul på en bil eller en cykel.',
    defJa='{車|くるま}や{自転車|じてんしゃ}のタイヤにどれくらい{空気|くうき}が{入|はい}っているか。',
    examples=[{'sv': 'Kolla lufttrycket i hjulen.', 'ja': 'タイヤの{空気圧|くうきあつ}を{確|たし}かめて。'}])
reading = ('Vad är luft?', [
 'Runt hela jorden finns ett lager av luft som vi kallar atmosfären. Luft är inte ett enda ämne. Den är en blandning av flera olika gaser. De flesta av gaserna är luktfria och har ingen färg, så vi kan varken se dem eller känna dem med näsan.',
 'Luftens sammansättning är nästan densamma över hela jorden. Om man inte räknar vattenångan, består luften till 78 procent av kväve och till 21 procent av syre. Resten är andra gaser, och några av dem är växthusgaser.',
 'Växthusgaserna håller kvar värme, ungefär som glaset i ett växthus. Det finns inte mycket av dem, men de är ändå viktiga. Utan dem skulle jorden vara mycket kall. Halten av de växthusgaser som människor släpper ut har ökat sedan 1800-talet, eftersom vi bränner mer kol, gas och bensin.',
 'I luften finns det också damm och små bitar av salt från havet. Utsläpp från bilar och fabriker ger luftföroreningar, som kan vara farliga för hälsan. I stora städer är luftföroreningar ofta ett problem.',
 'Luften har också en vikt. Tänk dig en luftpelare som går från marken rakt upp genom hela atmosfären. Den väger mycket, och det är dess tryck som vi kallar lufttryck. Vi känner inte trycket, eftersom trycket inne i kroppen är lika stort. Uppe på ett högt berg är luftpelaren kortare, och därför är lufttrycket lägre där.'],
 [ch('q1', 'detail', 'Vilken gas finns det mest av i luften?', ['Kväve', 'Syre', 'Vattenånga', 'Salt'],
     'Om man inte räknar vattenångan, består luften till 78 procent av kväve och till 21 procent av syre.', '{空気|くうき}の78パーセントは{窒素|ちっそ}です。'),
  tf('q2', 'inference', 'Växthusgaserna betyder lite, eftersom det finns så lite av dem.', False,
     'Det finns inte mycket av dem, men de är ändå viktiga.', '{量|りょう}は{少|すく}ないですが、{熱|ねつ}をとどめるので{重要|じゅうよう}です。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Gasen har ingen lukt alls. Den är …”', ['luktfri', 'tung', 'farlig', 'stor'],
     'De flesta av gaserna är luktfria och har ingen färg, så vi kan varken se dem eller känna dem med näsan.', '「luktfri」は「においがない」という{意味|いみ}です。'),
  ch('q4', 'detail', 'Vad ger luftföroreningar, enligt texten?', ['Utsläpp från bilar och fabriker', 'Salt från havet', 'Kväve och syre', 'Vattenånga'],
     'Utsläpp från bilar och fabriker ger luftföroreningar, som kan vara farliga för hälsan.', '{車|くるま}や{工場|こうじょう}からの{排出|はいしゅつ}が{大気汚染|たいきおせん}を{生|う}みます。'),
  tf('q5', 'inference', 'Lufttrycket är högre uppe på ett högt berg än vid havet.', False,
     'Uppe på ett högt berg är luftpelaren kortare, och därför är lufttrycket lägre där.', '{高|たか}い{山|やま}の{上|うえ}では{空気|くうき}の{柱|はしら}が{短|みじか}いので、{気圧|きあつ}は{低|ひく}くなります。')])
conv = ('Ni pratar om luften där ni bor.',
 ['Hur är luften i staden där du bor? Är luftföroreningar ett problem?', 'Har du varit högt uppe på ett berg? Märkte du att luften var annorlunda?',
  'Vad kan man göra för att släppa ut mindre växthusgaser i vardagen?', 'Märker du när lufttrycket ändras, till exempel i ett flygplan?'])
facts = [
 {'text': 'Torr luft består av ungefär 78 % kväve, 21 % syre och 0,93 % argon. Koldioxid utgör ungefär 0,04 %: drygt 420 miljondelar (ppm) år 2024, jämfört med omkring 280 före industrialiseringen.', 'source': 'NOAA Global Monitoring Laboratory, ”Trends in Atmospheric Carbon Dioxide”; Nationalencyklopedin, ”atmosfär”', 'checked': '2026-12-02', 'recheck': 'årligen'},
 ('Lufttrycket beror på tyngden av luftpelaren ovanför och minskar med höjden. Människokroppen påverkas inte märkbart, eftersom trycket i kroppen är lika stort som lufttrycket.', 'Nationalencyklopedin, uppslaget ”lufttryck”', 'aldrig'),
]
gk(151, 'luften-runt-jorden', 'Luften runt jorden', '{地球|ちきゅう}をとりまく{空気|くうき}',
   'Lär dig vad luften består av, varför små mängder växthusgaser är viktiga och varför lufttrycket är lägre högt uppe.',
   '{空気|くうき}が{何|なに}からできているか、わずかな{温室効果|おんしつこうか}ガスがなぜ{重要|じゅうよう}か、そして{高|たか}いところで{気圧|きあつ}が{低|ひく}くなるのはなぜかを{学|まな}びます。',
   'B2', reading, conv, tags=['natur', 'väder', 'atmosfären'], factSources=facts)
