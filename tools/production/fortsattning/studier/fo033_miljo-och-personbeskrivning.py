import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.miljö.3', explanation={
    'sv': 'Miljön är var och när berättelsen händer: en stad, ett hus, en kall vinter eller en tid i historien. Med en miljöbeskrivning kan författaren skapa stämning, till exempel en mörk skog en kall natt.',
    'ja': '「miljö」は、{物語|ものがたり}がいつ、どこで{起|お}こるかということです。{町|まち}、{家|いえ}、{寒|さむ}い{冬|ふゆ}、{歴史|れきし}の{中|なか}のある{時代|じだい}などです。{舞台|ぶたい}を{描写|びょうしゃ}することで、{作者|さくしゃ}は{雰囲気|ふんいき}を{作|つく}れます。{例|たと}えば、{寒|さむ}い{夜|よる}の{暗|くら}い{森|もり}のように。'})
fix('s.skildra.1', explanation={
    'sv': 'Att skildra är mer levande än att bara beskriva. Man skildrar människor, miljöer och det som har hänt i böcker och filmer. I en bok om historia kan man skildra en miljö för att läsaren ska förstå hur det var att leva då.',
    'ja': '「skildra」は、ただ「beskriva（{説明|せつめい}する）」よりも{生|い}き{生|い}きとした{言葉|ことば}です。{本|ほん}や{映画|えいが}で、{人|ひと}や{環境|かんきょう}、{出来事|できごと}を{描|えが}きます。{歴史|れきし}の{本|ほん}では、{当時|とうじ}の{暮|く}らしを{読者|どくしゃ}に{理解|りかい}してもらうために、その{環境|かんきょう}を{描写|びょうしゃ}することがあります。'})
fix('s.karaktär.2', explanation={
    'sv': 'En karaktär är en person i en berättelse, oftast påhittad. Det kan också vara ett djur eller en maskin som tänker och talar. Den viktigaste karaktären kallas huvudperson.',
    'ja': '「karaktär」は{物語|ものがたり}の{登場人物|とうじょうじんぶつ}で、たいていは{作|つく}られた{人物|じんぶつ}です。{考|かんが}えたり{話|はな}したりする{動物|どうぶつ}や{機械|きかい}のこともあります。いちばん{大切|たいせつ}な{登場人物|とうじょうじんぶつ}は「huvudperson（{主人公|しゅじんこう}）」と{呼|よ}びます。'})
fix('s.stämning.1',
    defSv='Ett formellt brev från en domstol om att någon kräver något av en person eller vill att hon ska dömas, och att hon måste svara.',
    defJa='{誰|だれ}かがある{人|ひと}に{何|なに}かを{求|もと}めている、または{罰|ばっ}してほしいと{訴|うった}えていて、それに{答|こた}えなければならないことを{知|し}らせる、{裁判所|さいばんしょ}からの{正式|せいしき}な{書類|しょるい}。',
    examples=[{'sv': 'Han fick en stämning från domstolen.', 'ja': '{彼|かれ}は{裁判所|さいばんしょ}から{召喚状|しょうかんじょう}を{受|う}け{取|と}りました。'},
              {'sv': 'Företaget har fått en stämning från en tidigare kund.', 'ja': 'その{会社|かいしゃ}は、{以前|いぜん}の{顧客|こきゃく}から{訴|うった}えられました。'}])
fix('s.ödesdiger.1', explanation={
    'sv': 'Något som är ödesdigert får följder som är svåra eller omöjliga att ändra, nästan alltid på ett dåligt sätt. Ordet är formellt och används i nyheter, historia och böcker. Avgörande kan vara både bra och dåligt, men ödesdiger är nästan alltid negativt.',
    'ja': '「ödesdiger」なことは、{変|か}えるのが{難|むずか}しい、または{不可能|ふかのう}な{結果|けっか}をもたらし、それはほとんどいつも{悪|わる}い{結果|けっか}です。かたい{言葉|ことば}で、ニュースや{歴史|れきし}、{本|ほん}で{使|つか}われます。「avgörande（{決定的|けっていてき}な）」はよい{意味|いみ}にも{悪|わる}い{意味|いみ}にもなりますが、「ödesdiger」はほとんどいつも{否定的|ひていてき}です。'})
reading = ('Att beskriva miljöer och människor', [
 'När man återberättar en bok för någon börjar man ofta med var och när den utspelar sig. Det kallas berättelsens miljö. Miljön kan vara en storstad i dag, en liten by i norra Sverige för hundra år sedan eller en plats som inte finns på riktigt.',
 'En bra författare skildrar miljön så att läsaren kan se den framför sig. Hon väljer några detaljer som säger mycket, till exempel ljudet av regn mot ett fönster eller lukten av kaffe i ett kallt kök. Detaljerna skapar stämning. Samma kök kan kännas tryggt eller farligt, beroende på vilka detaljer författaren väljer.',
 'Lika viktigt är att beskriva människorna. Varje karaktär behöver en egen personlighet. Läsaren ska förstå om en person är blyg eller modig, snäll eller elak. Ofta visar författaren det genom vad personen gör och säger, i stället för att skriva det rakt ut.',
 'Huvudpersonen är den som berättelsen mest handlar om. Ofta ser vi allt genom hennes eller hans ögon. Många berättelser bygger på ett ödesdigert beslut som huvudpersonen fattar, till exempel att lämna sin familj eller att ljuga för en vän. Läsaren förstår att det beslutet kommer att förändra allt.',
 'När du själv skriver kan du börja med en plats som du känner väl. Välj tre detaljer och en känsla, och låt sedan en person komma in i miljön.'],
 [ch('q1', 'detail', 'Vad börjar man ofta med när man återberättar en bok?', ['Var och när den utspelar sig', 'Hur den slutar', 'Vad författaren heter', 'Hur många sidor den har'],
     'När man återberättar en bok för någon börjar man ofta med var och när den utspelar sig.', '{本|ほん}の{内容|ないよう}を{人|ひと}に{話|はな}すときは、たいてい{物語|ものがたり}がどこで、いつ{起|お}こるかから{始|はじ}めます。'),
  tf('q2', 'detail', 'Detaljerna i en beskrivning kan skapa stämning.', True,
     'Detaljerna skapar stämning.', '{細部|さいぶ}の{描写|びょうしゃ}が{雰囲気|ふんいき}を{作|つく}ります。'),
  ch('q3', 'usage', 'Vilket ord passar? Den person som berättelsen mest handlar om är …', ['huvudpersonen', 'miljön', 'stämningen', 'detaljen'],
     'Huvudpersonen är den som berättelsen mest handlar om.', '{物語|ものがたり}がいちばん{多|おお}く{扱|あつか}う{人物|じんぶつ}は「huvudperson（{主人公|しゅじんこう}）」です。'),
  tf('q4', 'inference', 'Enligt texten skriver en bra författare alltid rakt ut hur en person är.', False,
     'Ofta visar författaren det genom vad personen gör och säger, i stället för att skriva det rakt ut.', '{作者|さくしゃ}はたいてい、はっきり{書|か}くのではなく、{人物|じんぶつ}の{行動|こうどう}や{言葉|ことば}を{通|とお}してその{性格|せいかく}を{見|み}せます。'),
  ch('q5', 'inference', 'Varför kallas huvudpersonens beslut ödesdigert i texten?', ['Det kommer att förändra allt', 'Det är lätt att ändra', 'Det fattas av en vän', 'Det gör läsaren glad'],
     'Läsaren förstår att det beslutet kommer att förändra allt.', 'その{決断|けつだん}がすべてを{変|か}えてしまうことが、{読者|どくしゃ}にはわかります。')])
conv = ('Ni berättar för varandra om en bok eller en film och beskriver miljön och personerna.',
 ['Var utspelar sig din favoritbok eller favoritfilm?', 'Vilken karaktär i en bok eller film har en personlighet som du minns särskilt väl?',
  'Vilka detaljer skulle du välja för att skildra ditt hem i Japan?', 'Har du läst en berättelse där huvudpersonen fattar ett ödesdigert beslut?'])
fo(33, 'miljo-och-personbeskrivning', 'Miljö- och personbeskrivning', '{舞台|ぶたい}と{人物|じんぶつ}の{描写|びょうしゃ}',
   'Lär dig tala om var en berättelse utspelar sig och hur en författare beskriver platser och människor, och prova att skriva en egen beskrivning.',
   '{物語|ものがたり}の{舞台|ぶたい}や、{作者|さくしゃ}が{場所|ばしょ}と{人物|じんぶつ}をどのように{描写|びょうしゃ}するかについて{話|はな}し、{自分|じぶん}でも{描写|びょうしゃ}を{書|か}いてみられるようになります。',
   'B2', reading, conv, tags=['litteratur', 'skrivande'])
