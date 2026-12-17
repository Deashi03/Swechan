import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Regler i krig och vägen till fred', [
 'Även i krig finns det regler. Enligt internationella regler måste civilbefolkningen skyddas: man får inte angripa vanliga människor, sjukhus eller skolor, och fångar ska behandlas väl. Den som bryter mot reglerna kan dömas för krigsbrott, både i sitt eget land och i en internationell domstol.',
 'Tanken att krig ska ha regler kommer delvis från liberalismen. Liberalism är en ideologi där individens frihet och rättigheter är det viktigaste. Liberala tänkare menade att länder som handlar med varandra och följer gemensamma regler har mindre skäl att börja krig. Sådana idéer var viktiga när FN bildades 1945.',
 'När ett krig pågår är det ofta svårt att få fram mat, vatten och mediciner. Hjälporganisationer försöker ge humanitär hjälp, men hjälpen kommer ofta bara fram om båda sidor går med på en vapenvila. En vapenvila betyder att man slutar slåss en tid, men kriget är inte slut.',
 'Nästa steg mot fred är fredssamtal. Sidorna förhandlar, ofta i ett annat land och med hjälp av en medlare. Om samtalen lyckas kan sidorna skriva under ett fredsavtal.',
 'Men freden är inte klar bara för att man har skrivit under ett avtal. Man måste återuppbygga hus, vägar och skolor, och människor måste lära sig att lita på varandra igen. Det kan ta många år.'],
 [ch('q1', 'detail', 'Vad måste skyddas enligt de internationella reglerna för krig?', ['Civilbefolkningen', 'Arméns vapen', 'Ledarnas pengar', 'Landets gränser'],
     'Enligt internationella regler måste civilbefolkningen skyddas: man får inte angripa vanliga människor, sjukhus eller skolor, och fångar ska behandlas väl.', '{国際的|こくさいてき}な{規則|きそく}では、{一般市民|いっぱんしみん}を{守|まも}らなければなりません。'),
  ch('q2', 'usage', 'Vilket ord passar? Båda sidor slutar slåss en tid, men kriget är inte slut. Det är en …', ['vapenvila', 'fredsavtal', 'ideologi', 'civilbefolkning'],
     'En vapenvila betyder att man slutar slåss en tid, men kriget är inte slut.', 'しばらく{戦|たたか}いをやめても{戦争|せんそう}が{終|お}わっていない{状態|じょうたい}を「vapenvila（{停戦|ていせん}）」と{言|い}います。'),
  tf('q3', 'detail', 'Liberalism är en ideologi där statens makt är det viktigaste.', False,
     'Liberalism är en ideologi där individens frihet och rättigheter är det viktigaste.', '{自由主義|じゆうしゅぎ}でいちばん{大切|たいせつ}なのは、{国家|こっか}の{力|ちから}ではなく{個人|こじん}の{自由|じゆう}と{権利|けんり}です。'),
  tf('q4', 'inference', 'Humanitär hjälp kommer lättare fram under en vapenvila.', True,
     'Hjälporganisationer försöker ge humanitär hjälp, men hjälpen kommer ofta bara fram om båda sidor går med på en vapenvila.', '{人道支援|じんどうしえん}は、{双方|そうほう}が{停戦|ていせん}に{合意|ごうい}したときに{届|とど}きやすくなります。'),
  ch('q5', 'inference', 'Varför tar det lång tid att skapa fred efter ett krig?', ['Man måste bygga upp landet och lära sig lita på varandra igen', 'Fredsavtalet måste skrivas om varje år', 'Civilbefolkningen vill inte ha fred', 'Det finns inga medlare'],
     'Man måste återuppbygga hus, vägar och skolor, och människor måste lära sig att lita på varandra igen.', '{家|いえ}や{道|みち}や{学校|がっこう}を{再建|さいけん}し、{人々|ひとびと}がもう{一度|いちど}{信頼|しんらい}し{合|あ}えるようにならなければならないからです。')])
conv = ('Ni pratar om krigets regler och om hur man skapar fred.',
 ['Varför tror du att det är svårt att straffa krigsbrott?', 'Vilka humanitära organisationer känner du till, i Sverige eller i Japan?',
  'Vad behöver ett land efter ett krig, förutom att återuppbygga hus och vägar?', 'Vilka liberala idéer tycker du är viktiga i dag?'])
fd(55, 'krigets-regler-och-vagen-till-fred', 'Krigets regler och vägen till fred', '{戦争|せんそう}のルールと{平和|へいわ}への{道|みち}',
   'Lär dig förklara vilka regler som gäller i krig, hur liberala idéer har påverkat dem och vilka steg som leder från vapenvila till fred.',
   '{戦争|せんそう}にどんなルールがあるか、{自由主義|じゆうしゅぎ}の{考|かんが}えがそれにどう{影響|えいきょう}したか、そして{停戦|ていせん}から{平和|へいわ}までどんな{段階|だんかい}があるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['politik', 'internationellt'])
