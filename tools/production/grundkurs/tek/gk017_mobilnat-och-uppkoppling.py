import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.blinka.1', defJa='すばやく{目|め}を{閉|と}じて{開|ひら}く。')
fix('s.koppla-upp-sig.1', explanation={
    'sv': 'Man kopplar upp sig när datorn eller mobilen får kontakt med nätet, eller när man går in i ett möte på nätet. Före ett möte på nätet måste alla koppla upp sig.',
    'ja': 'パソコンや{携帯|けいたい}をネットにつなぐときや、オンライン{会議|かいぎ}に{入|はい}るときに koppla upp sig と{言|い}います。オンライン{会議|かいぎ}の{前|まえ}には、{全員|ぜんいん}が{接続|せつぞく}しなければなりません。'})
fix('s.lösenord.1', explanation={
    'sv': 'Ett lösenord är en hemlig rad av bokstäver och siffror som visar att du är du. Ett bra lösenord är långt och svårt att gissa, och man ska inte använda samma lösenord på många ställen. Om någon annan får tag på ditt lösenord kan den personen ta sig in på ditt konto.',
    'ja': '「lösenord」は、あなたがあなたであることを{示|しめ}す、{文字|もじ}と{数字|すうじ}の{秘密|ひみつ}の{並|なら}びです。よいパスワードは{長|なが}くて{当|あ}てにくく、{多|おお}くの{場所|ばしょ}で{同|おな}じものを{使|つか}わないようにします。{他|ほか}の{人|ひと}にパスワードを{知|し}られると、その{人|ひと}があなたのアカウントに{入|はい}れてしまいます。'})
fix('s.uppkoppling.1',
    examples=[{'sv': 'Min uppkoppling är dålig i dag, så filmen stannar hela tiden.', 'ja': '{今日|きょう}は{回線|かいせん}が{悪|わる}いので、{動画|どうが}が{何度|なんど}も{止|と}まります。'}],
    explanation={'sv': 'Uppkopplingen kan vara bra eller dålig, snabb eller långsam. Med dålig uppkoppling blir ljud och bild sämre i ett möte på nätet.',
                 'ja': '{接続|せつぞく}には、よい・{悪|わる}い、{速|はや}い・{遅|おそ}いがあります。{接続|せつぞく}が{悪|わる}いと、オンライン{会議|かいぎ}の{音|おと}や{映像|えいぞう}が{悪|わる}くなります。'})
fix('s.operatör.1', defSv='Ett företag som man betalar för att kunna ringa och använda internet med mobilen.',
    defJa='{携帯電話|けいたいでんわ}で{電話|でんわ}やインターネットを{使|つか}うために、お{金|かね}を{払|はら}う{会社|かいしゃ}。')
fix('s.operatör.2', defSv='En person som arbetar med att få en maskin eller en fabrik att gå som den ska, ofta framför en dator.',
    defJa='{機械|きかい}や{工場|こうじょう}がきちんと{動|うご}くように{働|はたら}く{人|ひと}。たいていコンピューターの{前|まえ}で{仕事|しごと}をする。')
fix('s.abonnemang.1', defSv='Ett avtal där man betalar varje månad för något, till exempel mobil eller el.',
    defJa='{携帯|けいたい}や{電気|でんき}など、{何|なに}かに{毎月|まいつき}お{金|かね}を{払|はら}う{契約|けいやく}。')

reading = ('Mobilen och nätet', [
 'En mobil kan ringa och använda internet nästan överallt. Det beror på mobilnätet, som består av tusentals antenner högt upp på hus och torn. Mobilen skickar och tar emot signaler genom luften till den närmaste antennen. I en stor stad står antennerna nära varandra, men ute på landet kan det vara långt mellan dem.',
 'För att få använda mobilnätet behöver man en operatör. Det är ett företag som tar betalt för samtal och internet i mobilen. Många väljer ett abonnemang. Då betalar man varje månad. Andra köper ett kontantkort. Då betalar man i förväg, och när pengarna är slut måste man fylla på kortet. Ett kontantkort passar bra för den som bara är i landet en kort tid.',
 'När mobilen har kontakt med internet är den uppkopplad. Uppkopplingen kan vara bra eller dålig. Under jorden eller inne i ett stort hus blir den ofta sämre, eftersom signalerna inte går lika lätt genom väggar och berg.',
 'Hemma brukar man koppla upp sig på wifi i stället. Då behöver mobilen ett lösenord. Det står ofta på en lapp under routern. Lösenordet finns för att inte vem som helst ska kunna använda nätverket.',
 'Om något är fel med routern kan man titta på lamporna. När en lampa lyser grönt fungerar allt. Om en lampa blinkar, alltså går på och av snabbt, kan det betyda att routern söker kontakt med internet.'],
 [ch('q1', 'detail', 'Var sitter antennerna i mobilnätet?', ['Högt upp på hus och torn', 'Inne i varje mobil', 'Under jorden', 'I routern'],
     'Det beror på mobilnätet, som består av tusentals antenner högt upp på hus och torn.', '{携帯電話網|けいたいでんわもう}は、{建物|たてもの}や{塔|とう}の{高|たか}いところにある{何千|なんぜん}ものアンテナでできています。'),
  ch('q2', 'usage', 'Vilket ord passar? ”Jag betalar i förväg, så jag har ett …”', ['kontantkort', 'abonnemang', 'lösenord', 'mobilnät'],
     'Då betalar man i förväg, och när pengarna är slut måste man fylla på kortet.', 'プリペイドSIMは{前払|まえばら}いで、お{金|かね}がなくなったらチャージします。'),
  tf('q3', 'detail', 'Med ett abonnemang betalar man varje månad.', True,
     'Då betalar man varje månad.', '{契約|けいやく}（abonnemang）では{毎月|まいつき}{払|はら}います。'),
  tf('q4', 'inference', 'En lampa som blinkar på routern betyder alltid att allt fungerar.', False,
     'Om en lampa blinkar, alltså går på och av snabbt, kan det betyda att routern söker kontakt med internet.', 'ランプが{点滅|てんめつ}しているときは、ルーターがインターネットとの{接続|せつぞく}を{探|さが}していることがあります。{全部|ぜんぶ}うまくいっているのは、{緑|みどり}に{光|ひか}っているときです。'),
  ch('q5', 'inference', 'Varför blir uppkopplingen ofta sämre under jorden?', ['Signalerna går inte lätt genom berg', 'Det finns inget lösenord där', 'Operatören stänger av nätet', 'Mobilen blir för kall'],
     'Under jorden eller inne i ett stort hus blir den ofta sämre, eftersom signalerna inte går lika lätt genom väggar och berg.', '{信号|しんごう}は{壁|かべ}や{岩|いわ}を{通|とお}りにくいので、{地下|ちか}では{接続|せつぞく}が{悪|わる}くなりがちです。')])
conv = ('Ni pratar om mobiler: vilket abonnemang ni har, var uppkopplingen är dålig och hur man skaffar mobil i ett nytt land.',
 ['Har du abonnemang eller kontantkort? Varför valde du det?', 'Var brukar din uppkoppling vara dålig?',
  'Vad skulle du råda en vän att göra den första veckan i Sverige för att få en fungerande mobil?', 'Hur ofta byter du lösenord, och hur kommer du ihåg dem?'])
gk(17, 'mobilnat-och-uppkoppling', 'Mobilnät och uppkoppling', '{携帯電話網|けいたいでんわもう}と{接続|せつぞく}',
   'Lär dig förklara hur en mobil får kontakt med internet, vad en operatör gör och hur man betalar för att använda mobilen.',
   '{携帯電話|けいたいでんわ}がどのようにインターネットにつながるか、{通信会社|つうしんがいしゃ}が{何|なに}をするか、そして{携帯|けいたい}を{使|つか}うためにどのようにお{金|かね}を{払|はら}うかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['mobil', 'internet', 'nätverk'])
