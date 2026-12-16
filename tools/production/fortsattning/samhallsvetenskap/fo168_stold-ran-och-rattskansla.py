import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
reading = ('Att stjäla och att straffa', [
 'Varje brott har ett namn i lagen, en brottsrubricering. Polisen väljer en brottsrubricering när någon gör en anmälan, men den kan ändras senare. Det finns många olika brott som handlar om att stjäla.',
 'Den vanligaste är stöld, alltså när någon tar något som tillhör en annan person och behåller det. Om det man tar inte är värt så mycket, till exempel en vara i en butik, kallas det i vardagen snatteri. Inbrott betyder att någon tar sig in i ett hus, en lägenhet eller en bil för att stjäla. Ett rån är allvarligare: då tar någon något från en person med våld eller genom att säga att hen ska skada den andra.',
 'Brott som dessa väcker starka känslor. Den som har drabbats av ett inbrott kan känna sig otrygg i sitt eget hem. Ibland vill människor ta hämnd. Men i en rättsstat är hämnd aldrig tillåten. Det är bara staten, genom domstolarna, som får straffa.',
 'En gammal tanke om straff är vedergällning: den som har fått andra att lida ska själv få lida. I dag säger man hellre att straffet ska passa brottet. Ändå händer det att ett straff går emot många människors rättskänsla, till exempel när det känns för milt.',
 'Domstolen måste ändå döma efter lagen, inte efter känslor. Ett annat mål är att den dömde inte ska återfalla i brott. Därför är det viktigt att fråga vad som får en person att sluta stjäla.'],
 [ch('q1', 'detail', 'Vad är en brottsrubricering?', ['Det namn ett brott har i lagen', 'Ett straff för stöld', 'En anmälan till polisen', 'En känsla av vad som är rätt'],
     'Varje brott har ett namn i lagen, en brottsrubricering.', '{法律|ほうりつ}の{中|なか}での{犯罪|はんざい}の{名前|なまえ}を{罪名|ざいめい}と{言|い}います。'),
  ch('q2', 'usage', 'Vad kallas det när någon tar sig in i en lägenhet för att stjäla?', ['Inbrott', 'Snatteri', 'Rån', 'Hämnd'],
     'Inbrott betyder att någon tar sig in i ett hus, en lägenhet eller en bil för att stjäla.', '{盗|ぬす}むために{家|いえ}などに{入|はい}り{込|こ}むことを「inbrott（{侵入盗|しんにゅうとう}）」と{言|い}います。'),
  tf('q3', 'inference', 'Den som tar en mobil från någon och säger att han ska skada henne gör ett rån.', True,
     'Ett rån är allvarligare: då tar någon något från en person med våld eller genom att säga att hen ska skada den andra.', '{脅|おど}して{物|もの}を{取|と}るのは{強盗|ごうとう}です。'),
  tf('q4', 'detail', 'I en rättsstat får den som har drabbats av ett brott ta hämnd.', False,
     'Men i en rättsstat är hämnd aldrig tillåten.', '{法治国家|ほうちこっか}では{復讐|ふくしゅう}は{決|けっ}して{認|みと}められません。'),
  ch('q5', 'inference', 'Vad betyder det att ett straff går emot människors rättskänsla?', ['Många tycker att straffet inte är rättvist', 'Straffet följer inte lagen', 'Den dömde återfaller i brott', 'Domstolen har valt fel brottsrubricering'],
     'Ändå händer det att ett straff går emot många människors rättskänsla, till exempel när det känns för milt.', '{多|おお}くの{人|ひと}がその{刑|けい}を{公正|こうせい}ではないと{感|かん}じるという{意味|いみ}です。')])
conv = ('Ni diskuterar ett fall där straffet för ett rån kändes för milt för många.',
 ['Hur skulle du känna dig om någon gjorde inbrott hos dig?', 'Ska domstolen ta hänsyn till människors rättskänsla?',
  'Varför tror du att vissa personer återfaller i brott?', 'Vad är skillnaden mellan rättvisa och hämnd?'])
fo(168, 'stold-ran-och-rattskansla', 'Stöld, rån och rättskänsla', '{窃盗|せっとう}・{強盗|ごうとう}・{正義感|せいぎかん}',
   'Lär dig skilja mellan olika brott där någon stjäl och diskutera vad ett rättvist straff är.',
   '{盗|ぬす}みに{関|かん}するさまざまな{犯罪|はんざい}を{区別|くべつ}し、{公正|こうせい}な{刑罰|けいばつ}とは{何|なに}かを{話|はな}し{合|あ}えるようになります。',
   'B2', reading, conv, tags=['juridik', 'brott'])
