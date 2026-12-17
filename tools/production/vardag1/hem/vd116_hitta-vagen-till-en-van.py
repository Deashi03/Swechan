import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Ett sms om vägen', [
 'Naoko ska hälsa på sin vän Lars på lördag. Han bor i ett gammalt hus utanför stan. Lars skickar ett långt sms om färdvägen från bussen:',
 'Gå av bussen vid torget. Gå först nedför backen och sedan längs en lång allé med höga träd. Du passerar en kyrka på vänster sida.',
 'Efter kyrkan finns det en smal gränd mellan två röda hus. Det är en genväg, så ta den! Sedan kommer du till skogen.',
 'I skogen följer du en stig i ungefär tio minuter. Till sist går du uppför en kort backe, och då ser du mitt gula hus. Om du vill kan du köpa bullar på vägen, i affären vid torget.',
 'Naoko går precis som Lars har skrivit. Men i skogen blir hon osäker. Det finns två stigar! Hon ringer Lars. – Ta den till höger, säger han. Fem minuter senare står hon vid hans dörr med en påse bullar.'],
 [ch('q1', 'detail', 'Var ska Naoko gå av bussen?', ['Vid torget', 'Vid kyrkan', 'Vid skogen', 'Vid Lars hus'],
     'Gå av bussen vid torget.', '{広場|ひろば}でバスを{降|お}ります。'),
  ch('q2', 'usage', 'Lars skriver att gränden är en genväg. Vad betyder det?', ['Den är kortare än den vanliga vägen.', 'Den är farlig.', 'Den går uppför en backe.', 'Den har träd på båda sidor.'],
     'Det är en genväg, så ta den!', '「genväg」は{近道|ちかみち}、つまりふつうの{道|みち}より{短|みじか}い{道|みち}のことです。'),
  tf('q3', 'detail', 'Kyrkan ligger på höger sida.', False,
     'Du passerar en kyrka på vänster sida.', '{教会|きょうかい}は{左側|ひだりがわ}にあります。'),
  tf('q4', 'inference', 'Naoko köper bullar till Lars.', True,
     'Fem minuter senare står hon vid hans dörr med en påse bullar.', 'ナオコは{菓子|かし}パンの{袋|ふくろ}を{持|も}って{来|き}たので、{途中|とちゅう}で{買|か}ったとわかります。'),
  ch('q5', 'detail', 'Varför ringer Naoko till Lars?', ['Hon vet inte vilken stig hon ska ta.', 'Bussen är sen.', 'Affären är stängd.', 'Hon hittar inte kyrkan.'],
     'Det finns två stigar!', '{森|もり}の{中|なか}に{小道|こみち}が{二|ふた}つあって、どちらに{行|い}けばいいかわからなかったからです。')])
conv = ('Ni beskriver vägen hem till er för någon som aldrig har varit där.',
 ['Hur går man från närmaste buss eller tåg till där du bor?', 'Brukar du ta genvägar? Var?',
  'Tycker du om att gå på stigar i skogen?', 'Vad köper du gärna på vägen när du hälsar på någon?'])
vd(116, 'hitta-vagen-till-en-van', 'Hitta vägen till en vän', '{友達|ともだち}の{家|いえ}への{道|みち}',
   'Lär dig beskriva en väg steg för steg: vart man går, vad man passerar och var man kan ta en genväg.',
   '{道順|みちじゅん}を{一|ひと}つずつ{説明|せつめい}し、どこへ{行|い}くか、{何|なに}の{前|まえ}を{通|とお}るか、どこで{近道|ちかみち}できるかを{言|い}えるようになります。',
   'B1', reading, conv, tags=['vägbeskrivning', 'resor'])
