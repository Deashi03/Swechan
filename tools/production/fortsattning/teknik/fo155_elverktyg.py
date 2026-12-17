import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.skruvstycke.1',
 examples=[{'sv': 'Sätt fast röret i skruvstycket innan du sågar.', 'ja': 'のこぎりで{切|き}る{前|まえ}に、パイプを{万力|まんりき}に{固定|こてい}してください。'},
  {'sv': 'Hon spände fast metallbiten i skruvstycket och började borra.', 'ja': '{彼女|かのじょ}は{金属片|きんぞくへん}を{万力|まんりき}にしっかり{固定|こてい}して、ドリルで{穴|あな}をあけ{始|はじ}めました。'}],
 explanation={
 'sv': 'Ett skruvstycke sitter fast på ett bord i verkstaden. Man vrider på ett handtag så att delarna går ihop och håller saken helt stilla, och sedan kan man såga eller borra med båda händerna. Det finns också lösa verktyg som man kan sätta fast var som helst, till exempel för att hålla ihop två brädor medan limmet torkar.',
 'ja': '{万力|まんりき}は{作業台|さぎょうだい}に{固定|こてい}されています。ハンドルを{回|まわ}すとあごが{閉|と}じて{材料|ざいりょう}をしっかり{押|お}さえるので、{両手|りょうて}でのこぎりやドリルを{使|つか}えます。{取|と}り{外|はず}しができて、どこにでも{付|つ}けられる{道具|どうぐ}もあります。たとえば、{接着剤|せっちゃくざい}が{乾|かわ}くまで{二枚|にまい}の{板|いた}を{押|お}さえておくのに{使|つか}います。'})
fix('s.bits.1',
 examples=[{'sv': 'Den här skruven behöver ett annat bits.', 'ja': 'このねじには{別|べつ}のビットが{必要|ひつよう}です。'},
  {'sv': 'Alla bits ligger i en liten låda bredvid skruvdragaren.', 'ja': 'ビットは{全部|ぜんぶ}、{電動|でんどう}ドライバーの{横|よこ}の{小|ちい}さな{箱|はこ}に{入|はい}っています。'}],
 explanation={
 'sv': 'Ett bits är en liten metallbit med en spets som passar skruvens huvud, till exempel ett kors eller ett rakt spår. Man köper ofta många olika bits på en gång. Ordet har samma form i singular och plural: ett bits, flera bits. En borr gör hål, medan ett bits bara vrider skruven.',
 'ja': 'ビットは、ねじの{頭|あたま}に{合|あ}う{先端|せんたん}のついた{小|ちい}さな{金属|きんぞく}の{部品|ぶひん}です。プラスやマイナスなどがあります。いろいろなビットを{一度|いちど}にまとめて{買|か}うことがよくあります。{単数|たんすう}も{複数|ふくすう}も{同|おな}じ{形|かたち}です：ett bits（ビット{一|ひと}つ）、flera bits（{複数|ふくすう}のビット）。ドリルの{刃|は}（borr）は{穴|あな}をあけますが、ビットはねじを{回|まわ}すだけです。'})
fix('s.mätverktyg.1',
 examples=[{'sv': 'Linjal och vattenpass är vanliga mätverktyg.', 'ja': '{定規|じょうぎ}と{水準器|すいじゅんき}はよく{使|つか}われる{測定工具|そくていこうぐ}です。'}],
 usageNote={'sv': 'Mätverktyg säger man mest i verkstad och på bygge, om verktyg som man håller i handen. En termometer eller en våg kallar man sällan ett mätverktyg.',
  'ja': '「mätverktyg」は{主|おも}に{作業場|さぎょうば}や{建設現場|けんせつげんば}で、{手|て}に{持|も}って{使|つか}う{道具|どうぐ}について{言|い}います。{温度計|おんどけい}やはかりを「mätverktyg」と{呼|よ}ぶことはあまりありません。'})
reading = ('Elverktyg i verkstaden', [
 'Ett elverktyg är ett verktyg som drivs av el, antingen från ett batteri eller via en sladd från ett eluttag. Elverktyg gör arbetet snabbare än verktyg som man bara använder med handen, men de kräver också mer kunskap om säkerhet.',
 'De två vanligaste elverktygen i ett hem är borrmaskinen och skruvdragaren. Med borrmaskinen gör man hål, till exempel i en vägg. Med skruvdragaren skruvar man i och skruvar ur skruvar. Längst fram på båda maskinerna sitter en chuck. Den håller fast borren eller ett bits. Ett bits är en kort spets som passar skruvens huvud.',
 'Man startar maskinen med avtryckaren, som sitter under motorn där pekfingret ligger. Ju mer man trycker, desto snabbare går maskinen. När man släpper avtryckaren stannar den. Det är en viktig säkerhetsfunktion.',
 'Om maskinen har sladd och uttaget sitter långt bort, behöver man en förlängningssladd. Den ska inte ligga där någon kan gå på den.',
 'Elverktygen räcker inte ensamma. En sak som man ska borra i måste sitta stilla, och därför spänner man ofta fast den i ett skruvstycke. Man vrider på ett handtag tills saken sitter fast. Innan man börjar behöver man också mätverktyg, till exempel en linjal och ett vattenpass, så att hålet hamnar på rätt plats.'],
 [ch('q1', 'detail', 'Vad gör chucken på en borrmaskin?', ['Den håller fast borren', 'Den startar motorn', 'Den mäter hålet', 'Den laddar batteriet'],
     'Den håller fast borren eller ett bits.', 'チャックはドリルの{刃|は}やビットを{固定|こてい}します。'),
  tf('q2', 'detail', 'Maskinen stannar när man släpper avtryckaren.', True,
     'När man släpper avtryckaren stannar den.', 'トリガーを{離|はな}すと{機械|きかい}は{止|と}まります。'),
  ch('q3', 'usage', 'Vad behöver man om uttaget sitter långt bort?', ['En förlängningssladd', 'Ett skruvstycke', 'Ett bits', 'Ett vattenpass'],
     'Om maskinen har sladd och uttaget sitter långt bort, behöver man en förlängningssladd.', 'コンセントが{遠|とお}いときは{延長|えんちょう}コードが{必要|ひつよう}です。'),
  tf('q4', 'inference', 'Ett skruvstycke gör att man kan arbeta med båda händerna.', True,
     'En sak som man ska borra i måste sitta stilla, och därför spänner man ofta fast den i ett skruvstycke.', '{万力|まんりき}が{材料|ざいりょう}を{押|お}さえるので、{手|て}で{持|も}たなくてもよくなります。'),
  ch('q5', 'inference', 'Varför använder man mätverktyg innan man borrar?', ['För att hålet ska hamna på rätt plats', 'För att maskinen ska gå snabbare', 'För att batteriet ska räcka längre', 'För att borren ska sitta fast'],
     'Innan man börjar behöver man också mätverktyg, till exempel en linjal och ett vattenpass, så att hålet hamnar på rätt plats.', '{穴|あな}を{正|ただ}しい{位置|いち}にあけるために、{先|さき}に{測|はか}ります。')])
conv = ('Ni pratar om verktyg och om att göra saker själv hemma.',
 ['Vilka elverktyg har du använt?', 'Vad skulle du vilja bygga eller laga själv?',
  'Vad är viktigt för säkerheten när man använder elverktyg?', 'Gör man mycket själv hemma i Japan, eller ringer man hellre någon?'])
fo(155, 'elverktyg', 'Elverktyg', '{電動工具|でんどうこうぐ}',
   'Lär dig förklara hur en borrmaskin och en skruvdragare är byggda och används, och vad man behöver för att arbeta säkert och noga i verkstaden.',
   '{電動|でんどう}ドリルや{電動|でんどう}ドライバーのしくみと{使|つか}い{方|かた}、そして{作業場|さぎょうば}で{安全|あんぜん}に{正確|せいかく}に{作業|さぎょう}するために{必要|ひつよう}なものを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'verktyg'])
