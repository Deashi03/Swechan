import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import add_sense, set_label, set_sense
TAGS[:]=['studier','forskning']
# Princip: i en modul om teorier och modeller är det betydelse 2 (hur något fungerar) som lärs ut, inte 1 (en regel man själv följer)
set_sense('s.princip.2',defSv='En regel som visar hur något fungerar, till exempel en maskin.',
 defJa='たとえば{機械|きかい}などが、どのように{働|はたら}くかを{示|しめ}すきまり。',
 examples=[{'sv':'Alla kylskåp fungerar enligt samma princip.','ja':'どの{冷蔵庫|れいぞうこ}も{同|おな}じ{原理|げんり}で{動|うご}いています。'},{'sv':'Modellen bygger på en enkel princip.','ja':'そのモデルは{単純|たんじゅん}な{原理|げんり}に{基|もと}づいています。'}],
 collocations=['enligt samma princip','bygga på en princip','i princip'],
 explanation={'sv':'En princip i den här betydelsen är en regel för hur något fungerar, inte en regel för hur man själv vill leva. Man säger att något fungerar enligt en princip eller bygger på en princip. Uttrycket i princip betyder nästan alltid eller i stort sett.','ja':'この{意味|いみ}の「princip」は、{物事|ものごと}がどう{働|はたら}くかのきまりで、{自分|じぶん}がどう{生|い}きたいかというきまりではありません。「fungera enligt en princip（ある{原理|げんり}で{動|うご}く）」「bygga på en princip（ある{原理|げんり}に{基|もと}づく）」と{言|い}います。「i princip」は「ほとんど、だいたい」という{意味|いみ}の{表現|ひょうげん}です。'})
set_sense('s.vetenskaplig.1',explanation={'sv':'Man talar till exempel om vetenskapliga artiklar eller vetenskapligt stöd för en idé. Om något är vetenskapligt visat har forskare visat det med sin forskning.','ja':'たとえば vetenskapliga artiklar（{学術論文|がくじゅつろんぶん}）や vetenskapligt stöd（{科学的|かがくてき}な{根拠|こんきょ}）のように{使|つか}います。vetenskapligt visat は、{研究者|けんきゅうしゃ}が{研究|けんきゅう}によって{示|しめ}したという{意味|いみ}です。'})
set_sense('s.teori.1',explanation={'sv':'En teori bygger ofta på mycket forskning och kan testas på nytt. Man säger att någon har en teori om något och att en teori stämmer eller inte stämmer.','ja':'teori は{多|おお}くの{研究|けんきゅう}にもとづいていることが{多|おお}く、{新|あら}たに{確|たし}かめることができます。「{誰|だれ}かが{何|なに}かについて teori を{持|も}っている」「teori が{正|ただ}しい・{正|ただ}しくない」のように{言|い}います。'})
set_sense('s.teoretisk.1',defSv='Som gäller att läsa, tänka och förstå, inte att göra saker med händerna.')
set_sense('s.verklighet.1',explanation={'sv':'Verklighet är det som finns på riktigt. Motsatsen är en dröm eller något man bara tänker sig. Man säger att en dröm blir verklighet när den händer på riktigt.','ja':'「verklighet」は、{本当|ほんとう}に{存在|そんざい}するもののことです。{反対|はんたい}は{夢|ゆめ}や、{頭|あたま}の{中|なか}で{考|かんが}えただけのものです。{夢|ゆめ}が{本当|ほんとう}になるとき、「drömmen blir verklighet（{夢|ゆめ}が{現実|げんじつ}になる）」と{言|い}います。'})
set_sense('s.modell.4',defSv='En enkel bild av hur något fungerar i verkligheten, som man använder för att förstå eller räkna.')
set_sense('s.modell.3',defSv='En person som visar kläder, eller som någon målar eller tar bilder av.')
set_sense('s.modell.5',defSv='Det som en dator har lärt sig av många exempel, och som kan ge svar på nya frågor.',defJa='コンピューターがたくさんの{例|れい}から{学|まな}んだもので、{新|あたら}しい{問|と}いに{答|こた}えを{出|だ}せるもの（AIモデル）。')
set_sense('s.hypotes.1',explanation={'sv':'En hypotes är en idé som bygger på en teori eller på tidigare forskning. Forskaren testar sedan om hypotesen stämmer. Resultatet kan visa att hypotesen stämmer, eller att den inte gör det. Man säger att man ställer upp en hypotes.','ja':'「hypotes」は、{理論|りろん}やこれまでの{研究|けんきゅう}にもとづいた{推測|すいそく}です。{研究者|けんきゅうしゃ}は、その{仮説|かせつ}が{正|ただ}しいかどうかを{確|たし}かめます。{結果|けっか}は、{仮説|かせつ}が{正|ただ}しいことを{示|しめ}すことも、{正|ただ}しくないことを{示|しめ}すこともあります。「ställa upp en hypotes（{仮説|かせつ}を{立|た}てる）」と{言|い}います。'})
set_sense('s.modell.4',examples=[{'sv':'Forskarna använder en modell för att förstå klimatet.','ja':'{研究者|けんきゅうしゃ}たちは{気候|きこう}を{理解|りかい}するためにモデルを{使|つか}います。'},{'sv':'Modellen visar hur vatten går runt mellan hav och moln.','ja':'そのモデルは、{水|みず}が{海|うみ}と{雲|くも}の{間|あいだ}をどう{巡|めぐ}るかを{示|しめ}しています。'}],
 explanation={'sv':'En modell visar bara det viktigaste, så att man lättare kan förstå något. Forskare använder modeller av till exempel vädret eller ekonomin. En modell är aldrig samma sak som verkligheten.','ja':'モデルは、{物事|ものごと}を{理解|りかい}しやすくするために、いちばん{大切|たいせつ}なことだけを{示|しめ}します。{研究者|けんきゅうしゃ}は、たとえば{天気|てんき}や{経済|けいざい}のモデルを{使|つか}います。モデルは{決|けっ}して{現実|げんじつ}そのものではありません。'})
set_sense('s.förutsättning.1',examples=[{'sv':'Lugn är en förutsättning för att kunna koncentrera sig.','ja':'{静|しず}かさは、{集中|しゅうちゅう}するための{前提条件|ぜんていじょうけん}です。'},{'sv':'En förutsättning för att få studera här är att man kan svenska.','ja':'ここで{学|まな}ぶための{前提条件|ぜんていじょうけん}は、スウェーデン{語|ご}ができることです。'}],
 explanation={'sv':'En förutsättning är något som måste finnas först, annars går det inte. Man säger att något är en förutsättning för något annat. Ordet är vanligt i texter om forskning och planer.','ja':'「förutsättning」は、まず{先|さき}になければならないもので、それがないとうまくいきません。「en förutsättning för（〜の{前提条件|ぜんていじょうけん}）」と{言|い}います。{研究|けんきゅう}や{計画|けいかく}についての{文章|ぶんしょう}でよく{使|つか}われます。'})
E=[
n('forskning','en forskningen - -','B1',
 s('{研究|けんきゅう}','Arbete där man noga försöker få ny kunskap om något, till exempel vid ett universitet.','{大学|だいがく}などで、{何|なに}かについて{新|あたら}しい{知識|ちしき}を{得|え}ようと、ていねいに{行|おこな}う{仕事|しごと}。','Hon arbetar med forskning om klimatet.','{彼女|かのじょ}は{気候|きこう}についての{研究|けんきゅう}をしています。',
   expl=('Forskning är det arbete som forskare gör för att ta reda på nya saker. Man talar om forskning om något, och man säger att forskningen visar något. Ordet har ingen plural.','「forskning」は、{研究者|けんきゅうしゃ}が{新|あたら}しいことを{明|あき}らかにするためにする{仕事|しごと}です。「forskning om något（〜についての{研究|けんきゅう}）」「forskningen visar（{研究|けんきゅう}が{示|しめ}している）」のように{使|つか}います。{複数形|ふくすうけい}はありません。'),
   ex2=('Forskningen visar att det är viktigt att sova bra.','{研究|けんきゅう}によると、よく{眠|ねむ}ることは{大切|たいせつ}です。')),
 inv=('SO',1)),
n('förhållningssätt','ett förhållningssättet förhållningssätt förhållningssätten','B2',
 s('（{物事|ものごと}に{対|たい}する）{態度|たいど}、{向|む}き{合|あ}い{方|かた}','Det sätt som man tänker om och möter något på.','{何|なに}かについての{考|かんが}え{方|かた}や、それに{向|む}き{合|あ}うやり{方|かた}。','Forskare måste ha ett öppet förhållningssätt till nya resultat.','{研究者|けんきゅうしゃ}は、{新|あたら}しい{結果|けっか}に{対|たい}して{開|ひら}かれた{態度|たいど}を{持|も}たなければなりません。',
   coll=['ett kritiskt förhållningssätt','ett nytt förhållningssätt till','ett öppet förhållningssätt'],
   expl=('Ett förhållningssätt är hur man tänker om och möter något, till exempel en text, ett problem eller andra människor. På universitetet vill man att studenter ska ha ett förhållningssätt där de inte tror direkt på allt de läser. Ordet är formellt och vanligt i skolans och universitetens texter. Ett perspektiv är hur man ser på något, men ett förhållningssätt säger också hur man gör.','「förhållningssätt」は、{文章|ぶんしょう}や{問題|もんだい}、ほかの{人|ひと}などについての{考|かんが}え{方|かた}と{向|む}き{合|あ}い{方|かた}です。{大学|だいがく}では、{読|よ}んだことを{何|なん}でもすぐには{信|しん}じない{態度|たいど}を{学生|がくせい}に{求|もと}めます。かたい{言葉|ことば}で、{学校|がっこう}や{大学|だいがく}の{文章|ぶんしょう}によく{出|で}てきます。「perspektiv」は{物事|ものごと}の{見方|みかた}ですが、「förhållningssätt」はどう{行動|こうどう}するかも{含|ふく}みます。'),
   ex2=('Hon har ett lugnt förhållningssätt till problem.','{彼女|かのじょ}は{問題|もんだい}に{落|お}ち{着|つ}いて{向|む}き{合|あ}います。')),
 inv='SO'),
]
order=['forskning','s.vetenskaplig.1','s.teori.1','s.teoretisk.1','s.verklighet.1','s.modell.4','s.princip.2','s.hypotes.1','s.förutsättning.1','förhållningssätt']
passive=set()
def sid(k):
    k,_,n=k.partition('@'); return k if k.startswith('s.') else 's.'+k.replace(' ','-')+'.'+(n or '1')
words=[sid(k)+('*' if k in passive else '') for k in order]
reading=('Teori och verklighet',[
 'I dag talar Karin om vetenskaplig forskning. – En teori är en förklaring till varför något händer, säger hon. En bra teori bygger på många år av forskning.',
 'Sedan visar hon en enkel modell av hur vatten går runt mellan hav, moln och regn. – En modell är aldrig samma sak som verkligheten, säger Karin. Den visar bara det viktigaste, så att vi kan förstå principen.',
 '– När forskare vill veta mer, ställer de upp en hypotes, alltså en idé som de kan testa. En förutsättning för att testa den är att man kan mäta det man vill veta.',
 'Kenji tycker att kursen är mycket teoretisk. – Jag vill också göra saker med händerna, säger han. Karin förstår honom, men hon säger att teorin hjälper oss att förstå det vi ser.',
 '– Det viktigaste är ert förhållningssätt till det ni läser, säger hon till sist. Tro inte direkt på allt. Fråga alltid: vad bygger det här på?'],
 [ch('q1','detail','Vad är en teori, enligt Karin?',['En förklaring till varför något händer','En bild av ett hav','En fråga utan svar','En regel för hur man skriver'],'En teori är en förklaring till varför något händer, säger hon.','{何|なに}かが{起|お}こる{理由|りゆう}の{説明|せつめい}です。'),
  ch('q2','detail','Vad visar Karins modell?',['Hur vatten går runt mellan hav, moln och regn','Hur man bygger ett hus','Hur många studenter som cyklar','Hur ett kylskåp fungerar'],'Sedan visar hon en enkel modell av hur vatten går runt mellan hav, moln och regn.','{水|みず}が{海|うみ}、{雲|くも}、{雨|あめ}の{間|あいだ}をどう{巡|めぐ}るかです。'),
  ch('q3','usage','Vad är en förutsättning för att testa en hypotes?',['Att man kan mäta det man vill veta','Att man har en modell','Att Karin håller med','Att kursen är teoretisk'],'En förutsättning för att testa den är att man kan mäta det man vill veta.','{知|し}りたいことを{測|はか}れることが{前提条件|ぜんていじょうけん}です。'),
  tf('q4','inference','Kenji vill bara läsa och tänka i kursen.',False,'Jag vill också göra saker med händerna, säger han.','ケンジは{手|て}を{使|つか}って{何|なに}かをすることもしたいと{思|おも}っています。'),
  tf('q5','usage','Karin vill att studenterna ska tro direkt på allt de läser.',False,'Tro inte direkt på allt.','{読|よ}んだことを{何|なん}でもすぐに{信|しん}じてはいけないと{言|い}っています。')])
conv=('Ni pratar om forskning, teorier och verklighet.',
 ['Vilken forskning tycker du är viktigast i dag?','Är du mer teoretisk eller praktisk när du lär dig något nytt?','Ge ett exempel på en modell som du har använt i skolan.','Hur visar man ett kritiskt förhållningssätt när man läser nyheter?'])
module('teorier-och-modeller','SWC-KUL-07-01-07','{理論|りろん}とモデル',
 'Hur man talar om forskning: vad en teori, en modell och en hypotes är, hur de förhåller sig till verkligheten och varför man läser med ett kritiskt öga.',
 '{研究|けんきゅう}について{話|はな}す{方法|ほうほう}を{学|まな}びます：{理論|りろん}、モデル、{仮説|かせつ}とは{何|なに}か、それらが{現実|げんじつ}とどう{関係|かんけい}するか、そしてなぜ{批判的|ひはんてき}な{目|め}で{読|よ}むのか。',
 'B1',[prev('m.forklara-och-tolka')],words,reading,conv,E,4874)
