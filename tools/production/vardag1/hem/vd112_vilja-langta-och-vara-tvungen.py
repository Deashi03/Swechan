import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Längtan hem', [
 'Takeshi har bott i Uppsala i sex månader. Han studerar och jobbar på ett kafé på helgerna. Han är tvungen att jobba varje lördag, för han har behov av pengar till hyran.',
 'På söndag är han ledig. Hans kollega Simon frågar om han har lust att följa med och spela fotboll. – Det är helt frivilligt, vi är bara några vänner, säger Simon.',
 'Men Takeshi säger att han inte känner för fotboll i dag. Han är trött och känner en stark längtan hem till Japan. Han saknar sin familj och maten. Han är sugen på riktig ramen.',
 '– Jag längtar efter min mammas mat, säger han till Simon. – Då kan vi laga japansk mat hos mig i stället, säger Simon. Du lagar, och jag diskar. Då slipper du diska!',
 'På kvällen äter de ramen i Simons kök. Den smakar nästan som hemma. – Min största önskan är att åka hem i sommar, säger Takeshi. – Det kommer du att göra, säger Simon.'],
 [ch('q1', 'detail', 'Varför jobbar Takeshi varje lördag?', ['Han behöver pengar till hyran.', 'Han tycker mycket om jobbet.', 'Simon har bett honom.', 'Han har inget annat att göra.'],
     'Han är tvungen att jobba varje lördag, för han har behov av pengar till hyran.', '{家賃|やちん}のためにお{金|かね}が{必要|ひつよう}なので、{毎週土曜日|まいしゅうどようび}に{働|はたら}かなければなりません。'),
  ch('q2', 'usage', 'Simon säger att fotbollen är frivillig. Vad betyder det?', ['Takeshi får välja själv om han vill komma.', 'Alla måste komma.', 'Det kostar pengar.', 'Man spelar bara på lördagar.'],
     '– Det är helt frivilligt, vi är bara några vänner, säger Simon.', '「frivillig」は、{来|く}るかどうかを{自分|じぶん}で{選|えら}べるという{意味|いみ}です。'),
  tf('q3', 'detail', 'Takeshi vill spela fotboll på söndag.', False,
     'Men Takeshi säger att han inte känner för fotboll i dag.', 'タケシは{今日|きょう}はサッカーをする{気分|きぶん}ではありません。'),
  ch('q4', 'inference', 'Vad saknar Takeshi mest?', ['Familjen och maten i Japan', 'Jobbet på kaféet', 'Fotbollen', 'Sina vänner i Uppsala'],
     'Han saknar sin familj och maten.', 'タケシは{日本|にほん}の{家族|かぞく}と{食|た}べ{物|もの}を{恋|こい}しく{思|おも}っています。'),
  tf('q5', 'detail', 'Takeshi behöver inte diska hos Simon.', True,
     'Då slipper du diska!', 'シモンが{皿洗|さらあら}いをするので、タケシはしなくて{済|す}みます。')])
conv = ('Ni pratar om saker som ni måste göra, har lust att göra och längtar efter.',
 ['Vad är du tvungen att göra varje vecka?', 'Vad är du sugen på just nu?',
  'Längtar du efter något hemma i Japan? Vad?', 'Vad är din största önskan för nästa år?'])
vd(112, 'vilja-langta-och-vara-tvungen', 'Vilja, längta och vara tvungen', 'したい、{恋|こい}しい、しなければならない',
   'Lär dig säga vad du måste göra, vad du har lust med eller slipper, och vad du längtar efter och önskar dig.',
   'しなければならないこと、したいことやしなくて{済|す}むこと、{恋|こい}しく{思|おも}うことや{願|ねが}っていることを{言|い}えるようになります。',
   'B1', reading, conv, tags=['vardag', 'känslor'])
