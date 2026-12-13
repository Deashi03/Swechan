import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Välkommen till huset', [
 'Innan Aiko och Erik flyttar till radhuset hälsar de på Eriks syster. Hon bor i ett stort flerbostadshus i stan.',
 'Vid porten trycker de in portkoden. I trapphuset finns en hiss, men den är trasig. De går uppför trappan till femte våningen.',
 'På systerns ytterdörr sitter en namnskylt. De trycker på ringklockan. – Välkommen! säger systern. Under namnskylten finns en brevlåda i dörren.',
 'Systern visar dem lägenheten. Den har tre rum och ett litet arbetsrum, där hon jobbar två dagar i veckan. Längst ner i huset finns också ett rum för cyklar.',
 'Mellan husen finns en stor gård med en lekplats och en grill. – På sommaren grillar alla grannar tillsammans, säger systern.',
 '– Det låter trevligt, säger Aiko. I ett flerbostadshus träffar man fler människor än i ett radhus.'],
 [ch('q1', 'detail', 'Hur kommer de in genom porten?', ['De trycker in portkoden.', 'De ringer på ringklockan.', 'Systern öppnar.', 'Porten är öppen.'],
     'Vid porten trycker de in portkoden.', '{入|い}り{口|ぐち}の{暗証番号|あんしょうばんごう}を{押|お}して{入|はい}ります。'),
  ch('q2', 'detail', 'Varför går de i trappan?', ['Hissen är trasig.', 'De vill gå.', 'Det finns ingen hiss.', 'Systern bor på första våningen.'],
     'I trapphuset finns en hiss, men den är trasig.', 'エレベーターが{故障|こしょう}しているからです。'),
  tf('q3', 'detail', 'Systerns brevlåda sitter i ytterdörren.', True,
     'Under namnskylten finns en brevlåda i dörren.', '{郵便受|ゆうびんう}けは{玄関|げんかん}のドアの{表札|ひょうさつ}の{下|した}にあります。'),
  ch('q4', 'usage', 'Vad gör systern i arbetsrummet?', ['Hon jobbar där.', 'Hon sover där.', 'Hon lagar mat där.', 'Hon har sin cykel där.'],
     'Den har tre rum och ett litet arbetsrum, där hon jobbar två dagar i veckan.', '{週|しゅう}に2{日|にち}、{書斎|しょさい}で{仕事|しごと}をしています。'),
  tf('q5', 'inference', 'Aiko tycker att man träffar fler människor i ett flerbostadshus.', True,
     'I ett flerbostadshus träffar man fler människor än i ett radhus.', 'テラスハウスより{集合住宅|しゅうごうじゅうたく}のほうが{多|おお}くの{人|ひと}に{会|あ}えると{言|い}っています。')])
conv = ('En vän ska hälsa på dig för första gången. Du förklarar i telefon hur man kommer in i huset och hittar din dörr.',
 ['Hur kommer man in i huset där du bor?', 'Har ditt hus hiss? Brukar du ta hissen eller trappan?',
  'Vad står det på namnskylten på din dörr?', 'Bor du hellre i ett flerbostadshus eller i ett eget hus? Varför?'])
vd(31, 'porten-trapphuset-och-dorren', 'Porten, trapphuset och dörren', '{入|い}り{口|ぐち}、{階段室|かいだんしつ}、ドア',
   'Lär dig förklara hur man kommer in i ett flerbostadshus och hittar rätt dörr.',
   '{集合住宅|しゅうごうじゅうたく}にどうやって{入|はい}り、{正|ただ}しいドアを{見|み}つけるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['hemmet', 'boende'])
