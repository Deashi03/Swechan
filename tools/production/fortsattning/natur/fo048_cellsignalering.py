import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.cellsignalering.1', examples=[
 {'sv': 'Utan cellsignalering kan kroppens celler inte arbeta tillsammans.', 'ja': '{細胞|さいぼう}の{情報伝達|じょうほうでんたつ}がなければ、{体|からだ}の{細胞|さいぼう}は{協力|きょうりょく}して{働|はたら}けません。'},
 {'sv': 'Många mediciner påverkar cellsignaleringen.', 'ja': '{多|おお}くの{薬|くすり}は{細胞|さいぼう}の{情報伝達|じょうほうでんたつ}に{作用|さよう}します。'}])
fix('s.signalmolekyl.1', examples=[
 {'sv': 'Cellen skickar ut en signalmolekyl till cellen bredvid.', 'ja': '{細胞|さいぼう}は、となりの{細胞|さいぼう}にシグナル{分子|ぶんし}を{送|おく}り{出|だ}します。'},
 {'sv': 'Hormoner är signalmolekyler som följer med blodet.', 'ja': 'ホルモンは{血液|けつえき}に{乗|の}って{運|はこ}ばれるシグナル{分子|ぶんし}です。'}])
fix('s.receptor.1', examples=[
 {'sv': 'Signalmolekylen passar i receptorn som en nyckel i ett lås.', 'ja': 'シグナル{分子|ぶんし}は、{鍵|かぎ}が{錠|じょう}に{合|あ}うように{受容体|じゅようたい}にぴったりはまります。'},
 {'sv': 'Ett ämne i kaffet binder till receptorer i hjärnan.', 'ja': 'コーヒーに{含|ふく}まれる{物質|ぶっしつ}は、{脳|のう}の{受容体|じゅようたい}に{結合|けつごう}します。'}],
 explanation={
 'sv': 'En receptor är ofta ett protein som sitter i cellmembranet. Den har en form som bara passar en viss signalmolekyl. När rätt molekyl binder till receptorn ändrar receptorn form, och då startar en reaktion inne i cellen. Många mediciner verkar genom att binda till receptorer. Även i näsan och på tungan finns receptorer för lukt och smak.',
 'ja': '{受容体|じゅようたい}は、{細胞膜|さいぼうまく}にあるたんぱく{質|しつ}であることが{多|おお}いです。{特定|とくてい}のシグナル{分子|ぶんし}だけが{合|あ}う{形|かたち}をしています。{正|ただ}しい{分子|ぶんし}が{結合|けつごう}すると{受容体|じゅようたい}の{形|かたち}が{変|か}わり、{細胞|さいぼう}の{中|なか}で{反応|はんのう}が{始|はじ}まります。{多|おお}くの{薬|くすり}は{受容体|じゅようたい}に{結合|けつごう}することで{効|き}きます。{鼻|はな}や{舌|した}にも、においや{味|あじ}の{受容体|じゅようたい}があります。'})
fix('s.målcell.1', examples=[
 {'sv': 'Målcellerna har rätt receptor för signalmolekylen.', 'ja': '{標的細胞|ひょうてきさいぼう}は、そのシグナル{分子|ぶんし}に{合|あ}う{受容体|じゅようたい}をもっています。'},
 {'sv': 'Hormonet påverkar bara sina målceller.', 'ja': 'そのホルモンは、{自分|じぶん}の{標的細胞|ひょうてきさいぼう}にだけ{作用|さよう}します。'}])
fix('s.insulin.1', defSv='Ett ämne som kroppen gör och som sänker sockret i blodet.',
 defJa='{体|からだ}がつくる、{血液|けつえき}の{糖|とう}を{下|さ}げる{物質|ぶっしつ}。')
fix('s.adrenalin.1', examples=[
 {'sv': 'När hon hoppade fallskärm slog hjärtat fort av adrenalinet.', 'ja': 'パラシュートで{飛|と}び{降|お}りたとき、アドレナリンで{彼女|かのじょ}の{心臓|しんぞう}は{速|はや}く{打|う}ちました。'},
 {'sv': 'Han fick mycket adrenalin före matchen.', 'ja': '{試合|しあい}の{前|まえ}、{彼|かれ}はアドレナリンがたくさん{出|で}ました。'}])
fix('s.doftämne.1', examples=[
 {'sv': 'Kaffe innehåller hundratals doftämnen.', 'ja': 'コーヒーには{何百|なんびゃく}ものにおい{物質|ぶっしつ}が{含|ふく}まれています。'},
 {'sv': 'Tvålen innehåller doftämnen från blommor.', 'ja': 'その{石鹸|せっけん}には、{花|はな}のにおい{物質|ぶっしつ}が{入|はい}っています。'}])
reading = ('Hur celler skickar meddelanden', [
 'Kroppen består av miljarder celler, och de måste hela tiden arbeta tillsammans. För att det ska fungera skickar cellerna meddelanden till varandra. Det kallas cellsignalering.',
 'Ett meddelande är ofta ett ämne, en signalmolekyl, som en cell skickar ut. Molekylen kan gå till cellen bredvid eller följa med blodet långt bort i kroppen. Men den påverkar bara celler som har en receptor som passar, ungefär som en nyckel i ett lås. De cellerna kallas målceller.',
 'Ett känt exempel är insulin. När man har ätit blir blodsockret högre. Då skickar kroppen ut insulin, och målcellerna i till exempel musklerna tar upp socker från blodet. Så blir blodsockret lägre igen.',
 'Ett annat exempel är adrenalin. Om man blir rädd kommer det snabbt ut adrenalin i blodet. Hjärtat slår fortare, och kroppen blir redo att fly eller slåss.',
 'Även våra sinnen bygger på receptorer. När doftämnen från mat eller blommor kommer in i näsan, binder de till receptorer där. Det är grunden för luktsinnet. På tungan finns smaklökar med receptorer för smak.'],
 [ch('q1', 'detail', 'Vilka celler påverkas av en signalmolekyl?', ['Celler som har en receptor som passar', 'Alla celler i kroppen', 'Bara celler i blodet', 'Bara celler i näsan'],
     'Men den påverkar bara celler som har en receptor som passar, ungefär som en nyckel i ett lås.', 'シグナル{分子|ぶんし}は、{合|あ}う{受容体|じゅようたい}をもつ{細胞|さいぼう}にだけ{作用|さよう}します。'),
  ch('q2', 'inference', 'Vad händer med blodsockret när insulinet har verkat?', ['Det blir lägre', 'Det blir högre', 'Det blir som adrenalin', 'Det försvinner helt'],
     'Så blir blodsockret lägre igen.', 'インスリンの{働|はたら}きで{細胞|さいぼう}が{糖|とう}を{取|と}り{込|こ}むので、{血糖値|けっとうち}は{下|さ}がります。'),
  tf('q3', 'detail', 'Adrenalin gör att hjärtat slår långsammare.', False,
     'Hjärtat slår fortare, och kroppen blir redo att fly eller slåss.', 'アドレナリンが{出|で}ると、{心臓|しんぞう}は{速|はや}く{打|う}ちます。'),
  ch('q4', 'usage', 'Vad kallas ett ämne som man känner med näsan?', ['Ett doftämne', 'En smaklök', 'En receptor', 'En målcell'],
     'När doftämnen från mat eller blommor kommer in i näsan, binder de till receptorer där.', '{鼻|はな}で{感|かん}じる{物質|ぶっしつ}は「doftämne（におい{物質|ぶっしつ}）」です。'),
  tf('q5', 'inference', 'Luktsinnet är ett exempel på cellsignalering.', True,
     'Även våra sinnen bygger på receptorer.', '{嗅覚|きゅうかく}も、におい{物質|ぶっしつ}が{受容体|じゅようたい}に{結合|けつごう}するしくみで{働|はたら}いています。')])
conv = ('Ni pratar om hur kroppen reagerar på mat, lukter och rädsla.',
 ['Vilken lukt tycker du mest om? Vilken tycker du inte om?', 'När har du känt att adrenalinet kom?',
  'Varför tror du att maten smakar mindre när man är förkyld?', 'Vad gör du för att ha ett jämnt blodsocker under dagen?'])
fo(48, 'cellsignalering', 'Cellsignalering', '{細胞|さいぼう}の{情報伝達|じょうほうでんたつ}',
   'Lär dig förklara hur celler skickar meddelanden till varandra med signalmolekyler och receptorer, till exempel när blodsockret ändras och när vi känner lukt.',
   '{細胞|さいぼう}がシグナル{分子|ぶんし}と{受容体|じゅようたい}を{使|つか}ってどのように{情報|じょうほう}を{伝|つた}え{合|あ}うかを、{血糖値|けっとうち}が{変|か}わるときやにおいを{感|かん}じるときを{例|れい}に{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['natur', 'biologi', 'celler'])
