import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Strömmen och säkerheten på spåret', [
 'Nästan alla tåg i Sverige går på el. Strömmen kommer från kontaktledningen, en kabel som hänger några meter över spåret. Den hålls uppe av stolpar som står längs hela järnvägen. På tågets tak sitter en strömavtagare, en arm av metall som hela tiden trycks upp mot kontaktledningen och tar ström från den, också när tåget kör fort.',
 'När tågen står still hör man ofta att det är ”fel på kontaktledningen”. Ett vanligt skäl är att ett träd har fallit över spåret i en storm och rivit ner ledningen. Det kan också hända att en strömavtagare går sönder och drar med sig kontaktledningen. Då blir ledningen ofta strömlös, och det kan ta många timmar att laga den. Man ska ändå aldrig röra en kontaktledning, även om den ser strömlös ut.',
 'För att tågen inte ska köra mot varandra styrs växlar och signaler av ett ställverk. Ställverket ser till att en signal bara visar grönt när växlarna ligger rätt och spåret är fritt. I dag styrs många ställverk med datorer från ett kontor långt bort. Ett fel i ett ställverk kan stoppa alla tåg i ett stort område.',
 'Den farligaste platsen på järnvägen är ofta plankorsningen, där en väg går över spåret utan bro. När ett tåg kommer blinkar ljus, det låter och bommar går ner över vägen. Ett tåg kan inte stanna snabbt, så man får aldrig köra över när bommarna är på väg ner. Många plankorsningar byggs därför om till broar eller tunnlar.',
 'Olyckor med tåg är ändå mycket ovanliga. Ett tåg kan spåra ur, till exempel om rälsen har gått sönder, men det händer sällan. Säkerhet handlar också om resenärerna. Nya tåg har ofta lågt insteg, så att man kan rulla in med rullstol eller barnvagn utan att gå upp några steg.'],
 [ch('q1', 'detail', 'Vad gör strömavtagaren?', ['Tar ström från kontaktledningen', 'Håller upp kontaktledningen', 'Styr växlarna', 'Stoppar bilarna vid spåret'],
     'På tågets tak sitter en strömavtagare, en arm av metall som hela tiden trycks upp mot kontaktledningen och tar ström från den, också när tåget kör fort.', 'パンタグラフは{架線|かせん}から{電気|でんき}を{取|と}ります。'),
  ch('q2', 'usage', 'Vad betyder det att ett träd river ner kontaktledningen?', ['Trädet drar ner ledningen så att den går sönder', 'Trädet växer upp till ledningen', 'Trädet ger ström till ledningen', 'Trädet håller upp ledningen'],
     'Ett vanligt skäl är att ett träd har fallit över spåret i en storm och rivit ner ledningen.', '「riva ner」は、{力|ちから}で{引|ひ}きずり{下|お}ろして{壊|こわ}すという{意味|いみ}です。'),
  tf('q3', 'inference', 'Det är säkert att röra en kontaktledning som ligger på marken.', False,
     'Man ska ändå aldrig röra en kontaktledning, även om den ser strömlös ut.', '{電気|でんき}が{来|き}ていないように{見|み}えても、{架線|かせん}には{決|けっ}して{触|さわ}ってはいけません。'),
  tf('q4', 'detail', 'Ställverket låter en signal visa grönt bara när spåret är fritt.', True,
     'Ställverket ser till att en signal bara visar grönt när växlarna ligger rätt och spåret är fritt.', '{連動装置|れんどうそうち}は、{線路|せんろ}が{空|あ}いているときだけ{信号|しんごう}を{青|あお}にします。'),
  ch('q5', 'inference', 'Varför bygger man om plankorsningar till broar eller tunnlar?', ['För att plankorsningar är farliga', 'För att tågen ska få mer ström', 'För att bommarna är dyra', 'För att tågen ska kunna spåra ur'],
     'Den farligaste platsen på järnvägen är ofta plankorsningen, där en väg går över spåret utan bro.', '{踏切|ふみきり}は{鉄道|てつどう}でいちばん{危険|きけん}な{場所|ばしょ}であることが{多|おお}いからです。')])
conv = ('Ni pratar om tåg, förseningar och säkerhet.',
 ['Har ditt tåg någon gång stått still på grund av fel på kontaktledningen?', 'Finns det plankorsningar där du bor? Känns de säkra?',
  'Hur lätt är det att ta sig in i tåg och bussar med rullstol eller barnvagn där du bor?', 'Hur skiljer sig tågen i Sverige från tågen i Japan?'])
fd(372, 'el-och-sakerhet-pa-jarnvagen', 'El och säkerhet på järnvägen', '{鉄道|てつどう}の{電気|でんき}と{安全|あんぜん}',
   'Lär dig förklara hur tågen får sin ström, varför de ibland står still och hur man gör järnvägen säker.',
   '{列車|れっしゃ}がどのように{電気|でんき}を{得|え}ているか、なぜときどき{止|と}まってしまうのか、そして{鉄道|てつどう}をどう{安全|あんぜん}にしているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['järnväg', 'el', 'säkerhet'])
