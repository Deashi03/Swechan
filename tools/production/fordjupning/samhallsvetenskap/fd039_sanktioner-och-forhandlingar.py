import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.häva.1', defSv='Bestämma att ett straff, en regel eller ett beslut inte ska gälla längre.',
    defJa='{罰|ばつ}、{規則|きそく}、{決定|けってい}などをもう{適用|てきよう}しないと{決|き}める。',
    examples=[{'sv': 'EU hävde sanktionerna efter valet.', 'ja': '{選挙|せんきょ}の{後|あと}、EUは{制裁|せいさい}を{解除|かいじょ}しました。'},
              {'sv': 'Beslutet hävdes redan efter en vecka.', 'ja': 'その{決定|けってい}は、わずか1{週間|しゅうかん}{後|ご}に{取|と}り{消|け}されました。'}],
    explanation={'sv': 'Att häva betyder att man tar bort något som har gällt, till exempel sanktioner, en regel eller ett avtal. Ordet är formellt och används mest i politik och i lagar. I vardagen säger man oftare ta bort.',
                 'ja': '「häva」は、{制裁|せいさい}、{規則|きそく}、{契約|けいやく}など、それまで{有効|ゆうこう}だったものを{取|と}り{消|け}すことです。{改|あらた}まった{言葉|ことば}で、おもに{政治|せいじ}や{法律|ほうりつ}の{分野|ぶんや}で{使|つか}います。ふだんは「ta bort」とよく{言|い}います。'})
fix('s.dödläge.1', explanation={
    'sv': 'Ett dödläge betyder att förhandlingar eller en konflikt har stannat helt. Båda sidor står fast vid sina krav, och ingen vill ge efter. Man säger att förhandlingarna har hamnat i ett dödläge, och att någon försöker bryta dödläget.',
    'ja': '「dödläge」は、{交渉|こうしょう}や{対立|たいりつ}が{完全|かんぜん}に{止|と}まってしまった{状態|じょうたい}です。{両方|りょうほう}が{自分|じぶん}の{要求|ようきゅう}を{変|か}えず、どちらも{譲|ゆず}ろうとしません。「förhandlingarna har hamnat i ett dödläge（{交渉|こうしょう}が{行|い}き{詰|づ}まった）」、「bryta dödläget（{行|い}き{詰|づ}まりを{打開|だかい}する）」のように{言|い}います。'})
reading = ('Påtryckningar utan våld', [
 'När ett land bryter mot internationella regler vill andra länder ofta reagera utan att använda våld. Ett vanligt sätt är sanktioner. FN:s säkerhetsråd kan besluta om sanktioner som alla medlemsländer måste följa, och EU kan också införa sanktioner. Sverige följer både FN:s och EU:s sanktioner.',
 'En sanktion kan till exempel vara ett exportförbud, så att vissa varor inte får säljas till landet. Länderna kan också frysa tillgångar, alltså pengar och annat som landets ledare har i andra länder. Ibland väljer vanliga människor själva att bojkotta varor från ett land. Det är ett sätt att visa vad man tycker.',
 'Sanktioner är en sorts påtryckning. Målet är att landet ska ändra sig och börja förhandla. Ibland varnar man för fler sanktioner, eller ställer ett ultimatum: om ni inte gör så här före ett visst datum, händer något mer. Om landet ändrar sig kan EU och FN häva sanktionerna.',
 'Sanktioner kan också vara svåra för människor som har lämnat landet. Många som bor i Sverige men har ett annat hemland känner stark samhörighet med folket där. De kan tycka att sanktionerna skadar vanliga människor mer än ledarna.',
 'En förhandling mellan länder kan ta lång tid. Ibland hamnar den i ett dödläge, där ingen sida vill ge efter. Då kan en medlare från ett annat land hjälpa till. Om båda sidor gör eftergifter kan det komma ett genombrott, och till sist kan ledarna skriva under ett avtal. Men det är inte säkert att avtalet håller.'],
 [ch('q1', 'detail', 'Vem kan besluta om sanktioner som alla FN:s medlemsländer måste följa?', ['Säkerhetsrådet', 'Generalförsamlingen', 'Riksdagen', 'En medlare'],
     'FN:s säkerhetsråd kan besluta om sanktioner som alla medlemsländer måste följa, och EU kan också införa sanktioner.', '{国連|こくれん}の{安全保障理事会|あんぜんほしょうりじかい}です。'),
  ch('q2', 'usage', 'Vilket ord passar? Förhandlingarna har stannat helt, och ingen sida vill ge efter. De har hamnat i ett …', ['dödläge', 'ultimatum', 'hemland', 'avtal'],
     'Ibland hamnar den i ett dödläge, där ingen sida vill ge efter.', 'どちらの{側|がわ}も{譲|ゆず}らず{何|なに}も{進|すす}まない{状態|じょうたい}を「dödläge（{行|い}き{詰|づ}まり）」と{言|い}います。'),
  tf('q3', 'detail', 'Sverige följer bara de sanktioner som riksdagen själv har bestämt.', False,
     'Sverige följer både FN:s och EU:s sanktioner.', 'スウェーデンは{国連|こくれん}とEUの{両方|りょうほう}の{制裁|せいさい}に{従|したが}います。'),
  tf('q4', 'inference', 'Målet med sanktioner är att få landet att ändra sig.', True,
     'Målet är att landet ska ändra sig och börja förhandla.', '{制裁|せいさい}の{目的|もくてき}は、その{国|くに}に{考|かんが}えを{変|か}えさせ、{交渉|こうしょう}を{始|はじ}めさせることです。'),
  ch('q5', 'inference', 'Varför kan sanktioner vara svåra för den som bor i Sverige men har ett annat hemland?', ['Hen känner samhörighet med folket där', 'Hen får inte bojkotta varor', 'Hen måste vara medlare', 'Hen får inte förhandla'],
     'Många som bor i Sverige men har ett annat hemland känner stark samhörighet med folket där.', '{母国|ぼこく}の{人|ひと}びとに{強|つよ}い{結|むす}びつきを{感|かん}じているので、{制裁|せいさい}が{普通|ふつう}の{人|ひと}を{苦|くる}しめることを{心配|しんぱい}するからです。')])
conv = ('Ni pratar om sanktioner, bojkotter och om att förhandla.',
 ['Fungerar sanktioner, tycker du? Varför eller varför inte?', 'Har du någon gång bojkottat en vara eller ett företag?',
  'Vad gör en bra medlare?', 'När har du själv förhandlat om något och gjort en eftergift?'])
fd(39, 'sanktioner-och-forhandlingar', 'Sanktioner och förhandlingar', '{制裁|せいさい}と{交渉|こうしょう}',
   'Lär dig förklara hur länder pressar varandra utan våld, hur sanktioner kan påverka vanliga människor och hur en förhandling kan komma ur ett dödläge.',
   '{国|くに}どうしが{武力|ぶりょく}を{使|つか}わずにどのように{圧力|あつりょく}をかけ{合|あ}うか、{制裁|せいさい}が{普通|ふつう}の{人|ひと}びとにどう{影響|えいきょう}するか、そして{交渉|こうしょう}がどうやって{行|い}き{詰|づ}まりから{抜|ぬ}け{出|だ}せるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['politik', 'internationellt'])
