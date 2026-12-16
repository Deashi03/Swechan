import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.dagvattendamm.1', explanation={'sv': 'I en dagvattendamm får vattnet stå stilla en tid. Då hinner smuts sjunka till botten, och vattnet rinner sedan långsamt vidare till en liten å eller en sjö. Många dagvattendammar ser ut som vanliga dammar, med fåglar och växter.',
 'ja': '{雨水調整池|うすいちょうせいち}では、{水|みず}をしばらく{静|しず}かにためておきます。そのあいだに{汚|よご}れが{底|そこ}に{沈|しず}み、{水|みず}はゆっくりと{小川|おがわ}や{湖|みずうみ}へ{流|なが}れていきます。{多|おお}くの{雨水調整池|うすいちょうせいち}は、{鳥|とり}や{植物|しょくぶつ}のいるふつうの{池|いけ}のように{見|み}えます。'})
fix('s.pumpstation.1', explanation={'sv': 'Pumpstationer behövs där marken är för platt eller där vattnet måste uppför en backe. Många pumpstationer är små hus som man knappt lägger märke till, eller bara ett lock i gräset. Ett vattenverk gör vattnet rent, men en pumpstation flyttar det bara.',
 'ja': 'ポンプ{場|じょう}は、{土地|とち}が{平|たい}らすぎる{場所|ばしょ}や、{水|みず}を{坂|さか}の{上|うえ}へ{送|おく}らなければならない{場所|ばしょ}で{必要|ひつよう}です。{多|おお}くのポンプ{場|じょう}は、ほとんど{気|き}づかないような{小|ちい}さな{建物|たてもの}か、{草|くさ}の{中|なか}のふただけです。{浄水場|じょうすいじょう}は{水|みず}をきれいにしますが、ポンプ{場|じょう}は{水|みず}を{運|はこ}ぶだけです。'})
reading = ('När vattnet inte rinner av sig självt', [
 'Det mesta avloppsvattnet i en stad rinner med självfall, alltså nedåt i ledningar som lutar. Men där marken är platt, eller där vattnet måste uppför en backe, behövs en pumpstation. Det kan vara ett litet hus eller bara ett lock i gräset. Från pumpstationen trycker pumparna upp vattnet i en tryckledning, och från en högre punkt kan det sedan rinna vidare av sig självt.',
 'I pumpstationen samlas vattnet i en brunn. En flottör flyter på vattenytan och följer med upp och ner. När vattnet når en viss nivå startar pumpen, och när nivån har sjunkit stängs den av.',
 'Pumpar kan gå sönder. Det vanligaste problemet är att pumpen blir igensatt av våtservetter och annat som inte borde ha spolats ner. Ett haveri i en pump kan göra att avloppsvatten rinner ut i en sjö. Därför finns det en drifttekniker i tjänst även på natten, som åker ut när en pumpstation skickar ett larm.',
 'Vid kraftiga regn blir det mycket vatten på kort tid. För att ledningarna inte ska bli fulla bygger många kommuner en dagvattendamm. Där samlas regnvattnet och rinner sedan långsamt vidare. Dammen fördröjer alltså vattnet.',
 'Ändå kan ledningarna bli så fulla att vattnet trycks tillbaka in i husen. Då kan det bli källaröversvämning, och vatten kommer upp genom golvbrunnen. En backventil i avloppsledningen skyddar mot det. Den släpper bara igenom vatten åt ett håll och stänger sig själv om vattnet börjar rinna åt fel håll.'],
 [ch('q1', 'detail', 'Vad gör flottören i pumpstationen?', ['Den följer vattenytan och startar pumpen vid en viss nivå', 'Den stoppar våtservetter', 'Den gör vattnet rent', 'Den trycker vattnet uppför backen'],
     'När vattnet når en viss nivå startar pumpen, och när nivån har sjunkit stängs den av.', '{水|みず}がある{高|たか}さに{達|たっ}するとポンプが{動|うご}き{出|だ}し、{水位|すいい}が{下|さ}がると{止|と}まります。'),
  tf('q2', 'detail', 'En backventil släpper igenom vatten åt båda hållen.', False,
     'Den släpper bara igenom vatten åt ett håll och stänger sig själv om vattnet börjar rinna åt fel håll.', '{逆止弁|ぎゃくしべん}は{水|みず}を{一方向|いちほうこう}にしか{通|とお}さず、{水|みず}が{逆|ぎゃく}に{流|なが}れ{始|はじ}めると{自分|じぶん}で{閉|し}まります。'),
  ch('q3', 'usage', 'Vad gör en dagvattendamm med regnvattnet?', ['Den fördröjer det', 'Den pumpar det uppför', 'Den gör det till avloppsvatten', 'Den släpper in det i källaren'],
     'Dammen fördröjer alltså vattnet.', 'つまり、{池|いけ}は{水|みず}の{流|なが}れを{遅|おく}らせます。'),
  ch('q4', 'inference', 'Varför ska man inte spola ner våtservetter i toaletten?', ['De kan göra pumparna igensatta', 'De fördröjer regnvattnet', 'De gör backventilen starkare', 'De behövs i dagvattendammen'],
     'Det vanligaste problemet är att pumpen blir igensatt av våtservetter och annat som inte borde ha spolats ner.', 'いちばんよくある{問題|もんだい}は、ウェットティッシュなど、{流|なが}すべきではなかったものでポンプが{詰|つ}まることです。'),
  tf('q5', 'inference', 'En pumpstation kan behöva lagas mitt i natten.', True,
     'Därför finns det en drifttekniker i tjänst även på natten, som åker ut när en pumpstation skickar ett larm.', 'そのため、{夜|よる}も{運転管理|うんてんかんり}の{技術者|ぎじゅつしゃ}が{勤務|きんむ}していて、ポンプ{場|じょう}から{警報|けいほう}が{来|く}ると{現場|げんば}に{向|む}かいます。')])
conv = ('Ni pratar om pumpar, kraftiga regn och vatten i källaren.',
 ['Har du någon gång haft vatten i källaren eller i ett badrum? Vad hände?', 'Vad gör du hemma för att inte få stopp i avloppet?',
  'Skulle du vilja arbeta som drifttekniker med jour på natten?', 'Hur skyddar man hus mot kraftiga regn där du kommer ifrån?'])
fd(285, 'pumpstationer-och-oversvamningar', 'Pumpstationer och översvämningar', 'ポンプ{場|じょう}と{浸水|しんすい}',
   'Lär dig förklara hur pumpstationer flyttar avloppsvatten och hur man skyddar staden och husen mot för mycket vatten.',
   'ポンプ{場|じょう}が{下水|げすい}をどう{運|はこ}ぶか、そして{多|おお}すぎる{水|みず}から{町|まち}や{家|いえ}をどう{守|まも}るかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'vatten'])
