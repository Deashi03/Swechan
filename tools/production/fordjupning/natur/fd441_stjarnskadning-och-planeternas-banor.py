import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.ljusförorening.1', explanation={'sv': 'Ljusförorening betyder att konstgjort ljus från lampor på gatorna, skyltar och hus lyser upp himlen. Då ser man bara de mest ljusstarka stjärnorna. Ljusföroreningar kan också störa djur, till exempel fåglar och insekter som flyger på natten. Ordet är bildat på samma sätt som luftförorening.',
  'ja': '「ljusförorening（{光害|こうがい}）」は、{街灯|がいとう}や{看板|かんばん}、{家|いえ}などの{人工|じんこう}の{光|ひかり}が{空|そら}を{明|あか}るくしてしまうことです。そうなると、いちばん{明|あか}るい{星|ほし}しか{見|み}えません。{夜|よる}に{飛|と}ぶ{鳥|とり}や{虫|むし}などの{動物|どうぶつ}にも{悪|わる}い{影響|えいきょう}を{与|あた}えることがあります。「luftförorening（{大気汚染|たいきおせん}）」と{同|おな}じ{作|つく}りの{言葉|ことば}です。'})
reading = ('En kväll under stjärnorna', [
 'För att se många stjärnor måste man ofta lämna staden. Där är ljusföroreningen så stor att himlen aldrig blir riktigt mörk, och man ser bara de mest ljusstarka stjärnorna. En klar kväll långt ute på landet kan stjärnskådning bli en stor upplevelse. Stjärnorna tindrar, eftersom luften i atmosfären hela tiden rör sig. Planeterna tindrar mindre, och därför kan man ofta skilja dem från stjärnorna.',
 'Med en stjärnkarta i mobilen är det lätt att hitta både stjärnbilder och planeter. Den som inte vill frysa kan i stället gå till ett planetarium, där man visar bilder av himlen på ett runt tak.',
 'Planeterna rör sig runt solen i omloppsbanor. På 1600-talet visade Johannes Kepler att banorna inte är perfekta cirklar utan elliptiska, alltså lite längre åt ena hållet. Solen ligger därför inte i mitten av banan, utan lite åt sidan.',
 'Det betyder att avståndet till solen ändras under året. Punkten där en planet är närmast solen kallas perihelium, och punkten där den är längst bort kallas aphelium. Jorden är närmast solen i början av januari, mitt i vintern på norra halvklotet. Årstiderna beror alltså inte på avståndet till solen. Kepler visade också att en planet har högre banhastighet när den är nära solen.',
 'Ibland ser Mars ut att stanna och gå baklänges bland stjärnorna i några veckor. Det kallas retrograd rörelse. Mars går inte baklänges på riktigt. Det är jorden, som går snabbare, som kör om Mars på insidan, ungefär som när man kör om en långsammare bil.'],
 [ch('q1', 'inference', 'Varför ser man få stjärnor i staden?', ['Ljusföroreningen är stor', 'Stjärnorna tindrar för mycket', 'Planeterna är i vägen', 'Det finns inget planetarium'],
     'Där är ljusföroreningen så stor att himlen aldrig blir riktigt mörk, och man ser bara de mest ljusstarka stjärnorna.', '{光害|こうがい}のせいで{空|そら}が{十分|じゅうぶん}に{暗|くら}くならないからです。'),
  tf('q2', 'detail', 'Planeterna tindrar mer än stjärnorna.', False,
     'Planeterna tindrar mindre, och därför kan man ofta skilja dem från stjärnorna.', '{惑星|わくせい}は{恒星|こうせい}ほどまたたきません。'),
  ch('q3', 'usage', 'Vad kallas punkten där en planet är längst bort från solen?', ['Aphelium', 'Perihelium', 'Planetarium', 'Retrograd rörelse'],
     'Punkten där en planet är närmast solen kallas perihelium, och punkten där den är längst bort kallas aphelium.', '{太陽|たいよう}からいちばん{遠|とお}い{点|てん}は「aphelium（{遠日点|えんじつてん}）」です。'),
  ch('q4', 'detail', 'När är jorden närmast solen?', ['I början av januari', 'I början av juli', 'Mitt i sommaren', 'I september'],
     'Jorden är närmast solen i början av januari, mitt i vintern på norra halvklotet.', '{地球|ちきゅう}が{太陽|たいよう}にいちばん{近|ちか}いのは1{月|がつ}の{初|はじ}めです。'),
  tf('q5', 'inference', 'Mars rör sig verkligen baklänges under en retrograd rörelse.', False,
     'Mars går inte baklänges på riktigt.', '{火星|かせい}は{本当|ほんとう}に{後|うし}ろへ{動|うご}いているのではなく、{地球|ちきゅう}が{追|お}い{越|こ}しているのです。')])
conv = ('Ni pratar om stjärnhimlen och om planeterna.',
 ['Var har du sett flest stjärnor någon gång?', 'Har du varit på ett planetarium? Vad visade de?',
  'Vad kan en stad göra för att minska ljusföroreningen?', 'Visste du att jorden är närmast solen på vintern? Vad tänker du om det?'])
fd(441, 'stjarnskadning-och-planeternas-banor', 'Stjärnskådning och planeternas banor', '{星空観察|ほしぞらかんさつ}と{惑星|わくせい}の{軌道|きどう}',
   'Lär dig berätta om att titta på stjärnhimlen och förklara hur planeterna rör sig runt solen.',
   '{星空|ほしぞら}を{観察|かんさつ}することについて{話|はな}し、{惑星|わくせい}が{太陽|たいよう}のまわりをどのように{動|うご}くかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['astronomi', 'planeter'])
