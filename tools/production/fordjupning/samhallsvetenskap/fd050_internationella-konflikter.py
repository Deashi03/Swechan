import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Krig och fred i Europa', [
 'Ett krig är en väpnad konflikt där länder eller grupper slåss mot varandra under lång tid. Ofta börjar ett krig med en invasion: ett lands armé går över gränsen och in i ett annat land. Målet kan vara att ockupera landet eller en del av det.',
 'Under andra världskriget ockuperade Tyskland både Norge och Danmark. Sverige var inte med i kriget, men många i Sverige var rädda för en invasion. Därför byggde Sverige upp sitt försvar.',
 'Kriget förändrade också livet hemma. När många män var borta för att försvara landet tog kvinnor över deras jobb, till exempel i fabriker och på gårdar. Det gjorde att gamla könsroller började ändras, även om mycket blev som förut efter kriget.',
 'Efter andra världskriget har stora delar av Europa haft fred under lång tid, men inte hela Europa och inte hela tiden. År 2022 började Ryssland en stor invasion av Ukraina.',
 'Invasionen av Ukraina förändrade Sveriges säkerhetspolitik. Sverige valde att ansluta sig till Nato, och Försvarsmakten fick mer pengar. Målet är att ingen ska vilja angripa Sverige, så att landet kan fortsätta att leva i fred.'],
 [ch('q1', 'detail', 'Vilka länder ockuperade Tyskland under andra världskriget, enligt texten?', ['Norge och Danmark', 'Sverige och Finland', 'Norge och Sverige', 'Danmark och Finland'],
     'Under andra världskriget ockuperade Tyskland både Norge och Danmark.', 'ドイツはノルウェーとデンマークを{占領|せんりょう}しました。'),
  ch('q2', 'usage', 'Vilket ord passar? Ett lands armé går över gränsen och in i ett annat land. Det är en …', ['invasion', 'fred', 'säkerhetspolitik', 'könsroll'],
     'Ofta börjar ett krig med en invasion: ett lands armé går över gränsen och in i ett annat land.', 'ある{国|くに}の{軍隊|ぐんたい}が{国境|こっきょう}を{越|こ}えてほかの{国|くに}に{入|はい}ることを「invasion（{侵攻|しんこう}）」と{言|い}います。'),
  tf('q3', 'inference', 'Kriget gjorde att fler kvinnor arbetade utanför hemmet.', True,
     'När många män var borta för att försvara landet tog kvinnor över deras jobb, till exempel i fabriker och på gårdar.', '{男性|だんせい}が{国|くに}を{守|まも}るために{家|いえ}を{離|はな}れたので、{女性|じょせい}が{工場|こうじょう}や{農場|のうじょう}で{働|はたら}くようになりました。'),
  tf('q4', 'detail', 'Sverige var med i andra världskriget.', False,
     'Sverige var inte med i kriget, men många i Sverige var rädda för en invasion.', 'スウェーデンは{戦争|せんそう}に{参加|さんか}しませんでしたが、{多|おお}くの{人|ひと}が{侵攻|しんこう}を{恐|おそ}れていました。'),
  ch('q5', 'inference', 'Varför fick Försvarsmakten mer pengar?', ['Sveriges säkerhetspolitik förändrades efter invasionen av Ukraina', 'Sverige var med i andra världskriget', 'Könsrollerna ändrades i Sverige', 'Norge och Danmark var ockuperade'],
     'Invasionen av Ukraina förändrade Sveriges säkerhetspolitik.', 'ウクライナへの{侵攻|しんこう}によって、スウェーデンの{安全保障政策|あんぜんほしょうせいさく}が{変|か}わったからです。')])
conv = ('Ni pratar om krig, fred och säkerhet.',
 ['Vad vet du om hur Japan förändrades efter andra världskriget?', 'Varför tror du att Sverige inte var med i andra världskriget?',
  'Hur kan ett krig förändra könsrollerna i ett land?', 'Vad tycker du är viktigast för att ett land ska kunna leva i fred?'])
fd(50, 'internationella-konflikter', 'Internationella konflikter', '{国際紛争|こくさいふんそう}',
   'Lär dig förklara vad som händer när ett land angriper ett annat, hur krig kan förändra livet hemma och hur kriget i Ukraina har påverkat Sveriges säkerhet.',
   'ある{国|くに}がほかの{国|くに}を{攻撃|こうげき}すると{何|なに}が{起|お}きるか、{戦争|せんそう}が{国内|こくない}の{生活|せいかつ}をどう{変|か}えるか、そしてウクライナでの{戦争|せんそう}がスウェーデンの{安全保障|あんぜんほしょう}にどう{影響|えいきょう}したかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['politik', 'internationellt', 'säkerhet'])
