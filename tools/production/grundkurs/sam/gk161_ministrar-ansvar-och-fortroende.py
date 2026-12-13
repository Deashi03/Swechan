import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.misstroendeförklaring.1', explanation={
    'sv': 'Om mer än hälften av alla riksdagsledamöter röstar för en misstroendeförklaring mot en minister, måste ministern lämna regeringen. Om det gäller statsministern måste hela regeringen gå. Minst 35 riksdagsledamöter måste be om en sådan omröstning. Det är riksdagens sätt att visa att den inte längre har förtroende för någon i regeringen.',
    'ja': '{国会議員|こっかいぎいん}{全体|ぜんたい}の{半数|はんすう}を{超|こ}える{人|ひと}がある{大臣|だいじん}への{不信任|ふしんにん}に{賛成|さんせい}すると、その{大臣|だいじん}は{政府|せいふ}を{去|さ}らなければなりません。{首相|しゅしょう}の{場合|ばあい}は、{政府|せいふ}{全体|ぜんたい}が{退|しりぞ}きます。この{投票|とうひょう}を{求|もと}めるには、{少|すく}なくとも35{人|にん}の{国会議員|こっかいぎいん}が{必要|ひつよう}です。{国会|こっかい}が{政府|せいふ}の{誰|だれ}かをもう{信頼|しんらい}していないことを{示|しめ}す{方法|ほうほう}です。'})

fix('s.regeringssammanträde.1', explanation={
 'sv': 'I Sverige fattar regeringen sina beslut tillsammans vid regeringssammanträden, och minst fem statsråd måste vara med. En minister får alltså inte ensam bestämma vad en statlig myndighet ska göra i en viss fråga. Regeringssammanträden hålls i regel en gång i veckan.',
 'ja': 'スウェーデンでは、{政府|せいふ}は{閣議|かくぎ}で{一緒|いっしょ}に{決定|けってい}を{下|くだ}し、{少|すく}なくとも5{人|にん}の{閣僚|かくりょう}が{出席|しゅっせき}しなければなりません。つまり、{大臣|だいじん}が{一人|ひとり}で{国|くに}の{機関|きかん}が{特定|とくてい}の{問題|もんだい}で{何|なに}をするかを{決|き}めることはできません。{閣議|かくぎ}はふつう{週|しゅう}に{一度|いちど}{開|ひら}かれます。'})
reading = ('När en minister måste gå', [
 'Varje minister har ett eget ansvarsområde. Finansministern har ansvar för statens pengar och för statsbudgeten. Utrikesministern har ansvar för kontakterna med andra länder. Men de viktiga besluten fattar regeringen tillsammans, vid ett regeringssammanträde. Det hålls oftast en gång i veckan.',
 'En minister är en politisk person, och hon kan få mycket kritik. Om en minister har gjort ett stort misstag, kan hon välja att avgå. Det betyder att hon själv lämnar sitt uppdrag.',
 'Riksdagen kan också bestämma att en minister måste gå. Det kallas en misstroendeförklaring. Om mer än hälften av alla riksdagsledamöter röstar för den, måste ministern lämna regeringen. Om det gäller statsministern, måste hela regeringen gå. Det händer inte ofta, men det är ett viktigt sätt för riksdagen att granska regeringen.',
 'När en minister har avgått, utser statsministern en efterträdare. Ofta berättar statsministern om det på en presskonferens, där journalister kan ställa frågor. Efterträdaren kan tillträda redan dagen efter.',
 'Den nya ministern har inte mycket tid att lära sig. Hon måste snabbt förstå sitt nya ansvarsområde och samtidigt svara på frågor från riksdagen och tidningarna.'],
 [ch('q1', 'detail', 'Var fattar regeringen de viktiga besluten?', ['Vid ett regeringssammanträde', 'På en presskonferens', 'I riksdagens kammare', 'Hos finansministern'],
     'Men de viktiga besluten fattar regeringen tillsammans, vid ett regeringssammanträde.', '{大切|たいせつ}な{決定|けってい}は、{閣議|かくぎ}で{政府|せいふ}がみんなで{一緒|いっしょ}に{下|くだ}します。'),
  ch('q2', 'usage', 'Vad betyder det att en minister avgår?', ['Hon lämnar själv sitt uppdrag', 'Hon reser till ett annat land', 'Hon börjar i ett nytt uppdrag', 'Hon får en ny efterträdare som chef'],
     'Det betyder att hon själv lämnar sitt uppdrag.', '「avgå」は、{大臣|だいじん}が{自分|じぶん}から{役目|やくめ}をやめることです。'),
  tf('q3', 'detail', 'Om riksdagen ger statsministern en misstroendeförklaring, måste hela regeringen gå.', True,
     'Om det gäller statsministern, måste hela regeringen gå.', '{首相|しゅしょう}が{不信任|ふしんにん}を{受|う}けると、{政府|せいふ}{全体|ぜんたい}が{退|しりぞ}かなければなりません。'),
  ch('q4', 'detail', 'Vem utser en efterträdare när en minister har avgått?', ['Statsministern', 'Riksdagen', 'Utrikesministern', 'Journalisterna'],
     'När en minister har avgått, utser statsministern en efterträdare.', '{大臣|だいじん}が{辞任|じにん}すると、{首相|しゅしょう}が{後任|こうにん}を{任命|にんめい}します。'),
  tf('q5', 'inference', 'En ny minister har ofta lång tid på sig att lära sig sitt ansvarsområde.', False,
     'Den nya ministern har inte mycket tid att lära sig.', '{新|あたら}しい{大臣|だいじん}には、{学|まな}ぶ{時間|じかん}があまりありません。')])
conv = ('Ni pratar om ministrar som avgår.',
 ['Vilka skäl kan det finnas för en minister att avgå?', 'Händer det ofta att ministrar avgår i Japan?',
  'Vilket ansvarsområde tycker du är svårast för en minister? Varför?', 'Vad skulle du fråga en ny minister på en presskonferens?'])
gk(161, 'ministrar-ansvar-och-fortroende', 'Ministrar, ansvar och förtroende', '{大臣|だいじん}、{責任|せきにん}、{信任|しんにん}',
   'Lär dig förklara hur ministrarna delar på arbetet i regeringen, och vad som händer när en minister avgår eller förlorar riksdagens förtroende.',
   '{大臣|だいじん}たちが{政府|せいふ}の{仕事|しごと}をどう{分担|ぶんたん}するのか、そして{大臣|だいじん}が{辞任|じにん}したり{国会|こっかい}の{信任|しんにん}を{失|うしな}ったりしたときに{何|なに}が{起|お}こるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['politik', 'regering', 'riksdag'],
   factSources=[('Regeringsärenden avgörs vid regeringssammanträde, där minst fem statsråd ska delta.', 'Regeringsformen 7 kap. 3–4 §§ (riksdagen.se)', 'årligen'),
                ('En misstroendeförklaring kräver att mer än hälften av riksdagens ledamöter röstar för den; gäller den statsministern ska hela regeringen entledigas.', 'Regeringsformen 13 kap. 4 § och 6 kap. 7–8 §§ (riksdagen.se)', 'årligen')])
