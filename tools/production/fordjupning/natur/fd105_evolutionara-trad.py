import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.paleontolog.1', explanation={
 'sv': 'En paleontolog forskar om liv för mycket länge sedan genom att studera fossil, till exempel av dinosaurier, trilobiter och tidiga människor. En arkeolog studerar i stället spår efter människor och deras kulturer, som verktyg, hus och gravar.',
 'ja': '「paleontolog」は、{恐竜|きょうりゅう}や{三葉虫|さんようちゅう}、{初期|しょき}の{人類|じんるい}などの{化石|かせき}を{調|しら}べて、{大昔|おおむかし}の{生命|せいめい}を{研究|けんきゅう}する{人|ひと}です。これに{対|たい}して「arkeolog（{考古学者|こうこがくしゃ}）」は、{道具|どうぐ}や{家|いえ}、{墓|はか}など、{人間|にんげん}とその{文化|ぶんか}の{跡|あと}を{研究|けんきゅう}します。'})
fix('s.benbyggnad.1', examples=[
 {'sv': 'Människans arm och valens fena har samma benbyggnad.', 'ja': '{人間|にんげん}の{腕|うで}とクジラのひれは、{骨|ほね}の{組|く}み{立|た}てが{同|おな}じです。'},
 {'sv': 'Forskarna jämförde benbyggnaden hos fåglar och dinosaurier.', 'ja': '{研究者|けんきゅうしゃ}たちは、{鳥|とり}と{恐竜|きょうりゅう}の{骨格|こっかく}の{構造|こうぞう}を{比|くら}べました。'}],
 explanation={'sv': 'Benbyggnad betyder hur skelettet är byggt. Människans arm, fågelns vinge och valens bröstfena ser olika ut och används på olika sätt, men de har samma ben i samma ordning: ett överarmsben, två underarmsben och fingrar. Det visar att djuren är besläktade.',
  'ja': '「benbyggnad」は、{骨格|こっかく}がどのように{作|つく}られているかを{表|あらわ}します。{人間|にんげん}の{腕|うで}、{鳥|とり}の{翼|つばさ}、クジラの{胸|むな}びれは、{見|み}た{目|め}も{使|つか}い{方|かた}も{違|ちが}いますが、{上腕|じょうわん}の{骨|ほね}が{一本|いっぽん}、{前腕|ぜんわん}の{骨|ほね}が{二本|にほん}、そして{指|ゆび}と、{同|おな}じ{骨|ほね}が{同|おな}じ{順|じゅん}に{並|なら}んでいます。これは、これらの{動物|どうぶつ}が{近縁|きんえん}であることを{示|しめ}しています。'})
fix('s.stamträd.1', examples=[
 {'sv': 'I stamträdet ser man att fåglar och dinosaurier är nära släkt.', 'ja': '{系統樹|けいとうじゅ}を{見|み}ると、{鳥|とり}と{恐竜|きょうりゅう}が{近縁|きんえん}だとわかります。'},
 {'sv': 'Forskarna ritar om stamträdet när de hittar nya fossil.', 'ja': '{研究者|けんきゅうしゃ}たちは、{新|あたら}しい{化石|かせき}を{見|み}つけると{系統樹|けいとうじゅ}を{描|か}き{直|なお}します。'}])
fix('s.gemensam-förfader.1', examples=[
 {'sv': 'Människan och de stora aporna har en gemensam förfader.', 'ja': '{人間|にんげん}と{大型|おおがた}の{類人猿|るいじんえん}には{共通|きょうつう}の{祖先|そせん}がいます。'},
 {'sv': 'Alla fåglar härstammar från gemensamma förfäder bland dinosaurierna.', 'ja': 'すべての{鳥|とり}は、{恐竜|きょうりゅう}の{中|なか}の{共通|きょうつう}の{祖先|そせん}から{来|き}ています。'}],
 explanation={'sv': 'En gemensam förfader är den som två arter båda härstammar från. Människan härstammar alltså inte från de apor som lever i dag, men vi har gemensamma förfäder med dem. Förfadern som människan har gemensam med sina närmaste släktingar levde för ungefär sex till sju miljoner år sedan. I ett stamträd finns den gemensamma förfadern där två grenar delar sig.',
  'ja': '「gemensam förfader」は、{二|ふた}つの{種|しゅ}がどちらもそこから{来|き}ている{祖先|そせん}です。{人間|にんげん}は{今|いま}いるサルから{進化|しんか}したのではなく、{共通|きょうつう}の{祖先|そせん}をもっています。{人間|にんげん}といちばん{近|ちか}い{仲間|なかま}との{共通|きょうつう}の{祖先|そせん}は、{約|やく}600～700{万年前|まんねんまえ}に{生|い}きていました。{系統樹|けいとうじゅ}では、{二|ふた}つの{枝|えだ}が{分|わ}かれる{点|てん}が{共通|きょうつう}の{祖先|そせん}です。'})
reading = ('Livets träd', [
 'Allt som lever delas in i stora grupper. Den största gruppen kallas rike. Djur hör till djurriket och växter till växtriket. Svampar räknas i dag som ett eget rike.',
 'Inom djurriket skiljer man mellan ryggradsdjur och ryggradslösa djur. Fiskar, fåglar och människor har en ryggrad. Insekter, maskar och snäckor har ingen. De flesta djurarter på jorden är faktiskt ryggradslösa.',
 'Hur vet man att arter är besläktade? En paleontolog studerar fossil och jämför dem med arter som lever i dag. Ett viktigt tecken är benbyggnaden. Människans arm, fågelns vinge och valens fena ser olika ut, men de har samma ben i samma ordning. Det visar att djuren har en gemensam förfader.',
 'Släktskapen mellan arter kan man rita som ett stamträd. Längst ner, vid roten, finns den äldsta förfadern. Sedan förgrenar sig trädet gång på gång, och ute i grenarna finns de arter som lever i dag. Arter som sitter på samma gren är nära släkt.',
 'Ett stamträd är aldrig helt färdigt. När forskarna hittar nya fossil måste de ibland rita om det. I dag vet man till exempel att fåglarna hör till samma gren som dinosaurierna. Människan härstammar inte från de apor som lever i dag, men vi har gemensamma förfäder med dem.'],
 [ch('q1', 'detail', 'Vilket rike hör svamparna till i dag?', ['Ett eget rike', 'Växtriket', 'Djurriket', 'Inget rike alls'],
     'Svampar räknas i dag som ett eget rike.', '{今|いま}では、{菌類|きんるい}は{独自|どくじ}の{界|かい}とされています。'),
  tf('q2', 'detail', 'De flesta djurarter på jorden har en ryggrad.', False,
     'De flesta djurarter på jorden är faktiskt ryggradslösa.', '{地球|ちきゅう}の{動物|どうぶつ}の{種|しゅ}の{大部分|だいぶぶん}は、{実|じつ}は{背骨|せぼね}をもっていません。'),
  ch('q3', 'inference', 'Vad visar det att människans arm och valens fena har samma ben?', ['Att djuren är besläktade', 'Att de används på samma sätt', 'Att valen är en fisk', 'Att människan kan simma'],
     'Det visar att djuren har en gemensam förfader.', '{同|おな}じ{骨|ほね}が{同|おな}じ{順|じゅん}に{並|なら}んでいるのは、{共通|きょうつう}の{祖先|そせん}がいるしるしです。'),
  ch('q4', 'usage', 'Vad kallas en forskare som studerar fossil?', ['Paleontolog', 'Läkare', 'Meteorolog', 'Lärare'],
     'En paleontolog studerar fossil och jämför dem med arter som lever i dag.', '{化石|かせき}を{研究|けんきゅう}する{人|ひと}は「paleontolog（{古生物学者|こせいぶつがくしゃ}）」です。'),
  tf('q5', 'inference', 'Ett stamträd kan ändras när forskarna hittar nya fossil.', True,
     'När forskarna hittar nya fossil måste de ibland rita om det.', '{新|あたら}しい{化石|かせき}が{見|み}つかると、{系統樹|けいとうじゅ}を{描|か}き{直|なお}すことがあります。')])
conv = ('Ni pratar om hur arter är släkt med varandra.',
 ['Vilket djur tror du att människan är närmast släkt med?', 'Visste du att fåglarna är släkt med dinosaurierna? Vad tycker du om det?',
  'Vilka ryggradslösa djur ser du ofta?', 'Har du ritat ett stamträd över din egen släkt? Hur långt bakåt kommer du?'])
fd(105, 'evolutionara-trad', 'Evolutionära träd', '{系統樹|けいとうじゅ}',
   'Lär dig förklara hur man delar in allt levande i grupper och hur fossil och skelett visar hur arter är besläktade i ett stamträd.',
   '{生|い}き{物|もの}をどのようにグループに{分|わ}けるか、そして{化石|かせき}や{骨格|こっかく}から{種|しゅ}どうしの{関係|かんけい}が{系統樹|けいとうじゅ}の{中|なか}でどうわかるかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['biologi', 'evolution'])
