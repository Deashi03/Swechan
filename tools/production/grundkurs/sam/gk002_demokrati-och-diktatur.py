import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.demokrati.1', examples=[{'sv': 'I en demokrati får alla vuxna i landet rösta.', 'ja': '{民主主義|みんしゅしゅぎ}の{国|くに}では、その{国|くに}のすべての{大人|おとな}が{投票|とうひょう}できます。'}],
    explanation={'sv': 'Ordet är mycket gammalt och betyder ”folket styr”. I en demokrati kan folket byta ledare i fria val, och alla får säga vad de tycker.',
                 'ja': '「{民衆|みんしゅう}が{治|おさ}める」という{意味|いみ}の、とても{古|ふる}い{言葉|ことば}です。{民主主義|みんしゅしゅぎ}では、{国民|こくみん}が{自由|じゆう}な{選挙|せんきょ}で{指導者|しどうしゃ}を{替|か}えることができ、だれでも{思|おも}っていることを{言|い}えます。'})
fix('s.diktatur.1', explanation={'sv': 'I en diktatur bestämmer ledarna utan att fråga folket. Den som säger emot makthavarna kan straffas, och tidningarna får inte skriva fritt.',
                 'ja': '{独裁国家|どくさいこっか}では、{指導者|しどうしゃ}が{国民|こくみん}に{聞|き}かずに{決|き}めます。{権力者|けんりょくしゃ}に{反対|はんたい}する{人|ひと}は{罰|ばっ}せられることがあり、{新聞|しんぶん}は{自由|じゆう}に{書|か}けません。'})
fix('s.makthavare.1', examples=[
    {'sv': 'Makthavarna lyssnade inte på folket.', 'ja': '{権力者|けんりょくしゃ}たちは{国民|こくみん}の{声|こえ}を{聞|き}きませんでした。'},
    {'sv': 'Tidningarna skriver om vad landets makthavare gör.', 'ja': '{新聞|しんぶん}は、{国|くに}の{権力者|けんりょくしゃ}たちが{何|なに}をしているかを{書|か}きます。'}],
    explanation={'sv': 'En makthavare är någon som har makt att bestämma över andra, till exempel ledaren för ett land. Ordet används oftast i plural, makthavarna, och är vanligt i nyheter. Det kan låta lite negativt, till exempel när man säger att makthavarna inte lyssnar på folket.',
                 'ja': '「makthavare」は、{国|くに}の{指導者|しどうしゃ}のように、ほかの{人|ひと}について{決|き}める{力|ちから}を{持|も}つ{人|ひと}のことです。たいてい{複数形|ふくすうけい}の「makthavarna（{権力者|けんりょくしゃ}たち）」で{使|つか}われ、ニュースによく{出|で}てきます。「{権力者|けんりょくしゃ}が{国民|こくみん}の{声|こえ}を{聞|き}かない」と{言|い}うときのように、{少|すこ}し{否定的|ひていてき}な{響|ひび}きを{持|も}つことがあります。'})
fix('s.opposition.1', defSv='De partier och grupper som inte har makten och som säger emot dem som styr.',
    defJa='{権力|けんりょく}を{持|も}たず、{国|くに}を{治|おさ}めている{側|がわ}に{反対|はんたい}する{政党|せいとう}やグループ。',
    examples=[{'sv': 'Oppositionen var emot beslutet.', 'ja': '{野党|やとう}はその{決定|けってい}に{反対|はんたい}しました。'},
              {'sv': 'Partiet har suttit i opposition i åtta år.', 'ja': 'その{党|とう}は8{年間|ねんかん}、{野党|やとう}の{立場|たちば}にいます。'}],
    explanation={'sv': 'Oppositionen är de partier och grupper som inte styr landet just nu. De följer noga vad de som har makten gör, säger emot dem och föreslår andra vägar. I en demokrati är oppositionen fri och kan vinna nästa val. I en diktatur får oppositionen ofta inte finnas.',
                 'ja': '「opposition」は、{今|いま}{国|くに}を{治|おさ}めていない{政党|せいとう}やグループのことです。{権力|けんりょく}を{持|も}つ{側|がわ}が{何|なに}をするかをよく{見|み}て、{反対|はんたい}し、{別|べつ}の{方法|ほうほう}を{提案|ていあん}します。{民主主義|みんしゅしゅぎ}の{国|くに}では{野党|やとう}は{自由|じゆう}に{活動|かつどう}でき、{次|つぎ}の{選挙|せんきょ}で{勝|か}つこともあります。{独裁国家|どくさいこっか}では、{反対勢力|はんたいせいりょく}はしばしば{存在|そんざい}することが{許|ゆる}されません。'})
fix('s.våld.1', examples=[{'sv': 'Våld är aldrig ett bra sätt att lösa problem.', 'ja': '{暴力|ぼうりょく}は{決|けっ}して{問題|もんだい}を{解決|かいけつ}するよい{方法|ほうほう}ではありません。'}])
fix('s.förtrycka.1', explanation={'sv': 'Att förtrycka betyder att den som har makten gör så att andra inte kan leva fritt, till exempel med våld eller hårda lagar. En diktatur förtrycker ofta oppositionen. Substantivet är förtryck: man kan leva under förtryck.',
                 'ja': '「förtrycka」は、{権力|けんりょく}を{持|も}つ{人|ひと}が、{暴力|ぼうりょく}や{厳|きび}しい{法律|ほうりつ}などで、ほかの{人|ひと}が{自由|じゆう}に{生|い}きられないようにすることです。{独裁国家|どくさいこっか}は、よく{反対勢力|はんたいせいりょく}を{抑圧|よくあつ}します。{名詞|めいし}は「förtryck（{抑圧|よくあつ}）」で、「leva under förtryck（{抑圧|よくあつ}のもとで{暮|く}らす）」のように{使|つか}います。'})

reading = ('Vem har makten?', [
 'Vem har makten i ett land? Den frågan är viktig när man vill förstå skillnaden mellan demokrati och diktatur. Makt betyder att man kan bestämma över andra människor.',
 'I en demokrati har folket makten. I Sveriges grundlag står det att all makt kommer från folket. Folket väljer sina ledare i fria val. Det betyder att man kan välja mellan olika partier och rösta i hemlighet. Oppositionen får säga emot dem som styr, och om folket inte tycker om dem som styr kan det byta makthavare i nästa val.',
 'I en diktatur är det tvärtom. En diktator eller en liten grupp har all makt, och folket kan inte byta ledare. Regimen förtrycker dem som tänker annorlunda. Tidningarna får inte skriva fritt, och den som säger emot kan straffas. Regimen använder ofta våld mot sitt eget folk.',
 'Demokrati är inte så gammal i många länder. I Sverige röstade kvinnor i ett val i hela landet för första gången 1921. I Japan fick kvinnor rösta för första gången 1946, efter andra världskriget.',
 'Kan en demokrati bli en diktatur? Det kan hända om makthavarna tar bort de fria valen eller stoppar oppositionen. Därför är det viktigt att alla i landet bryr sig om demokratin.'],
 [ch('q1', 'detail', 'Vem har makten i en demokrati?', ['Folket', 'En diktator', 'Kungen', 'Bara de rika'],
     'I en demokrati har folket makten.', '{民主主義|みんしゅしゅぎ}では{国民|こくみん}が{権力|けんりょく}を{持|も}っています。'),
  tf('q2', 'detail', 'I Sverige röstade kvinnor i ett val i hela landet för första gången 1946.', False,
     'I Sverige röstade kvinnor i ett val i hela landet för första gången 1921.', 'スウェーデンで{女性|じょせい}が{初|はじ}めて{国|くに}{全体|ぜんたい}の{選挙|せんきょ}で{投票|とうひょう}したのは1921{年|ねん}です。1946{年|ねん}は{日本|にほん}です。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Ett land där en person har all makt och folket inte kan byta ledare är en …”', ['diktatur', 'demokrati', 'opposition', 'makthavare'],
     'En diktator eller en liten grupp har all makt, och folket kan inte byta ledare.', '{一人|ひとり}の{独裁者|どくさいしゃ}か{小|ちい}さなグループがすべての{権力|けんりょく}を{持|も}ち、{国民|こくみん}が{指導者|しどうしゃ}を{替|か}えられない{国|くに}は「diktatur（{独裁国家|どくさいこっか}）」です。'),
  ch('q4', 'detail', 'Vad kan hända med den som säger emot regimen i en diktatur?', ['Den kan straffas', 'Den får mer makt', 'Den blir ledare', 'Ingenting händer'],
     'Tidningarna får inte skriva fritt, och den som säger emot kan straffas.', '{反対|はんたい}する{人|ひと}は{罰|ばっ}せられることがあります。'),
  tf('q5', 'inference', 'En demokrati kan bli en diktatur om de fria valen tas bort.', True,
     'Det kan hända om makthavarna tar bort de fria valen eller stoppar oppositionen.', '{権力者|けんりょくしゃ}が{自由選挙|じゆうせんきょ}をなくしたり、{野党|やとう}を{止|と}めたりすると、そうなることがあります。')])
conv = ('Ni pratar om skillnaden mellan demokrati och diktatur.',
 ['Vad är det viktigaste i en demokrati, tycker du?', 'Varför är fria val så viktiga?',
  'Varför vill en regim inte att tidningarna skriver fritt?', 'Vad kan vanliga människor göra för att skydda demokratin?'])
gk(2, 'demokrati-och-diktatur', 'Demokrati och diktatur', '{民主主義|みんしゅしゅぎ}と{独裁|どくさい}',
   'Lär dig förklara skillnaden mellan demokrati och diktatur: vem som har makten, hur folket väljer sina ledare och vad som händer när friheten tas bort.',
   '{民主主義|みんしゅしゅぎ}と{独裁|どくさい}の{違|ちが}い、つまりだれが{権力|けんりょく}を{持|も}つのか、{国民|こくみん}がどのように{指導者|しどうしゃ}を{選|えら}ぶのか、{自由|じゆう}がなくなると{何|なに}が{起|お}こるのかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['politik', 'demokrati'],
   factSources=[('All offentlig makt i Sverige utgår från folket.', 'Regeringsformen 1 kap. 1 § (riksdagen.se)', 'årligen'),
                ('Kvinnor röstade för första gången i ett riksdagsval 1921.', 'Riksdagen, ”Kvinnor får rösta” (riksdagen.se)', 'aldrig'),
                ('I Japan röstade kvinnor för första gången i ett allmänt val i april 1946.', 'Japans inrikesministerium (soumu.go.jp)', 'aldrig')])
