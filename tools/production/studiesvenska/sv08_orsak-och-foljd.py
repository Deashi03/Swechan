import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
TAGS[:]=['studiesvenska','samband']
def textplan(*ids):
    # textord (kvalitetskontraktet K1, etapp 5): ingen bild, förklaring + två exempel
    p=D+'images/visualPlan.json'; vp=json.load(open(p))
    for i in ids: vp['plan'][i]={'kind':'text','by':'manual'}
    open(p,'w').write(json.dumps(vp,ensure_ascii=False,separators=(',',':')).replace('},"','},\n"').replace('{"_comment"','{\n"_comment"',1)+'\n')
textplan('s.därmed.1')
E=[
n('anledning','en anledningen anledningar anledningarna','B1',
  s('{理由|りゆう}、きっかけ','Det som gör att något händer eller att någon gör något.','あることが{起|お}こったり、{人|ひと}が{何|なに}かをしたりする{理由|りゆう}。',
    'Vad är anledningen till att du kom för sent?','{遅|おく}れて{来|き}たのはどうしてですか。',
    coll=['anledningen till','av den anledningen','det finns ingen anledning att'],
    expl=('Anledning betyder nästan samma sak som orsak och skäl. Man säger anledningen till något och av den anledningen. Det finns ingen anledning att oroa sig betyder att man inte behöver oroa sig.',
          '「anledning」は「orsak（{原因|げんいん}）」や「skäl（{理由|りゆう}）」とほぼ{同|おな}じ{意味|いみ}です。「anledningen till 〜（〜の{理由|りゆう}）」「av den anledningen（そういうわけで）」のように{言|い}います。「Det finns ingen anledning att oroa sig」は「{心配|しんぱい}する{必要|ひつよう}はない」という{意味|いみ}です。')),
  inv=('SO',1)),
x('därmed','adverb','B2',
  s('それによって、したがって','Och på så sätt; som en följd av det som just har sagts.','そうすることで。{今|いま}{言|い}ったことの{結果|けっか}として。',
    'Hon läste varje dag och klarade därmed provet.','{彼女|かのじょ}は{毎日|まいにち}{勉強|べんきょう}し、それによって{試験|しけん}に{合格|ごうかく}しました。',
    ex2=('Tåget var sent, och därmed missade vi mötet.','{電車|でんしゃ}が{遅|おく}れ、そのため{私|わたし}たちは{会議|かいぎ}に{間|ま}に{合|あ}いませんでした。'),
    note=('Därmed står ofta efter och, mitt i meningen: … och fick därmed mer tid.','「därmed」は、よく「och」のあと、{文|ぶん}の{途中|とちゅう}に{置|お}かれます：「… och fick därmed mer tid（…そしてそれによって{時間|じかん}が{増|ふ}えた）」。'),
    reg='formal',
    expl=('Med därmed visar man att det som kommer efter är en följd av det som man just har sagt: Han sov mer och blev därmed mindre trött. Därför säger ungefär samma sak, men därmed är mer formellt och visar också hur något händer, alltså på så sätt. Ordet är vanligt i texter på universitetet och i nyheter.',
          '「därmed」は、{後|あと}に{続|つづ}くことが、{今|いま}{言|い}ったことの{結果|けっか}であることを{示|しめ}します：「{彼|かれ}はよく{眠|ねむ}るようになり、それによって{疲|つか}れにくくなった」。「därför（だから）」もほぼ{同|おな}じことを{言|い}いますが、「därmed」のほうが{改|あらた}まっていて、「そうすることで」という{方法|ほうほう}のニュアンスもあります。{大学|だいがく}の{文章|ぶんしょう}やニュースでよく{使|つか}われます。'),
    lab='som en följd'),
  s('それをもって、そこで','I och med det; när det har hänt.','それが{起|お}こったことで。それと{同時|どうじ}に。',
    'Hon sa tack till alla, och därmed var mötet slut.','{彼女|かのじょ}は{皆|みな}にお{礼|れい}を{言|い}い、それをもって{会議|かいぎ}は{終|お}わりました。',
    lab='i och med det',lv='C1',order=2),
  inv='SO'),
]
words=['s.orsak.1','s.skäl.1','s.anledning.1','s.följd.1','s.konsekvens.1','s.leda-till.1','s.medföra.1','s.bero-på.1','s.uppstå.1','s.därmed.1']
reading=('Varför är studenterna så trötta?',
 ['Kenji läser sin första termin vid universitetet i Uppsala. I kursen ska alla skriva en kort uppsats om ett problem och om dess orsaker. Kenji väljer en fråga som han själv känner till: varför sover så många studenter för lite?',
  'Först frågar han sina kursare. Sara säger att anledningen ofta är pengar: många arbetar på kvällarna och studerar på dagarna. Ali har ett annat skäl. Han spelar på datorn till sent på natten. Kenji förstår att tröttheten kan bero på flera saker samtidigt.',
  'Sedan skriver han om följderna. Att sova för lite kan leda till att man inte orkar lyssna på föreläsningarna. Det medför också att man lättare blir sjuk. En annan konsekvens är att problem uppstår i grupparbeten, när någon inte gör sin del.',
  'Läraren Karin läser texten och ger honom ett råd: – Håll isär orsak och följd. Skriv först varför något händer och sedan vad som händer efter. Därmed blir texten lättare att följa.',
  'Kenji skriver om texten. På slutet lägger han till ett eget exempel. När han själv började sova åtta timmar varje natt blev han mindre trött och fick därmed mer gjort.'],
 [ch('q1','detail','Vad ska alla i kursen skriva?',['En kort uppsats om ett problem och dess orsaker','Ett mejl till läraren','En lista med böcker som de har läst','En text om staden Uppsala'],'I kursen ska alla skriva en kort uppsats om ett problem och om dess orsaker.','{授業|じゅぎょう}では、{全員|ぜんいん}がある{問題|もんだい}とその{原因|げんいん}について{短|みじか}いレポートを{書|か}きます。'),
  ch('q2','cause','Varför sover Ali för lite?',['Han spelar på datorn till sent på natten','Han arbetar på kvällarna','Han är ofta sjuk','Han har för mycket att läsa'],'Han spelar på datorn till sent på natten.','{夜遅|よるおそ}くまでパソコンでゲームをしているからです。'),
  ch('q3','usage','Vad betyder det att tröttheten kan bero på flera saker?',['Att den kan ha flera orsaker','Att den kan leda till flera problem','Att bara några studenter är trötta','Att den går över snabbt'],'Att något beror på något betyder att det är orsaken. Tröttheten kan alltså ha flera orsaker.','「bero på」は「〜が{原因|げんいん}である」という{意味|いみ}です。つまり、{疲|つか}れには{原因|げんいん}がいくつもあり{得|え}ます。'),
  tf('q4','detail','Karin tycker att Kenji ska skriva om följderna före orsakerna.',False,'Karin säger: ”Skriv först varför något händer och sedan vad som händer efter.”','カリンは、まず{原因|げんいん}を、それから{結果|けっか}を{書|か}くように{言|い}っています。'),
  tf('q5','inference','Kenji fick mer gjort när han sov mer.',True,'När han själv började sova åtta timmar varje natt blev han mindre trött och fick därmed mer gjort.','{毎晩|まいばん}8{時間|じかん}{眠|ねむ}るようになって、{疲|つか}れが{減|へ}り、それによってより{多|おお}くのことができるようになりました。')])
conv=('Ni pratar om orsaker och följder i studielivet.',
 ['Vad är den vanligaste anledningen till att du blir trött?','Vilka följder får det när du sover för lite?','Kan ett litet problem leda till ett stort? Ge ett exempel.','Vad beror det på att vissa studenter klarar stressen bättre än andra?'])
module('orsak-och-foljd','SWC-KUL-07-02-01','{原因|げんいん}と{結果|けっか}',
 'Du lär dig att säga varför något händer och vad det leder till, så att du kan skriva om orsaker och följder i en uppsats eller säga dem på ett seminarium.',
 'なぜ{何|なに}かが{起|お}こるのか、そしてそれが{何|なに}につながるのかを{言|い}い{表|あらわ}す{言葉|ことば}を{学|まな}びます。レポートで{原因|げんいん}と{結果|けっか}について{書|か}いたり、ゼミで{話|はな}したりできるようになります。',
 'B1',[prev('m.teorier-och-modeller')],words,reading,conv,E,4867+8)
