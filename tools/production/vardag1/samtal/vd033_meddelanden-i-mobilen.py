import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.chatt.1', examples=[{'sv': 'Du kan fråga banken i deras chatt.', 'ja': '{銀行|ぎんこう}のチャットで{質問|しつもん}できます。'}])
fix('s.chattapp.1', defSv='En app i mobilen som man använder för chatt och meddelanden.',
    defJa='チャットやメッセージのために{使|つか}う{携帯|けいたい}のアプリ。')
fix('s.vibrera.1', examples=[{'sv': 'Mobilen vibrerade i väskan.', 'ja': 'かばんの{中|なか}で{携帯|けいたい}が{振動|しんどう}しました。'}])
fix('s.versal.1',
    examples=[{'sv': 'Om du skriver med bara versaler ser det ut som om du är arg.', 'ja': '{大文字|おおもじ}だけで{書|か}くと、{怒|おこ}っているように{見|み}えます。'},
              {'sv': 'Ett namn ska börja med versal.', 'ja': '{名前|なまえ}は{大文字|おおもじ}で{始|はじ}めます。'}],
    explanation={'sv': 'Versal är ett lite formellt ord för stor bokstav. Man börjar en mening och ett namn med versal. I chattar och mejl betyder text med bara versaler ofta att man är arg, så det kan verka otrevligt.',
                 'ja': '「versal」は「{大文字|おおもじ}」を{意味|いみ}する{少|すこ}しかたい{言葉|ことば}です。{文|ぶん}や{名前|なまえ}の{最初|さいしょ}は{大文字|おおもじ}で{書|か}きます。チャットやメールで{大文字|おおもじ}だけの{文|ぶん}は、{怒|おこ}っているという{意味|いみ}になることが{多|おお}く、{失礼|しつれい}に{見|み}えることがあります。'})
fix('s.skriftlig.1',
    examples=[{'sv': 'Vi har ett skriftligt avtal.', 'ja': '{私|わたし}たちは{書面|しょめん}の{契約|けいやく}を{交|か}わしています。'},
              {'sv': 'Vill du ha svaret skriftligt?', 'ja': '{書面|しょめん}で{回答|かいとう}が{欲|ほ}しいですか。'}],
    explanation={'sv': 'Skriftlig betyder att något är skrivet, på papper eller i ett mejl, och inte bara sagt. Ett skriftligt svar är bättre än ett samtal, eftersom man senare kan visa vad som stod där.',
                 'ja': '「skriftlig」は、{口|くち}で{言|い}うだけでなく、{紙|かみ}やメールに{書|か}かれているという{意味|いみ}です。{書面|しょめん}の{回答|かいとう}は、あとで{何|なに}が{書|か}いてあったか{示|しめ}せるので、{電話|でんわ}よりよいです。'})
reading = ('Mormors nya mobil', [
 'Ingrid är åttio år och har fått en ny mobil av sin dotter. Hennes barnbarn Oskar kommer hem till henne för att hjälpa till. – Förut skickade du bara sms, säger han. Nu kan du också använda en chattapp. Då kan du skriva med hela familjen på en gång.',
 'Oskar visar hur man skriver i familjens grupp. Där finns en lång konversation med bilder från helgen. Ingrid tycker att tangentbordet är för litet för hennes fingrar, men hon tar på sig glasögonen och skriver sitt första meddelande.',
 '– Mormor, varför skriver du med bara versaler? frågar Oskar. Det ser ut som om du är arg. – Jag ser ju inte små bokstäver! svarar Ingrid. Oskar visar henne hur man gör texten på skärmen större.',
 'Då säger det pling, och mobilen vibrerar på bordet. Det är en notis: Ingrids dotter har svarat med ett hjärta. – Måste den låta varje gång? frågar Ingrid. Oskar ändrar inställningarna, så nu vibrerar den bara.',
 'Ingrid tycker om chatten, men vissa saker vill hon fortfarande ha på papper. När banken skickar något vill hon ha det skriftligt, i ett riktigt brev. – Det kan jag läsa en gång till när jag vill, säger hon.'],
 [ch('q1', 'detail', 'Varför skriver Ingrid med bara versaler?', ['Hon ser inte små bokstäver', 'Hon är arg på Oskar', 'Oskar har sagt att hon ska göra så', 'Tangentbordet har bara versaler'],
     '– Jag ser ju inte små bokstäver! svarar Ingrid.', 'イングリッドは{小|ちい}さい{文字|もじ}が{見|み}えないからです。'),
  tf('q2', 'usage', 'Om man skriver med bara versaler kan det se ut som om man är arg.', True,
     'Det ser ut som om du är arg.', 'オスカルは「{怒|おこ}っているように{見|み}えるよ」と{言|い}います。'),
  ch('q3', 'detail', 'Vad står det i notisen?', ['Att dottern har svarat med ett hjärta', 'Att banken har skickat ett brev', 'Att Oskar har skickat en bild', 'Att mobilen är gammal'],
     'Det är en notis: Ingrids dotter har svarat med ett hjärta.', '{娘|むすめ}がハートで{返事|へんじ}をしたという{通知|つうち}です。'),
  tf('q4', 'inference', 'Efter Oskars hjälp säger mobilen inte pling längre.', True,
     'Oskar ändrar inställningarna, så nu vibrerar den bara.', 'オスカルが{設定|せってい}を{変|か}えたので、{今|いま}は{振動|しんどう}するだけです。'),
  ch('q5', 'usage', 'Vad menar Ingrid när hon vill ha något skriftligt från banken?', ['Hon vill få det i ett brev', 'Hon vill att banken ringer henne', 'Hon vill få en notis', 'Hon vill gå till banken själv'],
     'När banken skickar något vill hon ha det skriftligt, i ett riktigt brev.', '{銀行|ぎんこう}から{何|なに}かが{届|とど}くとき、イングリッドはそれを{書面|しょめん}で、つまり{本物|ほんもの}の{手紙|てがみ}で{受|う}け{取|と}りたいのです。')])
conv = ('Du hjälper en äldre släkting som har fått sin första smarta mobil.',
 ['Vilken chattapp använder du mest, och med vem?', 'Har du ljud eller bara vibration på mobilen? Varför?',
  'Vad vill du hellre ha skriftligt än i ett samtal?', 'Hur skriver äldre och yngre människor olika i chatten?'])
vd(33, 'meddelanden-i-mobilen', 'Meddelanden i mobilen', '{携帯|けいたい}のメッセージ',
   'Lär dig prata om hur man skriver och får meddelanden i mobilen, och om vad som syns och hörs när något kommer.',
   '{携帯|けいたい}でメッセージを{書|か}いたり{受|う}け{取|と}ったりすることや、{何|なに}かが{届|とど}いたときに{見|み}えるもの、{聞|き}こえるものについて{話|はな}せるようになります。',
   'A2', reading, conv, tags=['samtal', 'digitalt'])
