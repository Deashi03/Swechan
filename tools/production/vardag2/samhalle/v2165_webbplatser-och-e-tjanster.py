import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.undersida.1', examples=[{'sv': 'Vänd på svampen och titta på undersidan.', 'ja': 'きのこをひっくり{返|かえ}して、{裏側|うらがわ}を{見|み}てください。'}])
fix('s.e-tjänst.1', examples=[{'sv': 'Du kan ändra tiden via e-tjänsten.', 'ja': 'オンラインサービスで{予約|よやく}の{時間|じかん}を{変更|へんこう}できます。'},
                              {'sv': 'I e-tjänsten kan du se dina recept och skicka frågor.', 'ja': 'オンラインサービスでは、{自分|じぶん}の{処方箋|しょほうせん}を{見|み}たり{質問|しつもん}を{送|おく}ったりできます。'}],
    explanation={'sv': 'En e-tjänst är en digital tjänst, oftast från en myndighet eller vården. I vården kan man med e-tjänster boka tider och ändra dem, skicka frågor, se sina recept och läsa vad läkaren har skrivit. Man går oftast in med BankID. Bokstaven e visar att tjänsten är digital.',
                 'ja': '「e-tjänst」は、たいてい{役所|やくしょ}や{医療機関|いりょうきかん}が{提供|ていきょう}するデジタルサービスです。{医療|いりょう}のオンラインサービスでは、{予約|よやく}の{取得|しゅとく}や{変更|へんこう}、{質問|しつもん}の{送信|そうしん}、{処方箋|しょほうせん}の{確認|かくにん}、{医者|いしゃ}が{書|か}いた{内容|ないよう}の{閲覧|えつらん}ができます。たいていBankIDでログインします。「e」はデジタルであることを{示|しめ}しています。'},
    usageNote={'sv': 'En e-tjänst är platsen på webben där man ordnar saker. Ett videosamtal kan man ha genom en e-tjänst, men ett sms med en påminnelse får man i mobilen utan att logga in någonstans.',
               'ja': '「e-tjänst」は、ウェブ{上|じょう}でいろいろな{手続|てつづ}きができる{場所|ばしょ}です。ビデオ{通話|つうわ}（videosamtal）はオンラインサービスを{通|つう}じてできますが、リマインダーのSMSはログインしなくても{携帯|けいたい}に{届|とど}きます。'},
    synonyms=[{'senseId': 's.sms-påminnelse.1', 'relation': 'related'}])

reading = ('Kommunens webbplats', [
 'Kenji har bott i Sverige i två månader. Han vill läsa svenska och vill veta mer om kurserna. En kollega säger att allt finns på kommunens webbplats.',
 'Först kommer en ruta om cookies. Kenji säger nej till de flesta, eftersom han inte vill ha personanpassade annonser. Sedan ser han en meny högst upp. Han klickar på ”Utbildning” och kommer till en undersida om kurser i svenska.',
 'Kommunen lägger ut nyheter på webbplatsen varje vecka. Kenji markerar en adress i en nyhet och kopierar den. Han laddar också ner en fil med information om kurserna, men nedladdningen tar lång tid.',
 'För att söka till kursen måste Kenji använda en e-tjänst. Han kan logga in med BankID eller med ett användarnamn och ett lösenord. Kenji har inte BankID än, så han skapar ett konto.',
 'Men när han ska skicka ansökan kommer ett meddelande: e-tjänsten ligger nere just nu. Kenji försöker igen nästa morgon, och då fungerar allt. En vecka senare ser han att han har fått en plats på kursen.',
 ], [
  ch('q1', 'detail', 'Var hittar Kenji information om kurserna i svenska?', ['På en undersida på kommunens webbplats', 'I en tidning', 'På bussen', 'I ett brev från kommunen'],
     'Han klickar på ”Utbildning” och kommer till en undersida om kurser i svenska.', '「{教育|きょういく}」をクリックして、スウェーデン{語|ご}コースの{下層|かそう}ページに{行|い}きます。'),
  ch('q2', 'inference', 'Varför säger Kenji nej till de flesta cookies?', ['Han vill inte ha annonser som är gjorda för honom.', 'Han förstår inte rutan.', 'Webbplatsen ligger nere.', 'Han har inget användarnamn.'],
     'Kenji säger nej till de flesta, eftersom han inte vill ha personanpassade annonser.', 'ケンジは{自分|じぶん}{向|む}けの{広告|こうこく}を{見|み}たくないので、ほとんどのクッキーを{断|ことわ}ります。'),
  ch('q3', 'usage', 'Hur kommer Kenji in i e-tjänsten?', ['Med användarnamn och lösenord', 'Med BankID', 'Med sitt telefonnummer', 'Han använder inte e-tjänsten'],
     'Kenji har inte BankID än, så han skapar ett konto.', 'ケンジはまだBankIDを{持|も}っていないので、アカウントを{作|つく}ってユーザー{名|めい}とパスワードでログインします。'),
  tf('q4', 'detail', 'Kommunen lägger ut nyheter på webbplatsen varje vecka.', True,
     'Kommunen lägger ut nyheter på webbplatsen varje vecka.', '{市|し}は{毎週|まいしゅう}ウェブサイトにニュースを{載|の}せます。'),
  tf('q5', 'detail', 'Kenji kan skicka ansökan första gången han försöker.', False,
     'Men när han ska skicka ansökan kommer ett meddelande: e-tjänsten ligger nere just nu.', '{申|もう}し{込|こ}もうとしたとき、オンラインサービスが{止|と}まっていました。'),
 ])
conv = ('Ni pratar om webbplatser och e-tjänster som ni använder.',
 ['Vilka e-tjänster använder du oftast?', 'Vad gör du när en ruta om cookies kommer upp?',
  'Tycker du om personanpassade annonser och förslag? Varför eller varför inte?', 'Vad gör du när en webbplats ligger nere?'])
v2(165, 'webbplatser-och-e-tjanster', 'Webbplatser och e-tjänster', 'ウェブサイトとオンラインサービス',
   'Lär dig hitta information och använda en e-tjänst på en webbplats och förstå vanliga meddelanden som du möter där.',
   'ウェブサイトで{情報|じょうほう}を{探|さが}したり、オンラインサービスを{使|つか}ったりでき、そこでよく{出|で}るメッセージがわかるようになります。',
   'B1', reading, conv, tags=['datorer', 'internet', 'webbplatser'])
