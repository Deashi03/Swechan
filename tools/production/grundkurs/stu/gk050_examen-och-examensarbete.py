import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.yrkesexamen.1',
 examples=[{'sv': 'Läkarexamen är en yrkesexamen.', 'ja': '{医師|いし}の{学位|がくい}は、{職業資格|しょくぎょうしかく}につながる{学位|がくい}です。'},
           {'sv': 'Efter sin yrkesexamen fick hon jobb som sjuksköterska.', 'ja': '{職業|しょくぎょう}の{学位|がくい}を{取|と}ったあと、{彼女|かのじょ}は{看護師|かんごし}として{就職|しゅうしょく}しました。'}],
 explanation={'sv': 'I Sverige finns två sorters examen: dels vanliga examina på grundnivå och avancerad nivå, dels yrkesexamina. En yrkesexamen visar att man har lärt sig ett visst yrke. För vissa yrken, som läkare, behöver man dessutom ett papper från en myndighet som visar att man får arbeta i yrket.',
              'ja': 'スウェーデンには2{種類|しゅるい}の{学位|がくい}があります。{学士|がくし}レベルや{修士|しゅうし}レベルの{一般|いっぱん}の{学位|がくい}と、「yrkesexamen」です。「yrkesexamen」は、ある{職業|しょくぎょう}を{身|み}につけたことを{示|しめ}します。{医師|いし}のような{職業|しょくぎょう}では、さらに、その{職業|しょくぎょう}で{働|はたら}いてよいことを{示|しめ}す{国|くに}の{機関|きかん}からの{免許|めんきょ}も{必要|ひつよう}です。'})
fix('s.utexaminerad.1',
 examples=[{'sv': 'Hon blev utexaminerad som läkare i juni.', 'ja': '{彼女|かのじょ}は6{月|がつ}に{医師|いし}として{学位|がくい}を{取|と}りました。'},
           {'sv': 'Varje år blir tusentals lärare utexaminerade.', 'ja': '{毎年|まいとし}、{何千人|なんぜんにん}もの{教師|きょうし}が{学位|がくい}を{取|と}って{卒業|そつぎょう}します。'}],
 explanation={'sv': 'Utexaminerad är ett lite formellt ord för att man har tagit examen. Man säger att någon blir utexaminerad eller är utexaminerad från en skola eller ett universitet, ofta med yrket efter: utexaminerad sjuksköterska.',
              'ja': '「utexaminerad」は{学位|がくい}を{取|と}ったことを{表|あらわ}す、{少|すこ}しかたい{言葉|ことば}です。「bli utexaminerad」「vara utexaminerad」のように{使|つか}い、よく{職業名|しょくぎょうめい}をつけて「utexaminerad sjuksköterska（{資格|しかく}を{取|と}った{看護師|かんごし}）」と{言|い}います。'})
fix('s.examensbevis.1',
 examples=[{'sv': 'Albin fick sitt examensbevis i aulan.', 'ja': 'アルビンは{講堂|こうどう}で{卒業証書|そつぎょうしょうしょ}を{受|う}け{取|と}りました。'},
           {'sv': 'Du måste visa ditt examensbevis när du söker jobbet.', 'ja': 'その{仕事|しごと}に{応募|おうぼ}するときは、{卒業証書|そつぎょうしょうしょ}を{見|み}せなければなりません。'}])
fix('s.examensarbete.1', usageNote={
 'sv': 'I vardagen säger många exjobb, särskilt på utbildningar i teknik, och i kursplaner heter det självständigt arbete.',
 'ja': 'ふだんは、{特|とく}に{工学系|こうがくけい}の{課程|かてい}で「exjobb」とよく{言|い}います。{科目|かもく}の{計画書|けいかくしょ}では「självständigt arbete」と{呼|よ}ばれます。'})
fix('s.exjobb.1', usageNote={
 'sv': 'Ordet är vanligast på utbildningar i teknik, där man ofta gör sitt exjobb tillsammans med ett företag.',
 'ja': 'この{言葉|ことば}は{工学系|こうがくけい}の{課程|かてい}でいちばんよく{使|つか}われます。そこでは{企業|きぎょう}と{一緒|いっしょ}に{卒業研究|そつぎょうけんきゅう}をすることがよくあります。'})
reading = ('Det sista stora arbetet', [
 'I slutet av en utbildning på universitetet gör man ett examensarbete. Det är ett stort arbete, oftast en uppsats, och man måste göra det för att få sin examen. I lagar och i planer för kurserna kallas det självständigt arbete. Namnet visar att studenten själv ska planera och göra arbetet.',
 'Studenterna säger oftare exjobb, särskilt på utbildningar i teknik. Där gör man ofta sitt exjobb tillsammans med ett företag. På andra utbildningar säger man oftast bara uppsats.',
 'Den som läser till en kandidatexamen i tre år skriver en kandidatuppsats den sista terminen. Man väljer en fråga, läser vad andra har skrivit och tar sedan själv reda på något nytt. Ofta skriver två studenter uppsatsen tillsammans.',
 'Det finns också utbildningar som leder till ett visst yrke. De ger en yrkesexamen, till exempel som lärare, läkare eller sjuksköterska. Utbildningen till sjuksköterska är treårig, och även där skriver studenterna ett examensarbete.',
 'När allt är klart blir man utexaminerad och får ett examensbevis. Det är ett papper som visar vilken examen man har och vilka kurser som ingår. Vissa vill sedan börja arbeta, och andra vill studera vidare på en högre nivå.'],
 [ch('q1', 'detail', 'Vad kallas examensarbetet i lagar och i planer för kurserna?', ['Självständigt arbete', 'Exjobb', 'Examensbevis', 'Yrkesexamen'],
     'I lagar och i planer för kurserna kallas det självständigt arbete.', '{法律|ほうりつ}や{科目|かもく}の{計画書|けいかくしょ}では「självständigt arbete」と{呼|よ}ばれます。'),
  tf('q2', 'usage', 'Ordet exjobb är mer formellt än examensarbete.', False,
     'Studenterna säger oftare exjobb, särskilt på utbildningar i teknik.',
     '「exjobb」は{学生|がくせい}がふだん{使|つか}うくだけた{言葉|ことば}です。'),
  tf('q3', 'detail', 'En kandidatuppsats skriver man alltid ensam.', False,
     'Ofta skriver två studenter uppsatsen tillsammans.', '2{人|ふたり}の{学生|がくせい}が{一緒|いっしょ}に{書|か}くことがよくあります。'),
  tf('q4', 'inference', 'Utbildningen till sjuksköterska tar lika lång tid som en kandidatexamen.', True,
     'Utbildningen till sjuksköterska är treårig, och även där skriver studenterna ett examensarbete.',
     '{学士号|がくしごう}は3{年|ねん}、{看護師|かんごし}の{課程|かてい}も3{年|ねん}なので、{同|おな}じ{長|なが}さです。'),
  ch('q5', 'usage', 'Vilket ord passar? ”Hon har tagit examen, så nu är hon …”', ['utexaminerad', 'treårig', 'underkänd', 'muntlig'],
     'När allt är klart blir man utexaminerad och får ett examensbevis.', '{学位|がくい}を{取|と}った{人|ひと}は「utexaminerad」です。')])
conv = ('Ni pratar om examensarbeten och om vad man gör efter examen.',
 ['Vad skulle du vilja skriva en uppsats om?', 'Skriver man ett examensarbete på universitetet i Japan också? Hur ser det ut?',
  'Vill du hellre skriva ensam eller tillsammans med en annan student? Varför?', 'Vill du börja arbeta eller studera vidare efter din examen?'])
gk(50, 'examen-och-examensarbete', 'Examen och examensarbete', '{学位|がくい}と{卒業論文|そつぎょうろんぶん}',
   'Lär dig vad ett examensarbete är och vad det kallas i olika sammanhang, vilka sorters examen som finns och vad som händer när utbildningen är klar.',
   '{卒業論文|そつぎょうろんぶん}とは{何|なに}か、{場面|ばめん}によってどう{呼|よ}ばれるか、どんな{種類|しゅるい}の{学位|がくい}があるか、そして{教育|きょういく}を{終|お}えたときに{何|なに}があるかを{学|まな}びます。',
   'B2', reading, conv, tags=['utbildning', 'universitet', 'examen'])
