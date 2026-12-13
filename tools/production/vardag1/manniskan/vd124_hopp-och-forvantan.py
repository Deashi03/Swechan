import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.hoppfull.1', explanation={
    'sv': 'Hoppfull är den som tror att något bra kommer att hända. Man kan också säga att ett svar eller en framtid är hoppfull.',
    'ja': '「hoppfull」は、よいことが{起|お}こると{信|しん}じている{人|ひと}のことです。{返事|へんじ}や{将来|しょうらい}について「hoppfull」と{言|い}うこともできます。'})
fix('s.förhoppning.1', synonyms=[{'senseId': 's.ljuspunkt.1', 'relation': 'related'}], usageNote={
    'sv': 'En förhoppning är en sak man hoppas på. Hoppfull beskriver den som hoppas.',
    'ja': '「förhoppning」は{願|ねが}っている{事柄|ことがら}です。「hoppfull」は{希望|きぼう}を{持|も}っている{人|ひと}の{様子|ようす}を{表|あらわ}します。'})
fix('s.optimism.1', examples=[{'sv': 'Hans optimism gör alla glada.', 'ja': '{彼|かれ}の{楽観的|らっかんてき}な{明|あか}るさは、みんなを{元気|げんき}にします。'}])
fix('s.ovisshet.1', examples=[
    {'sv': 'Ovissheten var det värsta.', 'ja': '{先|さき}がわからないことがいちばんつらかったです。'},
    {'sv': 'Efter en veckas ovisshet fick de äntligen ett svar.', 'ja': '{一週間|いっしゅうかん}どうなるかわからない{状態|じょうたい}が{続|つづ}いたあと、ついに{返事|へんじ}が{来|き}ました。'}],
    explanation={
    'sv': 'Ovisshet är när man inte vet hur något ska sluta, till exempel när man väntar på ett provsvar, ett svar om ett jobb eller nyheter om någon. Många tycker att ovissheten är jobbigare än ett dåligt svar, eftersom man inte kan planera eller gå vidare. Ordet används ofta när man pratar om att vänta.',
    'ja': '「ovisshet」は、{検査結果|けんさけっか}・{仕事|しごと}についての{返事|へんじ}・{誰|だれ}かの{知|し}らせを{待|ま}っているときなど、{物事|ものごと}がどう{終|お}わるかわからない{状態|じょうたい}です。{計画|けいかく}も{前進|ぜんしん}もできないので、{悪|わる}い{返事|へんじ}より{先|さき}がわからないことのほうがつらいと{感|かん}じる{人|ひと}も{多|おお}いです。{待|ま}つことと{結|むす}びつけてよく{使|つか}われます。'})
reading = ('Väntan på svar', [
 'Aikos bror Kenji vill plugga i Sverige. Han har sökt till ett universitet i Uppsala och väntar på svar. Han ser fram emot att få bo nära sin syster.',
 'Kenji är hoppfull. Hans största förhoppning är att få börja i augusti. Aiko är optimistisk, och hennes optimism hjälper Kenji när han blir nervös.',
 'Men det är många som söker. Ovissheten är jobbig. Ibland blir Kenji pessimistisk. – Det känns hopplöst, säger han. Han förväntar sig inte att komma in.',
 '– Du ska inte ge upp hoppet, säger Aiko. Det ordnar sig. I bästa fall kommer du in direkt. I värsta fall kan du söka igen nästa år.',
 'En dag i juli kommer svaret: Kenji har kommit in! Hela familjen blir glad, och Kenji ringer alla sina vänner i Japan.'],
 [ch('q1', 'detail', 'Var vill Kenji plugga?', ['I Uppsala', 'I Tokyo', 'I Lund', 'I Malmö'],
     'Han har sökt till ett universitet i Uppsala och väntar på svar.', 'ケンジはウプサラの{大学|だいがく}に{応募|おうぼ}しました。'),
  ch('q2', 'detail', 'Hur hjälper Aiko Kenji när han blir nervös?', ['Med sin optimism', 'Med pengar', 'Hon ringer universitetet', 'Hon säger att han ska ge upp'],
     'Aiko är optimistisk, och hennes optimism hjälper Kenji när han blir nervös.', 'アイコの{楽観的|らっかんてき}な{気持|きも}ちが、{緊張|きんちょう}するケンジを{助|たす}けます。'),
  ch('q3', 'usage', 'Kenji ”förväntar sig inte” att komma in. Vad betyder det?', ['Han tror inte att han kommer in', 'Han vill inte komma in', 'Han vet att han har kommit in', 'Han har glömt att söka'],
     'Han förväntar sig inte att komma in.', '「förvänta sig」は「そうなると{思|おも}う」という{意味|いみ}です。ケンジは{合格|ごうかく}できるとは{思|おも}っていません。'),
  tf('q4', 'detail', 'Kenji kan söka igen nästa år om han inte kommer in.', True,
     'I värsta fall kan du söka igen nästa år.', '{最悪|さいあく}の{場合|ばあい}でも、{来年|らいねん}また{応募|おうぼ}できます。'),
  tf('q5', 'inference', 'Aiko tror att det kommer att gå bra för Kenji.', True,
     'Det ordnar sig.', 'アイコは「なんとかなる」と{言|い}って、うまくいくと{信|しん}じています。')])
conv = ('Ni pratar om hopp och om att vänta på svar.',
 ['Vad ser du fram emot just nu?', 'Är du optimistisk eller pessimistisk?', 'Hur gör du när du väntar på ett viktigt svar?', 'Har du någon gång tyckt att något kändes hopplöst men sedan gått bra?'])
vd(124, 'hopp-och-forvantan', 'Hopp och förväntan', '{希望|きぼう}と{期待|きたい}',
   'Lär dig prata om hopp och oro inför framtiden, uppmuntra någon som väntar på ett svar och tänka på det bästa och det värsta som kan hända.',
   '{将来|しょうらい}への{希望|きぼう}や{不安|ふあん}について{話|はな}し、{返事|へんじ}を{待|ま}っている{人|ひと}を{励|はげ}まし、{起|お}こりうる{最善|さいぜん}と{最悪|さいあく}のことを{考|かんが}えられるようになります。',
   'B1', reading, conv, tags=['känslor', 'hopp'])
