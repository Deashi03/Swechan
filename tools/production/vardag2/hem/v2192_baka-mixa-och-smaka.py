import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Våffeldagen hos Sofia', [
 'Den 25 mars är det våffeldagen i Sverige. Sofia har bjudit hem sina grannar Takeshi och Emma på våfflor. Hon gör smeten på morgonen och värmer våffeljärnet.',
 'Takeshi kommer med en limpa som han har bakat själv. – Den är till frukost i morgon, säger han. Emma har en sockerkaka med sig. Hon har också gjort små maränger, som hon lägger på ett fat.',
 'Sofia tar fram mixern och gör en smoothie med banan och frysta hallon. – Kan du mixa lite till? frågar Emma. Den är god, men lite för tjock.',
 'De äter våfflor med sylt och grädde. Sedan vill Sofia också bjuda på soppa, för Takeshi ska åka till jobbet senare och behöver riktig mat.',
 'Takeshi smakar på soppan. – Den är lite fadd, säger han försiktigt. Sofia läser receptet igen. Hon har glömt saltet. Hon lägger i ett kryddmått salt och lite peppar.',
 '– Nu är den smakrik, säger Takeshi. Emma skrattar. – Efter alla våfflor och kakor är det skönt med något salt.',
 ], [
  ch('q1', 'detail', 'Vad har Takeshi med sig?', ['En limpa', 'En sockerkaka', 'Maränger', 'Sylt'],
     'Takeshi kommer med en limpa som han har bakat själv.', 'タケシは{自分|じぶん}で{焼|や}いたパンを{持|も}ってきます。'),
  tf('q2', 'detail', 'Emma tycker att smoothien är för tjock.', True,
     'Den är god, men lite för tjock.', 'エマはスムージーがおいしいけれど、{少|すこ}しどろっとしすぎていると{言|い}います。'),
  ch('q3', 'inference', 'Varför är soppan fadd?', ['Sofia har glömt saltet.', 'Den är för kall.', 'Den är för gammal.', 'Det är för mycket vatten.'],
     'Hon har glömt saltet.', 'ソフィアが{塩|しお}を{入|い}れ{忘|わす}れたので、スープの{味|あじ}がうすかったのです。'),
  ch('q4', 'usage', 'Hur mycket salt lägger Sofia i?', ['Ett kryddmått', 'En hel påse', 'Ingenting', 'Tio skedar'],
     'Hon lägger i ett kryddmått salt och lite peppar.', 'ソフィアは{塩|しお}を1ml{入|い}れて、こしょうも{少|すこ}し{入|い}れます。'),
  tf('q5', 'detail', 'Våffeldagen är i december.', False,
     'Den 25 mars är det våffeldagen i Sverige.', 'スウェーデンのワッフルの{日|ひ}は3{月|がつ}25{日|にち}です。'),
 ])
conv = ('Ni pratar om att baka och laga mat hemma.',
 ['Vad brukar du baka?', 'Gör du smoothies? Med vad?', 'Vad gör du när maten är fadd?', 'Finns det en dag i Japan när man äter en särskild mat?'])
v2(192, 'baka-mixa-och-smaka', 'Baka, mixa och smaka', '{焼|や}く・ミキサーにかける・{味|あじ}を{見|み}る',
   'Lär dig prata om bröd och kakor, göra en smoothie och säga vad maten behöver för att smaka bättre.',
   'パンやケーキについて{話|はな}し、スムージーを{作|つく}り、{料理|りょうり}をもっとおいしくするために{何|なに}が{必要|ひつよう}かを{言|い}えるようになります。',
   'B1', reading, conv, tags=['mat', 'bakning', 'fika'])
