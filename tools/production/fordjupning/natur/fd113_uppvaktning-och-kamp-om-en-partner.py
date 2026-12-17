import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.rival.1', examples=[
 {'sv': 'Hanen jagar bort en rival från platsen där honorna finns.', 'ja': 'オスはメスのいる{場所|ばしょ}からライバルを{追|お}い{払|はら}います。'},
 {'sv': 'De två lagen har varit rivaler i många år.', 'ja': 'その{二|ふた}つのチームは、{何年|なんねん}もライバル{同士|どうし}です。'}])
reading = ('Att vinna en partner', [
 'Hos många djur får inte alla hanar ungar. Honorna är ofta kräsna och väljer noga vilken hane de vill ha. Därför måste hanen visa att han är bra, och det han gör för att få en partner kallas uppvaktning.',
 'Uppvaktningen kan se ut på många sätt. Påfågeln reser sina långa fjädrar i blått och grönt och visar dem för honan. Hos många fåglar har hanen en färgglad praktdräkt på våren, medan honan är brun. Paradisfåglarna i regnskogen på Nya Guinea dansar dessutom för honorna.',
 'Ljud är också viktigt. Den fågelsång som vi hör på våren kommer mest från hanar. Med sången visar de att de har ett revir och vill ha en hona.',
 'Ibland slåss hanarna i stället. En hane som vill ha en hona jagar bort sin rival. Hos älg och rådjur använder hanarna sitt gevir när de slåss. Gevir faller av varje år och växer ut igen till nästa höst.',
 'Varför bryr sig honorna om färger och sång? En hane med starka färger och kraft att sjunga länge är ofta frisk. En sjuk hane som nyser och ser trött ut har mindre chans. Honan som väljer en frisk hane får därför oftare friska ungar.'],
 [ch('q1', 'usage', 'Vilket ord beskriver en hona som väljer mycket noga?', ['Kräsen', 'Färgglad', 'Sjuk', 'Brun'],
     'Honorna är ofta kräsna och väljer noga vilken hane de vill ha.', 'よく{考|かんが}えて{相手|あいて}を{選|えら}ぶメスは「kräsen（えり{好|ごの}みする）」と{言|い}えます。'),
  ch('q2', 'detail', 'Var lever paradisfåglarna?', ['I regnskogen på Nya Guinea', 'I skogarna i Sverige', 'I öknen', 'Vid Medelhavet'],
     'Paradisfåglarna i regnskogen på Nya Guinea dansar dessutom för honorna.', 'フウチョウはニューギニアの{熱帯雨林|ねったいうりん}にすんでいます。'),
  tf('q3', 'detail', 'Den fågelsång som vi hör på våren kommer mest från honor.', False,
     'Den fågelsång som vi hör på våren kommer mest från hanar.', '{春|はる}に{聞|き}こえる{鳥|とり}のさえずりは、おもにオスのものです。'),
  tf('q4', 'inference', 'Ett gevir sitter kvar på huvudet hela livet.', False,
     'Gevir faller av varje år och växer ut igen till nästa höst.', '{枝角|えだづの}は{毎年|まいとし}{落|お}ちて、また{生|は}えてきます。'),
  ch('q5', 'inference', 'Varför väljer honan gärna en hane med starka färger?', ['Färgerna visar att han är frisk', 'Han är lättare att se för fiender', 'Han sjunger mindre', 'Han har inget gevir'],
     'En hane med starka färger och kraft att sjunga länge är ofta frisk.', '{色|いろ}が{鮮|あざ}やかで、{長|なが}くさえずる{力|ちから}があるオスは、たいてい{健康|けんこう}です。')])
conv = ('Ni pratar om hur djur och människor försöker vinna en partner.',
 ['Vilka fåglar hör du sjunga på våren där du bor?', 'Har du sett en påfågel visa sina fjädrar?',
  'Vilka likheter finns mellan djurens uppvaktning och människors?', 'Är du själv kräsen när det gäller mat eller annat?'])
fd(113, 'uppvaktning-och-kamp-om-en-partner', 'Uppvaktning och kamp om en partner', '{求愛|きゅうあい}と{相手|あいて}をめぐる{争|あらそ}い',
   'Lär dig beskriva hur djur försöker vinna en partner med färger, sång, dans och kamp, och förklara varför honorna ofta väljer noga.',
   '{動物|どうぶつ}が{色|いろ}、{鳴|な}き{声|ごえ}、ダンス、{争|あらそ}いで{相手|あいて}を{得|え}ようとするようすを{説明|せつめい}し、メスがなぜよく{考|かんが}えて{選|えら}ぶのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'evolution', 'djur'])
