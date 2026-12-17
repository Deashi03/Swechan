import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.internationell.1', examples=[{'sv': 'Hon skickar ett internationellt brev.', 'ja': '{彼女|かのじょ}は{外国|がいこく}{宛|あ}ての{手紙|てがみ}を{送|おく}ります。'}])
fix('s.rapportera.1', examples=[{'sv': 'Man kan rapportera problem med en medicin till myndigheten.', 'ja': '{薬|くすり}の{問題|もんだい}は{当局|とうきょく}に{報告|ほうこく}できます。'}])
fix('s.rapportera.4', defSv='Om polisen: skriva ner att någon har brutit mot en regel, så att hen måste betala pengar som straff.')
fix('s.nyhetssändning.1', defSv='Dagens nyheter i radio eller på tv, vid en viss tid.',
    defJa='{決|き}まった{時間|じかん}にラジオやテレビで{伝|つた}える、その{日|ひ}のニュース。')
fix('s.avsändare.1', defSv='Den som skickar ett brev eller något annat med posten.', defJa='{手紙|てがみ}などを{郵便|ゆうびん}で{送|おく}る{人|ひと}。')
reading = ('Nyheter från hela världen', [
 'När något stort händer i ett annat land vill många veta mer. Utrikesnyheter berättar om det som händer i omvärlden: val, olyckor, bränder och möten mellan ledare.',
 'Men hur kommer nyheterna till oss? Många texter kommer från en nyhetsbyrå. En stor nyhetsbyrå har journalister i nästan alla länder. Den skriver korta texter och säljer dem till tidningar, radio och tv. Därför kan samma text stå i många tidningar samtidigt.',
 'Större redaktioner har också en egen korrespondent i några länder. Korrespondenten Hiroshi bor i Berlin och rapporterar om Tyskland för japansk tv. Han kan språket och känner landet, så han kan förklara varför något händer, inte bara vad som händer.',
 'Ibland är Hiroshi med i kvällens nyhetssändning. När något mycket viktigt händer blir det en direktsändning: tittarna ser honom på tv samtidigt som han berättar vad som händer i staden just nu.',
 'Många frågor i dag är internationella eller till och med globala, till exempel klimatet. Därför är det bra att läsa nyheter från flera länder. Men tänk alltid på vem avsändaren är. En nyhetssajt som ägs av en stat kanske bara visar det som staten vill att världen ska se.'],
 [ch('q1', 'usage', 'Vad handlar utrikesnyheter om?', ['Det som händer i andra länder', 'Det som händer i den egna staden', 'Bara sport', 'Vädret i morgon'],
     'Utrikesnyheter berättar om det som händer i omvärlden: val, olyckor, bränder och möten mellan ledare.', '{海外|かいがい}ニュースは、{選挙|せんきょ}や{事故|じこ}、{火事|かじ}、{指導者|しどうしゃ}どうしの{会談|かいだん}など、{世界|せかい}で{起|お}きていることを{伝|つた}えます。'),
  tf('q2', 'detail', 'En nyhetsbyrå säljer sina texter till tidningar, radio och tv.', True,
     'Den skriver korta texter och säljer dem till tidningar, radio och tv.', '{通信社|つうしんしゃ}は{短|みじか}い{記事|きじ}を{書|か}いて、{新聞|しんぶん}やラジオ、テレビに{売|う}ります。'),
  ch('q3', 'inference', 'Varför kan samma text stå i många tidningar?', ['Den kommer från samma nyhetsbyrå', 'Journalisterna skriver av varandra', 'Läsarna skickar in den', 'Korrespondenten skriver alla texter'],
     'Därför kan samma text stå i många tidningar samtidigt.', '{多|おお}くの{新聞|しんぶん}が{同|おな}じ{通信社|つうしんしゃ}から{記事|きじ}を{買|か}うので、{同|おな}じ{文章|ぶんしょう}が{同時|どうじ}に{載|の}ることがあります。'),
  tf('q4', 'detail', 'Hiroshi bor i Tokyo och rapporterar om Japan.', False,
     'Korrespondenten Hiroshi bor i Berlin och rapporterar om Tyskland för japansk tv.', 'ヒロシはベルリンに{住|す}んで、{日本|にほん}のテレビのためにドイツのことを{伝|つた}えています。'),
  ch('q5', 'usage', 'Vad är en direktsändning?', ['Tittarna ser något samtidigt som det händer', 'En nyhet från en nyhetsbyrå', 'En kort text på nätet', 'En gammal film'],
     'När något mycket viktigt händer blir det en direktsändning: tittarna ser honom på tv samtidigt som han berättar vad som händer i staden just nu.', '{生放送|なまほうそう}では、{視聴者|しちょうしゃ}は{出来事|できごと}と{同時|どうじ}にテレビで{見|み}ることができます。')])
conv = ('Ni pratar om hur ni följer nyheter från andra länder.',
 ['Läser du utrikesnyheter? Från vilka länder?', 'Vilka globala frågor tycker du är viktigast just nu?',
  'Skulle du vilja arbeta som korrespondent? I vilket land?', 'Hur tar du reda på vem avsändaren av en nyhet är?'])
gk(211, 'nyheter-fran-omvarlden', 'Nyheter från omvärlden', '{世界|せかい}からのニュース',
   'Lär dig hur nyheter från andra länder kommer till tidningar, radio och tv, och varför det är viktigt att veta vem som står bakom en nyhet.',
   '{海外|かいがい}のニュースがどのように{新聞|しんぶん}やラジオ、テレビに{届|とど}くのかを{学|まな}び、ニュースの{発信者|はっしんしゃ}を{知|し}ることがなぜ{大切|たいせつ}なのかがわかるようになります。',
   'B1', reading, conv, tags=['medier', 'nyheter', 'omvärld'])
