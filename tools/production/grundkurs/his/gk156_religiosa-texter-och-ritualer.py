import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Etapp 6: "helgon", "dikt" och "pump" lärs inte ut före modulen. vers.3 och liknelse.1 är andra betydelser av modulens uppslagsord.
fix('s.vers.3', examples=[
    {'sv': 'Texten har bara fyra verser.', 'ja': 'その{文章|ぶんしょう}はたった4{行|ぎょう}しかありません。'},
    {'sv': 'Förr skrevs även teater på vers.', 'ja': '{昔|むかし}は{演劇|えんげき}も{韻文|いんぶん}で{書|か}かれていました。'}])
fix('s.legend.1', examples=[{'sv': 'Det finns många legender om stadens första kung.', 'ja': 'その{町|まち}の{最初|さいしょ}の{王|おう}については、たくさんの{伝説|でんせつ}があります。'}],
    explanation={'sv': 'En legend är en gammal berättelse som man har berättat länge. Ofta handlar den om kända människor och om saker som är svåra att tro. Man vet inte om den är sann.',
                 'ja': '「legend」は{長|なが}い{間|あいだ}{語|かた}り{継|つ}がれてきた{古|ふる}い{物語|ものがたり}です。{有名|ゆうめい}な{人|ひと}について、{信|しん}じがたい{出来事|できごと}を{語|かた}るものが{多|おお}く、{本当|ほんとう}かどうかはわかりません。'})
fix('s.liknelse.1', defSv='När man förklarar något genom att säga att det är som något annat, till exempel att hjärtat är som en motor.',
    defJa='「{心臓|しんぞう}はエンジンのようだ」のように、ほかのものにたとえて{何|なに}かを{説明|せつめい}すること。',
    explanation={'sv': 'En liknelse jämför två saker med orden som eller likt. Hjärtat är som en motor, och minnet är som en hylla. Liknelser hjälper oss att förstå något nytt genom något som vi redan känner till. De är vanliga både i undervisning och i böcker.',
                 'ja': '「liknelse」は、「som」や「likt」（〜のように）を{使|つか}って{二|ふた}つのものを{比|くら}べる{表現|ひょうげん}です。「{心臓|しんぞう}はエンジンのようだ」「{記憶|きおく}は{棚|たな}のようだ」などがその{例|れい}です。すでに{知|し}っているものを{通|とお}して{新|あたら}しいことを{理解|りかい}する{助|たす}けになります。{授業|じゅぎょう}でも{本|ほん}でもよく{使|つか}われます。'})

reading = ('Religiösa texter och ritualer', [
 'Många heliga skrifter levde först i en muntlig tradition. Först senare började man skriva ner dem, ofta på gamla språk som få talar i dag. Den första texten kallas urtexten. De flesta troende läser i dag en översättning, men forskare jämför gärna översättningen med urtexten.',
 'En helig skrift är ofta delad i kapitel och verser. Varje vers har ett nummer, så att det är lätt att hitta en viss mening. Texterna innehåller till exempel regler, sånger, legender och liknelser. En liknelse är en kort berättelse om vanliga saker, som en bonde eller ett får, men den lär ut något om tro eller om hur man ska leva.',
 'Människor läser samma text på olika sätt. En del menar att man ska läsa texten bokstavligt, alltså att varje ord betyder exakt det som står. Andra ser många berättelser som bilder för något annat.',
 'Religion är inte bara texter utan också handlingar. En ritual är en handling som man gör på ett bestämt sätt, till exempel att tända ett ljus eller tvätta händerna innan man ber. En ceremoni är något högtidligt som görs i en bestämd ordning, till exempel ett bröllop eller en begravning.',
 'Ofta förrättar en präst eller en annan religiös ledare ceremonin. Då bär hen ibland särskilda rituella kläder. Ritualerna har ofta gjorts på samma sätt i hundratals år, och för många troende är det just det som gör dem viktiga.'],
 [ch('q1', 'detail', 'Vad kallas den första texten, på det språk som den skrevs på?', ['Urtexten', 'En vers', 'En legend', 'En liknelse'],
     'Den första texten kallas urtexten.', '{最初|さいしょ}に{書|か}かれた{文章|ぶんしょう}は「urtext（{原典|げんてん}）」と{呼|よ}ばれます。'),
  tf('q2', 'detail', 'En vers i en helig skrift har ett nummer.', True,
     'Varje vers har ett nummer, så att det är lätt att hitta en viss mening.', 'どの{節|せつ}にも{番号|ばんごう}があるので、ある{文|ぶん}を{簡単|かんたん}に{見|み}つけられます。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Hon läser texten …, alltså precis som orden säger.”', ['bokstavligt', 'rituellt', 'muntligt', 'fritt'],
     'En del menar att man ska läsa texten bokstavligt, alltså att varje ord betyder exakt det som står.', 'ことばのとおりに{読|よ}むことは「bokstavligt（{文字通|もじどお}りに）」{読|よ}むと{言|い}います。'),
  tf('q4', 'inference', 'Alla troende läser de heliga skrifterna på samma sätt.', False,
     'Människor läser samma text på olika sätt.', '{同|おな}じ{文章|ぶんしょう}でも、{人|ひと}によって{読|よ}み{方|かた}が{違|ちが}います。'),
  ch('q5', 'inference', 'Varför är ritualerna viktiga för många troende, enligt texten?', ['De har gjorts på samma sätt i hundratals år', 'De är nya och moderna', 'De är roliga', 'De görs bara en gång'],
     'Ritualerna har ofta gjorts på samma sätt i hundratals år, och för många troende är det just det som gör dem viktiga.', '{儀式|ぎしき}は{何百年|なんびゃくねん}も{同|おな}じやり{方|かた}で{行|おこな}われてきました。{多|おお}くの{信者|しんじゃ}にとっては、まさにそれが{大切|たいせつ}なのです。')])
conv = ('Ni pratar om religiösa texter och ceremonier som ni känner till.',
 ['Vilka ceremonier har du varit med på, till exempel ett bröllop eller en begravning? Hur gick de till?',
  'Finns det en legend eller liknelse som du minns från din barndom?',
  'Vad tycker du: ska man läsa gamla texter bokstavligt eller inte? Varför?',
  'Vilka ritualer har du i din egen vardag?'])
gk(156, 'religiosa-texter-och-ritualer', 'Religiösa texter och ritualer', '{宗教|しゅうきょう}の{文書|ぶんしょ}と{儀式|ぎしき}',
   'Lär dig hur heliga skrifter är byggda och kan läsas på olika sätt, och hur ritualer och ceremonier går till i religioner.',
   '{聖典|せいてん}がどのように{構成|こうせい}され、どのようにさまざまな{読|よ}み{方|かた}をされるか、そして{宗教|しゅうきょう}の{儀式|ぎしき}や{式|しき}がどのように{行|おこな}われるかを{学|まな}びます。',
   'B2', reading, conv, tags=['religion', 'heliga texter', 'ritualer'])
