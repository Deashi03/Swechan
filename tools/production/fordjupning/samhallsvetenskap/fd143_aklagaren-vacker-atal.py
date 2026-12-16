import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.videolänk.1', examples=[
 {'sv': 'Vittnet hördes via videolänk från Malmö.', 'ja': '{証人|しょうにん}はマルメからビデオリンクで{証言|しょうげん}しました。'},
 {'sv': 'I dag hålls många möten via videolänk.', 'ja': '{今|いま}では、{多|おお}くの{会議|かいぎ}がビデオリンクで{行|おこな}われています。'}])
fix('s.åtal.1', explanation={
 'sv': 'Ett åtal betyder att åklagaren formellt för ett mål till domstol. Det är först efter åtalet som den som är misstänkt kallas den tilltalade. Om domstolen inte tycker att åklagaren har visat att personen är skyldig, säger man att den tilltalade frias.',
 'ja': '「åtal」は、{検察官|けんさつかん}が{正式|せいしき}に{事件|じけん}を{裁判所|さいばんしょ}に{持|も}ち{込|こ}むことです。{起訴|きそ}されてはじめて、{容疑者|ようぎしゃ}は「den tilltalade（{被告人|ひこくにん}）」と{呼|よ}ばれます。{裁判所|さいばんしょ}が{有罪|ゆうざい}の{証明|しょうめい}が{十分|じゅうぶん}でないと{判断|はんだん}したときは、{被告人|ひこくにん}は{無罪|むざい}になります。'})
fix('s.väcka-åtal.1', defSv='Formellt ta ett mål till domstol mot en person som är misstänkt för ett brott.', examples=[
 {'sv': 'Åklagaren väckte åtal mot de två kvinnorna i går.', 'ja': '{検察官|けんさつかん}は{昨日|きのう}、{二人|ふたり}の{女性|じょせい}を{起訴|きそ}しました。'},
 {'sv': 'Om åtal inte väcks i tid måste den som är misstänkt släppas.', 'ja': '{期限|きげん}までに{起訴|きそ}されなければ、{容疑者|ようぎしゃ}は{釈放|しゃくほう}されなければなりません。'}])
fix('s.tillräckliga-skäl.1', explanation={
 'sv': 'Tillräckliga skäl för åtal betyder att åklagaren tror att bevisen räcker för att domstolen ska döma den som är misstänkt. Om det inte finns tillräckliga skäl, läggs utredningen ner. Uttrycket används också i andra formella texter.',
 'ja': '「tillräckliga skäl för åtal（{起訴|きそ}に{十分|じゅうぶん}な{理由|りゆう}）」とは、{裁判所|さいばんしょ}が{容疑者|ようぎしゃ}を{有罪|ゆうざい}にするのに{証拠|しょうこ}が{足|た}りると{検察官|けんさつかん}が{考|かんが}えることです。{十分|じゅうぶん}な{理由|りゆう}がなければ、{捜査|そうさ}は{打|う}ち{切|き}られます。ほかのかたい{文章|ぶんしょう}でも{使|つか}われます。'})
fix('s.åtalsunderlåtelse.1', defSv='När en åklagare bestämmer att inte åtala, fast personen har gjort det som han eller hon är misstänkt för, till exempel för att det är ett litet brott.', explanation={
 'sv': 'Vid åtalsunderlåtelse står det klart att personen har gjort det som han eller hon är misstänkt för, men åklagaren väljer att inte väcka åtal. Det kan hända om det är ett litet brott, eller om personen redan ska dömas för något större. Polisen sparar ändå uppgiften om åtalsunderlåtelsen.',
 'ja': '「åtalsunderlåtelse」では、その{人|ひと}が{犯罪|はんざい}をしたことは{明|あき}らかですが、{検察官|けんさつかん}は{起訴|きそ}しないことを{選|えら}びます。{犯罪|はんざい}が{軽|かる}い{場合|ばあい}や、もっと{重|おも}い{罪|つみ}ですでに{裁|さば}かれる{場合|ばあい}などです。それでも、{起訴猶予|きそゆうよ}は{警察|けいさつ}の{記録|きろく}に{残|のこ}ります。'})
reading = ('Från utredning till rättegång', [
 'När polisen har utrett ett brott går ärendet till en åklagare. Åklagaren ska bestämma om det finns tillräckliga skäl för åtal. Det betyder att bevisen är så starka att åklagaren tror att domstolen kommer att döma personen.',
 'I Sverige har åklagare åtalsplikt. Om bevisen räcker, måste åklagaren åtala, även om fallet är svårt eller tar lång tid. I Japan är reglerna annorlunda, och där får åklagaren oftare välja. Men även i Sverige finns det undantag. Vid ett litet brott kan åklagaren besluta om åtalsunderlåtelse. Då står det klart att personen har gjort brottet, men det blir ingen rättegång.',
 'Om åklagaren väcker åtal skickar hon eller han ett brev till tingsrätten. Den viktigaste delen är gärningsbeskrivningen. Där står vad den tilltalade ska ha gjort, när och var. Domstolen får bara döma för det som står i gärningsbeskrivningen, så den måste vara noga skriven.',
 'Ofta gäller ett åtal flera brott. Då delas det upp i åtalspunkter, en för varje brott. Domstolen prövar varje åtalspunkt för sig. En person kan alltså bli dömd för stöld på den första punkten men friad på den andra.',
 'Till rättegången kallas den tilltalade, målsäganden och vittnen. Om någon uteblir utan giltigt skäl kan rättegången behöva skjutas upp. Rätten kan då besluta att polisen ska hämta personen nästa gång. Ett vittne som bor långt bort kan i stället höras via videolänk. Det kan också hjälpa en målsägande som är rädd för att möta den tilltalade i rättssalen.'],
 [ch('q1', 'detail', 'Vad står i gärningsbeskrivningen?', ['Vad den tilltalade ska ha gjort, när och var', 'Vilket straff den tilltalade ska få', 'Vilka vittnen som ska höras', 'Hur lång tid rättegången tar'],
     'Där står vad den tilltalade ska ha gjort, när och var.', 'そこには、{被告人|ひこくにん}が{何|なに}を、いつ、どこでしたとされるかが{書|か}かれています。'),
  tf('q2', 'detail', 'En svensk åklagare får själv välja bort ett fall för att det är svårt.', False,
     'Om bevisen räcker, måste åklagaren åtala, även om fallet är svårt eller tar lång tid.', '{証拠|しょうこ}が{十分|じゅうぶん}なら、{事件|じけん}が{難|むずか}しくても{時間|じかん}がかかっても、{検察官|けんさつかん}は{起訴|きそ}しなければなりません。'),
  ch('q3', 'usage', 'Ett vittne kom inte till rättegången, fast hon var kallad. Vilket verb passar?', ['Utebli', 'Åtala', 'Fria', 'Höras'],
     'Om någon uteblir utan giltigt skäl kan rättegången behöva skjutas upp.', '{呼|よ}ばれたのに{来|こ}ないことを「utebli」と{言|い}います。'),
  tf('q4', 'inference', 'En person kan bli dömd för ett brott i ett åtal men inte för ett annat i samma åtal.', True,
     'En person kan alltså bli dömd för stöld på den första punkten men friad på den andra.', '{一|ひと}つ{目|め}の{訴因|そいん}では{窃盗|せっとう}で{有罪|ゆうざい}、{二|ふた}つ{目|め}では{無罪|むざい}になることがあります。'),
  ch('q5', 'inference', 'Varför kan videolänk vara bra för en målsägande?', ['Hon slipper sitta i samma rum som den tilltalade', 'Rättegången blir kortare', 'Hon slipper svara på frågor', 'Domstolen får fler bevis'],
     'Det kan också hjälpa en målsägande som är rädd för att möta den tilltalade i rättssalen.', '{法廷|ほうてい}で{被告人|ひこくにん}と{顔|かお}を{合|あ}わせるのが{怖|こわ}い{被害者|ひがいしゃ}にも{役立|やくだ}ちます。')])
conv = ('Ni jämför hur åtal fungerar i Sverige och i Japan.',
 ['Är det bra att åklagare har åtalsplikt, eller bör de få välja själva?', 'När tycker du att åtalsunderlåtelse är rimligt?',
  'Skulle du vilja vittna via videolänk eller i rättssalen? Varför?', 'Vad vet du om hur en rättegång går till i Japan?'])
fd(143, 'aklagaren-vacker-atal', 'Åklagaren väcker åtal', '{検察官|けんさつかん}による{起訴|きそ}',
   'Lär dig förstå hur en åklagare bestämmer om ett fall ska till domstol och hur ett åtal är uppbyggt, och följa vad som händer vid rättegången.',
   '{検察官|けんさつかん}が{事件|じけん}を{裁判|さいばん}にかけるかどうかをどう{決|き}めるか、{起訴|きそ}がどのように{組|く}み{立|た}てられているかを{理解|りかい}し、{裁判|さいばん}で{何|なに}が{起|お}きるかを{追|お}えるようになります。',
   'C1', reading, conv, tags=['samhälle', 'rättsväsende'])
