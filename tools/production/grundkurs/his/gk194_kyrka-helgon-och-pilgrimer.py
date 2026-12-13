import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Etapp 6: "bibliotek" lärs inte ut före modulen; örtagården kommer i tiomodul 200.
fix('s.handskrift.1', examples=[
    {'sv': 'Museet har en handskrift från 1300-talet.', 'ja': 'その{博物館|はくぶつかん}には1300{年代|ねんだい}の{写本|しゃほん}があります。'},
    {'sv': 'Munkarna arbetade i flera år med samma handskrift.', 'ja': '{修道士|しゅうどうし}たちは、{同|おな}じ{写本|しゃほん}に{何年|なんねん}もかけて{取|と}り{組|く}みました。'}])

reading = ('Kyrka, helgon och pilgrimer', [
 'Under medeltiden hade kyrkan mycket stor makt i samhället. Nästan alla människor i västra Europa trodde på samma Gud och gick till mässan på söndagarna. Mässan hölls på latin, som de flesta inte förstod. I varje stort område fanns en biskop, och han hade sin domkyrka i en stad, till exempel i Uppsala eller Lund.',
 'Kyrkan behövde pengar. Därför betalade bönderna tionde, alltså en tiondel av sin skörd. Kyrkan fick också jord av kungar och adelsmän, som hoppades att det skulle hjälpa dem att komma till himlen.',
 'Klostren var viktiga för kunskapen. Böcker trycktes inte än, så munkarna skrev av gamla texter för hand. Det tog lång tid, och en bok var mycket dyr. Många handskrifter från den tiden finns kvar i dag.',
 'Människorna trodde att helgonen kunde hjälpa dem, till exempel när de var sjuka. Ett helgon var en person som hade levt ett mycket heligt liv. Ett av Sveriges mest kända helgon är kung Erik, som dog år 1160.',
 'Många gjorde en vallfärd till en helig plats, till exempel en kyrka där ett helgon låg i en grav. Pilgrimerna gick ibland i flera veckor. Många svenska pilgrimer gick till domkyrkan i Trondheim i Norge. Där låg en kung från Norge som också var ett helgon.'],
 [ch('q1', 'detail', 'Vad var tionde?', ['En tiondel av skörden som bönderna gav till kyrkan', 'En mässa på latin', 'En bok som var skriven för hand', 'En resa till en helig plats'],
     'Därför betalade bönderna tionde, alltså en tiondel av sin skörd.', '{農民|のうみん}たちは{収穫|しゅうかく}の{十分|じゅうぶん}の{一|いち}を{教会|きょうかい}に{納|おさ}めました。これが{十分|じゅうぶん}の{一税|いちぜい}です。'),
  tf('q2', 'detail', 'De flesta förstod språket i mässan.', False,
     'Mässan hölls på latin, som de flesta inte förstod.', 'ミサはラテン{語|ご}で{行|おこな}われ、ほとんどの{人|ひと}には{理解|りかい}できませんでした。'),
  ch('q3', 'usage', 'Vilket uttryck passar? ”Munkarna … gamla texter för hand.”', ['skrev av', 'betalade', 'gick till', 'byggde'],
     'Böcker trycktes inte än, så munkarna skrev av gamla texter för hand.', '{文章|ぶんしょう}をそのまま{書|か}き{写|うつ}すことは「skriva av（{書|か}き{写|うつ}す）」です。'),
  ch('q4', 'inference', 'Varför var böcker mycket dyra under medeltiden?', ['Man måste skriva av dem för hand', 'De var skrivna på latin', 'Kyrkan tog tionde på dem', 'Bara biskopar fick läsa dem'],
     'Det tog lång tid, och en bok var mycket dyr.', '{本|ほん}はまだ{印刷|いんさつ}されておらず、{手|て}で{書|か}き{写|うつ}すのに{長|なが}い{時間|じかん}がかかったので、とても{高価|こうか}でした。'),
  tf('q5', 'inference', 'Pilgrimerna reste ofta en lång väg.', True,
     'Pilgrimerna gick ibland i flera veckor.', '{巡礼者|じゅんれいしゃ}は{何週間|なんしゅうかん}も{歩|ある}くことがありました。')])
conv = ('Ni pratar om religion och kyrkan förr och i dag.',
 ['Har du besökt en domkyrka eller ett stort tempel? Hur kändes det?', 'Finns det platser i Japan dit människor gör vallfärder?',
  'Varför tror du att människorna under medeltiden bad till helgonen?', 'Skulle du vilja gå en lång väg som en pilgrim? Varför eller varför inte?'])
gk(194, 'kyrka-helgon-och-pilgrimer', 'Kyrka, helgon och pilgrimer', '{教会|きょうかい}・{聖人|せいじん}・{巡礼者|じゅんれいしゃ}',
   'Lär dig hur kyrkan var ordnad under medeltiden, hur den fick sina pengar, hur böcker gjordes innan man kunde trycka dem och varför människor gick långa vägar till heliga platser.',
   '{中世|ちゅうせい}の{教会|きょうかい}がどのように{組織|そしき}され、どのようにお{金|かね}を{得|え}ていたか、{印刷|いんさつ}ができる{前|まえ}に{本|ほん}がどのように{作|つく}られたか、そしてなぜ{人々|ひとびと}が{長|なが}い{道|みち}のりを{歩|ある}いて{聖地|せいち}へ{向|む}かったかを{学|まな}びます。',
   'B1', reading, conv, tags=['historia', 'medeltiden', 'religion'],
   factSources=[('Erik den helige, svensk kung, dog år 1160 och blev Sveriges skyddshelgon.', 'Nationalencyklopedin, ”Erik den helige”', 'aldrig'),
                ('Nidarosdomen i Trondheim med Olav den heliges grav var ett stort mål för pilgrimer från Norden under medeltiden.', 'Nationalencyklopedin, ”Nidarosdomen”, ”Olav den helige”', 'aldrig')])
