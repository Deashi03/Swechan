import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.akademisk.2', examples=[
 {'sv': 'Frågan är rent akademisk, eftersom det redan är bestämt.', 'ja': 'もう{決|き}まっていることなので、その{問|と}いは{純粋|じゅんすい}に{理論上|りろんじょう}のものです。'},
 {'sv': 'Diskussionen blev lite för akademisk för de flesta.', 'ja': 'その{議論|ぎろん}は、ほとんどの{人|ひと}にとって{少|すこ}し{理屈|りくつ}っぽすぎました。'}])
fix('s.dekan.1',
 defSv='Den person som är chef för en fakultet på ett universitet.',
 examples=[{'sv': 'Dekanen sa välkommen till de nya studenterna.', 'ja': '{学部長|がくぶちょう}が{新入生|しんにゅうせい}に「ようこそ」と{言|い}いました。'},
           {'sv': 'Hon valdes till dekan för den juridiska fakulteten.', 'ja': '{彼女|かのじょ}は{法学部|ほうがくぶ}の{学部長|がくぶちょう}に{選|えら}ばれました。'}],
 explanation={'sv': 'En dekan är chef för en fakultet. Dekanen är oftast en professor som har fått uppdraget under några år. Rektor är chef för hela universitetet, dekanen för en fakultet och en prefekt för en institution.',
              'ja': '「dekan」は{学部|がくぶ}の{長|ちょう}です。たいていは{教授|きょうじゅ}が{数年間|すうねんかん}その{役目|やくめ}を{務|つと}めます。{大学全体|だいがくぜんたい}の{長|ちょう}は{学長|がくちょう}（rektor）、{学部|がくぶ}の{長|ちょう}が「dekan」、{学科|がっか}の{長|ちょう}が「prefekt」です。'})
fix('s.akademisk.1', explanation={
 'sv': 'Akademisk används om det som hör till universitetet: en akademisk utbildning, ett akademiskt språk eller en akademisk tradition. Den akademiska kvarten betyder att en lektion som ska börja klockan tio i stället börjar kvart över tio.',
 'ja': '「akademisk」は、{大学|だいがく}に{関係|かんけい}することに{使|つか}います。「{大学教育|だいがくきょういく}」「{学術的|がくじゅつてき}な{言葉|ことば}」「{大学|だいがく}の{伝統|でんとう}」などです。「akademisk kvart（アカデミック・クォーター）」とは、10{時|じ}に{始|はじ}まるはずの{授業|じゅぎょう}が、{実際|じっさい}には10{時|じ}15{分|ふん}に{始|はじ}まることです。'})
fix('s.universitetsbibliotek.1',
 defSv='Ett stort hus eller rum med böcker som hör till ett universitet. Där kan man låna böcker och studera.',
 defJa='{大学|だいがく}の{大|おお}きな{図書館|としょかん}。{本|ほん}を{借|か}りたり、{勉強|べんきょう}したりできる。')
fix('s.studentkår.1', explanation={
 'sv': 'Varje svensk högskola har en eller flera studentkårer. Studentkåren hjälper studenter som har problem med en kurs och talar för studenterna när universitetet bestämmer saker. Sedan 2010 måste man inte vara medlem, men många är det ändå, till exempel för att få lägre priser.',
 'ja': 'スウェーデンの{大学|だいがく}には、それぞれ{一|ひと}つ{以上|いじょう}の{学生自治会|がくせいじちかい}があります。{授業|じゅぎょう}で{問題|もんだい}がある{学生|がくせい}を{助|たす}け、{大学|だいがく}が{物事|ものごと}を{決|き}めるときに{学生|がくせい}の{意見|いけん}を{伝|つた}えます。2010{年|ねん}からは{入会|にゅうかい}は{義務|ぎむ}ではありませんが、{割引|わりびき}などのために{会員|かいいん}になる{人|ひと}も{多|おお}いです。'})
fix('s.termin.1',
 defSv='En av de två delar som ett år i skolan är delat i: hösttermin och vårtermin.',
 defJa='{学校|がっこう}の{一年|いちねん}を{二|ふた}つに{分|わ}けたうちの{一|ひと}つ。{秋学期|あきがっき}と{春学期|はるがっき}がある。',
 examples=[{'sv': 'Höstterminen slutar lite före jul.', 'ja': '{秋学期|あきがっき}はクリスマスの{少|すこ}し{前|まえ}に{終|お}わります。'}],
 explanation={'sv': 'Höstterminen går från augusti till lite före jul, och vårterminen från januari till juni. På universitetet använder man också ordet termin om ett halvt år då man studerar.',
              'ja': '{秋学期|あきがっき}は8{月|がつ}からクリスマスの{少|すこ}し{前|まえ}まで、{春学期|はるがっき}は1{月|がつ}から6{月|がつ}までです。{大学|だいがく}でも、{勉強|べんきょう}する{半年|はんとし}の{期間|きかん}を「termin」と{言|い}います。'})
fix('s.utbildningsprogram.1',
 defSv='Många kurser som hör ihop och som man läser i flera år, ofta för att få ett visst yrke.',
 defJa='{何年|なんねん}もかけて{学|まな}ぶ、まとまったいくつもの{科目|かもく}。{特定|とくてい}の{職業|しょくぎょう}につながることが{多|おお}い。',
 usageNote={'sv': 'I vardagen säger man oftast bara den sista delen av ordet, alltså utan ”utbildnings-”.',
            'ja': 'ふだんは「utbildnings-」を{省|はぶ}いて、{後|うし}ろの{部分|ぶぶん}（program）だけを{言|い}うのがふつうです。'},
 explanation={'sv': 'På ett utbildningsprogram är kurserna bestämda från början, och man läser dem i en viss ordning. Utbildningsprogrammet ger ofta ett visst yrke, till exempel sjuksköterska eller lärare.',
              'ja': '{課程|かてい}では{最初|さいしょ}から{科目|かもく}が{決|き}まっていて、{決|き}まった{順番|じゅんばん}で{学|まな}びます。{看護師|かんごし}や{教師|きょうし}など、{特定|とくてい}の{職業|しょくぎょう}につながることが{多|おお}いです。'})
fix('s.fristående-kurs.1',
 examples=[{'sv': 'Han läser en fristående kurs i japanska på kvällarna.', 'ja': '{彼|かれ}は{夜|よる}に{日本語|にほんご}の{単独|たんどく}の{科目|かもく}を{受講|じゅこう}しています。'},
           {'sv': 'Hon har läst fristående kurser i tre ämnen och vill nu läsa ett fjärde.', 'ja': '{彼女|かのじょ}は3{教科|きょうか}の{単科|たんか}コースを{学|まな}び、{今|いま}は4つ{目|め}を{学|まな}びたいと{思|おも}っています。'}],
 explanation={'sv': 'I Sverige kan man söka till ett helt utbildningsprogram eller till fristående kurser. En fristående kurs är bra om man vill lära sig ett ämne utan att börja en lång utbildning, till exempel om man jobbar. Man kan också lägga ihop flera fristående kurser till en hel utbildning.',
              'ja': 'スウェーデンでは、{課程|かてい}{全体|ぜんたい}に{出願|しゅつがん}することも、{単独|たんどく}の{科目|かもく}に{出願|しゅつがん}することもできます。「fristående kurs」は、{働|はたら}いている{人|ひと}など、{長|なが}い{課程|かてい}を{始|はじ}めずにある{分野|ぶんや}を{学|まな}びたいときに{便利|べんり}です。いくつかの{単独|たんどく}の{科目|かもく}を{組|く}み{合|あ}わせて、{一|ひと}つのまとまった{教育|きょういく}にすることもできます。'})
reading = ('Den första terminen', [
 'När Ali börjar på universitetet i Uppsala samlas alla nya studenter i aulan. Aulan är ett stort rum för fester och viktiga möten. Där säger dekanen välkommen till alla. En dekan är chef för en fakultet, och hon berättar kort om vad det betyder att få en akademisk utbildning.',
 'Ali går ett utbildningsprogram i ekonomi. Det betyder att kurserna är bestämda från början och att han läser dem i en viss ordning i tre år. Hans vän Sara har i stället valt fristående kurser. Hon läser en kurs i taget och bestämmer själv vad hon ska läsa nästa termin.',
 'Ett år på universitetet har två terminer. Höstterminen börjar i augusti eller september, och vårterminen börjar i januari. Mellan terminerna är det ledigt i jul och på sommaren.',
 'Efter mötet visar några äldre studenter universitetsbiblioteket. Där kan man låna böcker till kurserna och sitta och läsa i lugn och ro. Sedan träffar de nya studenterna studentkåren. Den talar för studenterna när universitetet bestämmer saker, och den kan hjälpa till om man har problem med en kurs.',
 'I Uppsala och Lund finns också nationer. En nation är en gammal förening för studenter, med eget hus, fester och billig mat. På kvällen äter Ali middag på sin nation och träffar nya vänner. – Studentlivet har redan börjat, säger han.'],
 [ch('q1', 'detail', 'Vem säger välkommen till de nya studenterna i aulan?', ['Dekanen', 'Sara', 'Studentkåren', 'En nation'],
     'Där säger dekanen välkommen till alla.', '{講堂|こうどう}では{学部長|がくぶちょう}が{新入生|しんにゅうせい}を{歓迎|かんげい}します。'),
  tf('q2', 'detail', 'Ali läser fristående kurser.', False,
     'Ali går ett utbildningsprogram i ekonomi.', 'アリは{経済|けいざい}の{課程|かてい}に{通|かよ}っています。{単独|たんどく}の{科目|かもく}を{取|と}っているのはサラです。'),
  tf('q3', 'inference', 'Sara kan läsa ett nytt ämne nästa termin.', True,
     'Hon läser en kurs i taget och bestämmer själv vad hon ska läsa nästa termin.',
     'サラは{次|つぎ}の{学期|がっき}に{何|なに}を{学|まな}ぶかを{自分|じぶん}で{決|き}めるので、{新|あたら}しい{科目|かもく}を{選|えら}ぶこともできます。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Jag lånar böckerna till kursen på …”', ['universitetsbiblioteket', 'aulan', 'nationen', 'terminen'],
     'Där kan man låna böcker till kurserna och sitta och läsa i lugn och ro.', '{本|ほん}を{借|か}りる{場所|ばしょ}は{大学図書館|だいがくとしょかん}です。'),
  ch('q5', 'usage', 'Vad betyder ”nation” i Uppsala och Lund?', ['En förening för studenter', 'Ett land', 'En fakultet', 'En sorts kurs'],
     'En nation är en gammal förening för studenter, med eget hus, fester och billig mat.',
     'ウプサラとルンドの「nation」は、{学生|がくせい}のための{古|ふる}い{団体|だんたい}です。')])
conv = ('Ni pratar om hur det är att börja på universitetet.',
 ['Vill du hellre gå ett utbildningsprogram eller läsa fristående kurser? Varför?', 'Hur var din första dag på en ny skola?',
  'Finns det något som liknar en nation eller en studentkår i Japan?', 'Vad tycker du är det bästa med studentlivet?'])
gk(13, 'att-borja-pa-universitetet', 'Att börja på universitetet', '{大学|だいがく}に{入|はい}る',
   'Lär dig om de första veckorna på ett svenskt universitet: hur året är delat, vilka sätt att studera som finns och var studenterna träffas.',
   'スウェーデンの{大学|だいがく}での{最初|さいしょ}の{数週間|すうしゅうかん}について{学|まな}びます。{一年|いちねん}がどのように{分|わ}かれているか、どんな{学|まな}び{方|かた}があるか、{学生|がくせい}がどこで{集|あつ}まるかがわかります。',
   'B1', reading, conv, tags=['utbildning', 'universitet'])
