import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från frö till planta', [
 'Ett frö är en liten växt som väntar. Inne i fröet finns en mycket liten planta och ett näringsförråd, alltså mat som plantan kan använda när den börjar växa. Runt fröet sitter fröskalet, som skyddar fröet mot torka, kyla och djur.',
 'För att ett frö ska gro behöver det vatten, värme och syre. Först tar fröet upp vatten och sväller. Sedan spricker fröskalet, och en vit grodd kommer ut. Grodden växer nedåt och blir den första roten. Strax efter växer ett skott uppåt mot ljuset. När skottet syns ovanför jorden, säger man att växten har kommit upp.',
 'De första bladen kallas hjärtblad. Hos en böna är de tjocka och runda, och de ser helt annorlunda ut än de vanliga bladen som kommer senare. En ung växt som just har grott och bara har sina första små blad kallas groddplanta. Den lever på näringsförrådet tills den har fått riktiga blad och kan göra sin egen mat med hjälp av solljuset.',
 'Groningstiden är olika för olika växter. Bönor och sallad kan gro på bara några dagar, medan vissa frön från träd och buskar gror först efter en lång och kall vinter. På det sättet gror de på våren och inte mitt i en kall höst. Därför kan man behöva lägga sådana frön i kylskåpet en tid innan man sår dem.',
 'Ett frö kan vara grobart i många år, men inte för alltid. Gamla frön gror sämre, och därför står det på fröpåsen hur länge fröna kan sparas. Groningen hos ett frö kan man också testa själv: lägg tio frön på fuktigt papper och räkna hur många som gror. Groddar av till exempel bönor kan man också äta.'],
 [ch('q1', 'detail', 'Vad behöver ett frö för att gro?', ['Vatten, värme och syre', 'Ljus och sand', 'Bara mörker', 'Kyla och torka'],
     'För att ett frö ska gro behöver det vatten, värme och syre.', '{種|たね}が{発芽|はつが}するには、{水|みず}と{暖|あたた}かさと{酸素|さんそ}が{必要|ひつよう}です。'),
  ch('q2', 'detail', 'Vad blir grodden till?', ['Den första roten', 'Det första bladet', 'Fröskalet', 'En blomma'],
     'Grodden växer nedåt och blir den första roten.', '{芽|め}は{下|した}に{向|む}かって{伸|の}び、{最初|さいしょ}の{根|ね}になります。'),
  ch('q3', 'usage', 'Varför kan en groddplanta växa fast den inte har riktiga blad?', ['Den lever på näringsförrådet', 'Den får mat från fröskalet', 'Den växer bara i mörker', 'Den tar mat från andra växter'],
     'Den lever på näringsförrådet tills den har fått riktiga blad och kan göra sin egen mat med hjälp av solljuset.', '{本当|ほんとう}の{葉|は}ができて{自分|じぶん}で{養分|ようぶん}をつくれるようになるまで、{養分|ようぶん}の{蓄|たくわ}えで{生|い}きています。'),
  tf('q4', 'inference', 'Vissa frön från träd gror först efter en kall vinter för att inte gro mitt i en kall höst.', True,
     'På det sättet gror de på våren och inte mitt i en kall höst.', 'そうすることで、{寒|さむ}い{秋|あき}ではなく{春|はる}に{発芽|はつが}します。'),
  tf('q5', 'detail', 'Frön är grobara för alltid.', False,
     'Ett frö kan vara grobart i många år, men inte för alltid.', '{種|たね}は{何年|なんねん}も{発芽|はつが}{能力|のうりょく}を{保|たも}てますが、いつまでもではありません。')])
conv = ('Ni pratar om frön och om att få dem att gro.',
 ['Har du någon gång fått ett frö att gro? Vilket?', 'Vilka groddar äter man i Japan?',
  'Varför tror du att vissa frön väntar länge innan de gror?', 'Vad skulle du vilja odla, om du hade en egen trädgård?'])
fd(497, 'fro-och-groning', 'Frö och groning', '{種|たね}と{発芽|はつが}',
   'Lär dig beskriva hur ett frö gror, vad fröet behöver för att börja växa och varför vissa frön väntar länge innan de gror.',
   '{種|たね}がどのように{発芽|はつが}するか、{育|そだ}ち{始|はじ}めるために{何|なに}が{必要|ひつよう}か、そしてなぜ{発芽|はつが}までに{長|なが}く{待|ま}つ{種|たね}があるのかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['botanik', 'växter'])
