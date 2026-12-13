import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.i-så-fall.1', examples=[{'sv': '– Tåget går inte i dag. – I så fall tar vi bussen.', 'ja': '「{今日|きょう}は{電車|でんしゃ}が{走|はし}らないよ。」「その{場合|ばあい}はバスで{行|い}こう。」'}])
fix('s.sann.1', explanation={'sv': 'Något som är sant stämmer med verkligheten. I koden är sant ett av de två svar som ett villkor kan ha.',
                             'ja': '「sann」は、{現実|げんじつ}と{合|あ}っていることです。コードでは、{条件|じょうけん}が{持|も}つ{二|ふた}つの{答|こた}えのうちの{一|ひと}つです。'})
fix('s.falsk.1',
    examples=[{'sv': 'Det han sa visade sig vara falskt.', 'ja': '{彼|かれ}が{言|い}ったことは{誤|あやま}りだとわかりました。'},
              {'sv': 'Villkoret 2 > 7 är falskt.', 'ja': '「2 > 7」という{条件|じょうけん}は{偽|ぎ}です。'}],
    explanation={'sv': 'Falsk betyder att något inte är sant. I koden har ett villkor alltid ett av två svar: sant eller falskt.',
                 'ja': '「falsk」は、{本当|ほんとう}ではないという{意味|いみ}です。コードでは、{条件|じょうけん}の{答|こた}えはいつも「{真|しん}（sant）」か「{偽|ぎ}（falskt）」のどちらかです。'})
fix('s.falsk.2', defSv='Som är gjord för att se riktig ut, men inte är det.',
    examples=[{'sv': 'Polisen hittade falska pengar.', 'ja': '{警察|けいさつ}は{偽|にせ}のお{金|かね}を{見|み}つけました。'}])
fix('s.kontrollera.1', examples=[{'sv': 'Kontrollera att lampan fungerar.', 'ja': 'ライトがちゃんとつくか{確認|かくにん}しなさい。'}])
fix('s.sanningsvärde.1', defSv='Om en mening som säger något om världen är sann eller falsk.',
    defJa='{世界|せかい}について{何|なに}かを{述|の}べる{文|ぶん}が、{真|しん}か{偽|ぎ}か、ということ。',
    examples=[{'sv': 'Varje mening som säger något om världen har ett sanningsvärde: sant eller falskt.', 'ja': '{世界|せかい}について{何|なに}かを{述|の}べる{文|ぶん}には{必|かなら}ず{真理値|しんりち}があります。{真|しん}か{偽|ぎ}かです。'},
              {'sv': 'En fråga har inget sanningsvärde.', 'ja': '{質問|しつもん}には{真理値|しんりち}がありません。'}],
    explanation={'sv': 'Sanningsvärde är ett ord från matematik och vetenskap. Oftast finns det två sanningsvärden: sant och falskt. En fråga eller en order har inget sanningsvärde, eftersom den inte säger att något är på ett visst sätt.',
                 'ja': '「sanningsvärde」は{数学|すうがく}や{科学|かがく}の{言葉|ことば}です。ふつう、{真理値|しんりち}は「{真|しん}」と「{偽|ぎ}」の{二|ふた}つです。{質問|しつもん}や{命令|めいれい}は、{何|なに}かがこうだと{述|の}べていないので、{真理値|しんりち}を{持|も}ちません。'})
fix('s.stämma.4', examples=[{'sv': 'Vi stämde träff vid bion klockan sju.', 'ja': '{私|わたし}たちは7{時|じ}に{映画館|えいがかん}の{前|まえ}で{会|あ}う{約束|やくそく}をしました。'}])
fix('s.loop.2', defSv='En del av koden som datorn gör om och om igen, tills ett villkor inte längre är uppfyllt.',
    defJa='{条件|じょうけん}が{満|み}たされなくなるまで、コンピューターが{何度|なんど}も{繰|く}り{返|かえ}すコードの{部分|ぶぶん}。')
fix('s.loop.1', defSv='En väg som går runt i en ring, till exempel när ett flygplan flyger runt och kommer tillbaka till samma plats i luften.',
    defJa='{輪|わ}を{描|えが}いて{一周|いっしゅう}する{道筋|みちすじ}。たとえば{飛行機|ひこうき}が{空中|くうちゅう}で{一回転|いっかいてん}して{元|もと}の{場所|ばしょ}に{戻|もど}ること。',
    examples=[{'sv': 'Planet gjorde en loop över staden.', 'ja': '{飛行機|ひこうき}は{町|まち}の{上|うえ}で{宙返|ちゅうがえ}りをしました。'}])
fix('s.upprepning.1', explanation={
    'sv': 'Upprepning är ett av de äldsta sätten att påverka människor. Om man hör samma ord eller samma mening många gånger, kommer man ihåg den och börjar ofta tro att den är sann. Därför visar företag samma reklamfilm om och om igen. Även i tal använder man upprepning för att göra det man vill säga starkare.',
    'ja': '「upprepning」は、{人|ひと}に{影響|えいきょう}を{与|あた}えるもっとも{古|ふる}いやり{方|かた}の{一|ひと}つです。{同|おな}じ{言葉|ことば}や{文|ぶん}を{何度|なんど}も{聞|き}くと、{覚|おぼ}えてしまい、それが{本当|ほんとう}だと{思|おも}い{始|はじ}めることもよくあります。そのため、{会社|かいしゃ}は{同|おな}じコマーシャルを{何度|なんど}も{流|なが}します。スピーチでも、{言|い}いたいことを{強|つよ}めるためにくり{返|かえ}しを{使|つか}います。'})
fix('s.iteration.2', defSv='En av gångerna när datorn gör samma steg om och om igen.',
    explanation={'sv': 'En iteration är en gång genom loopen. Om en loop går igenom en lista med tio namn, blir det tio iterationer. En loop är själva koden som körs om och om igen, medan en iteration är en av gångerna. Ordet används också om ett sätt att arbeta: man gör något enkelt först, testar det och gör det bättre i flera iterationer.',
                 'ja': '「iteration（{反復|はんぷく}）」は、ループを{一回|いっかい}{通|とお}ることです。ループが10{人|にん}の{名前|なまえ}のリストを{順番|じゅんばん}に{処理|しょり}すれば、{反復|はんぷく}は10{回|かい}になります。「loop（ループ）」は{繰|く}り{返|かえ}されるコードそのもので、「iteration」はその{一回一回|いっかいいっかい}です。この{言葉|ことば}は{仕事|しごと}の{進|すす}め{方|かた}にも{使|つか}います。まず{簡単|かんたん}なものを{作|つく}り、テストして、{何度|なんど}も{繰|く}り{返|かえ}しながらよくしていくのです。'})
fix('s.iteration.1', examples=[{'sv': 'Efter fem iterationer var svaret nästan rätt.', 'ja': '5{回|かい}の{反復|はんぷく}で、{答|こた}えはほとんど{正|ただ}しくなりました。'},
                               {'sv': 'Varje iteration ger ett lite bättre svar.', 'ja': '{反復|はんぷく}するたびに、{答|こた}えは{少|すこ}しずつよくなります。'}])

reading = ('Sant, falskt och om igen', [
 'Datorn tänker inte som en människa, men den är mycket logisk. När koden kontrollerar ett villkor, till exempel x > 5, blir svaret alltid ett av två: sant eller falskt. Det kallas villkorets sanningsvärde.',
 'Om x har värdet 8 är villkoret sant. I så fall gör datorn det som står i villkorssatsen. Om x har värdet 3 är villkoret falskt, och datorn gör något annat eller ingenting alls.',
 'Ett vanligt fel är att skriva x > 5 när man menar större än eller lika med fem. Om x är exakt 5 blir villkoret då falskt. Datorn gör precis det som står, inte det som programmeraren tänkte. Därför måste man kontrollera att koden verkligen stämmer med det man vill.',
 'Många uppgifter består av upprepning. Om ett mejl ska skickas till hundra kunder vill ingen skriva hundra kodrader. I stället använder man en loop. En loop är en del av koden som datorn gör om och om igen, så länge ett villkor är sant.',
 'Varje gång datorn går igenom loopen kallas en iteration. Om loopen går igenom en lista med tio namn blir det tio iterationer. Om villkoret aldrig blir falskt slutar loopen aldrig. Då måste man stoppa den själv.'],
 [ch('q1', 'detail', 'Vilka två svar kan ett villkor ha?', ['Sant eller falskt', 'Stort eller litet', 'Snabbt eller långsamt', 'Ja eller kanske'],
     'När koden kontrollerar ett villkor, till exempel x > 5, blir svaret alltid ett av två: sant eller falskt.', '{条件|じょうけん}の{答|こた}えはいつも「{真|しん}」か「{偽|ぎ}」のどちらかです。'),
  tf('q2', 'detail', 'Om x har värdet 3 är villkoret x > 5 sant.', False,
     'Om x har värdet 3 är villkoret falskt, och datorn gör något annat eller ingenting alls.', 'xが3なら「x > 5」は{偽|ぎ}です。'),
  ch('q3', 'usage', 'Vilket ord passar? ”En loop går igenom en lista med tio namn. Det blir tio …”', ['iterationer', 'sanningsvärden', 'villkor', 'loopar'],
     'Om loopen går igenom en lista med tio namn blir det tio iterationer.', '10{人|にん}の{名前|なまえ}のリストを{処理|しょり}すると、{反復|はんぷく}は10{回|かい}になります。'),
  tf('q4', 'inference', 'Med villkoret x > 5 gör datorn ingenting särskilt när x är exakt 5.', True,
     'Om x är exakt 5 blir villkoret då falskt.', 'xがちょうど5なら「x > 5」は{偽|ぎ}なので、{条件文|じょうけんぶん}の{中|なか}の{処理|しょり}は{実行|じっこう}されません。'),
  ch('q5', 'inference', 'Varför kan en loop fortsätta för alltid?', ['Villkoret blir aldrig falskt', 'Listan har tio namn', 'Datorn är logisk', 'Villkoret är falskt från början'],
     'Om villkoret aldrig blir falskt slutar loopen aldrig.', '{条件|じょうけん}がいつまでも{偽|ぎ}にならないと、ループは{終|お}わりません。')])
conv = ('Ni pratar om hur en dator tänker och om saker som ni gör om och om igen i vardagen.',
 ['Vilka uppgifter i ditt liv är bara upprepning? Skulle en dator kunna göra dem?', 'Ge ett exempel på ett villkor från vardagen: om … i så fall …',
  'Är en dator smartare än en människa eftersom den är logisk? Varför eller varför inte?', 'Hur kontrollerar du att ditt eget arbete stämmer?'])
gk(73, 'sant-falskt-och-loopar', 'Sant, falskt och loopar', '{真|しん}、{偽|ぎ}、ループ',
   'Lär dig förklara hur datorn avgör om ett villkor är sant eller falskt och hur den gör samma sak om och om igen med en loop.',
   'コンピューターが{条件|じょうけん}の{真偽|しんぎ}をどのように{決|き}めるか、そしてループで{同|おな}じことをどのようにくり{返|かえ}すかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['programmering', 'teknik', 'datorer'])
