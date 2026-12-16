import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.strafföreläggande.1', defSv='Ett straff, oftast böter, som åklagaren bestämmer utan rättegång, om den som är misstänkt godkänner det.', explanation={
 'sv': 'För enklare brott kan åklagaren skicka ett strafföreläggande i stället för att väcka åtal. Om den som är misstänkt godkänner det gäller det som en dom, och det blir ingen rättegång. Om personen inte godkänner kan åklagaren väcka åtal i stället.',
 'ja': '{比較的|ひかくてき}{軽|かる}い{犯罪|はんざい}では、{検察官|けんさつかん}は{起訴|きそ}する{代|か}わりに{略式命令|りゃくしきめいれい}を{送|おく}ることができます。{容疑者|ようぎしゃ}がそれを{受|う}け{入|い}れると{判決|はんけつ}と{同|おな}じ{効力|こうりょく}を{持|も}ち、{裁判|さいばん}は{開|ひら}かれません。{受|う}け{入|い}れない{場合|ばあい}は、{検察官|けんさつかん}が{代|か}わりに{起訴|きそ}することができます。'})
reading = ('En dag i tingsrätten', [
 'Inte alla brott leder till en rättegång. För ett enklare brott, som en liten stöld, kan åklagaren skicka ett strafföreläggande, oftast böter. Om personen godkänner det gäller det som en dom. Annars väcker åklagaren åtal, och tingsrätten skickar en stämning till den tilltalade.',
 'I stämningen står vad åtalet gäller. Den tilltalade får också en frist, till exempel två veckor, för att svara skriftligt. Hon eller han kan erkänna eller förneka brottet. Om åtalet även gäller ett krav på pengar till målsäganden, kan den tilltalade bestrida kravet.',
 'Den viktigaste delen av rättegången är huvudförhandlingen. Den börjar med att åklagaren håller en sakframställning. Där berättar åklagaren vad som har hänt och vilka bevis som ska läggas fram. Sedan får försvaret säga hur den tilltalade ser på saken. Sakframställningen är inte själv ett bevis, utan en sorts karta över målet.',
 'Därefter hörs vittnena. Varje vittne måste först avlägga ed, alltså lova att säga hur det verkligen var. Först kommer huvudförhöret, där den part som har kallat vittnet ställer frågor och vittnet berättar med egna ord. Sedan kommer motförhöret, där den andra parten frågar. Syftet är ofta att se om berättelsen håller.',
 'De flesta rättegångar i Sverige är öppna, och vem som helst får sitta och lyssna. Men om känsliga uppgifter om till exempel ett barn ska tas upp, kan delar av förhandlingen hållas inför stängda dörrar. Domstolen får bara grunda sin dom på det som har kommit fram under huvudförhandlingen.'],
 [ch('q1', 'detail', 'Vem håller den första sakframställningen?', ['Åklagaren', 'Den tilltalade', 'Ett vittne', 'Målsäganden'],
     'Den börjar med att åklagaren håller en sakframställning.', '{公判|こうはん}は{検察官|けんさつかん}の{冒頭陳述|ぼうとうちんじゅつ}から{始|はじ}まります。'),
  tf('q2', 'detail', 'Ett vittne ska avlägga ed innan det hörs.', True,
     'Varje vittne måste först avlägga ed, alltså lova att säga hur det verkligen var.', '{証人|しょうにん}はまず、{本当|ほんとう}にあったとおりに{話|はな}すと{宣誓|せんせい}しなければなりません。'),
  ch('q3', 'usage', 'Den tilltalade säger att hon inte ska betala de pengar som målsäganden kräver. Vad gör hon med kravet?', ['Bestrider det', 'Godkänner det', 'Åtalar det', 'Ger det en frist'],
     'Om åtalet även gäller ett krav på pengar till målsäganden, kan den tilltalade bestrida kravet.', 'お{金|かね}の{請求|せいきゅう}に{同意|どうい}しないことを「bestrida kravet」と{言|い}います。'),
  tf('q4', 'inference', 'Den som godkänner ett strafföreläggande behöver inte gå till rättegång.', True,
     'Om personen godkänner det gäller det som en dom.', '{略式命令|りゃくしきめいれい}を{受|う}け{入|い}れると{判決|はんけつ}と{同|おな}じになるので、{裁判|さいばん}は{必要|ひつよう}ありません。'),
  ch('q5', 'inference', 'Varför kan en del av förhandlingen hållas inför stängda dörrar?', ['För att skydda känsliga uppgifter', 'För att rättegången ska gå snabbare', 'För att vittnena inte har avlagt ed', 'För att åklagaren vill det'],
     'Men om känsliga uppgifter om till exempel ett barn ska tas upp, kan delar av förhandlingen hållas inför stängda dörrar.', '{子|こ}どもなどについての{繊細|せんさい}な{情報|じょうほう}を{扱|あつか}うときは、{審理|しんり}の{一部|いちぶ}を{非公開|ひこうかい}にできます。')])
conv = ('Ni pratar om hur en rättegång går till.',
 ['Har du någon gång sett en rättegång, i verkligheten eller på film? Hur gick den till?', 'Varför tror du att vittnen måste avlägga ed?',
  'Är det bra att de flesta rättegångar är öppna för alla? Varför?', 'Vad är svårast för ett vittne: huvudförhöret eller motförhöret?'])
fd(147, 'huvudforhandling', 'Huvudförhandling', '{公判|こうはん}',
   'Lär dig följa en rättegång från stämningen till huvudförhandlingen och förstå vad som händer när parter och vittnen hörs.',
   '{召喚状|しょうかんじょう}から{公判|こうはん}までの{裁判|さいばん}の{流|なが}れを{追|お}い、{当事者|とうじしゃ}や{証人|しょうにん}が{話|はなし}を{聞|き}かれるときに{何|なに}が{起|お}きるかを{理解|りかい}できるようになります。',
   'C1', reading, conv, tags=['samhälle', 'rättsväsende'])
