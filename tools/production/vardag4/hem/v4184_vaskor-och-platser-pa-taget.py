import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Med tåget till Malmö', [
 'Yuki och Kenji ska åka tåg från Stockholm till Malmö. Tåget går först klockan två, så de har några timmar i stan. Bagageförvaringen är stängd i dag, så deras stora väskor lämnar de i en förvaringsbox på stationen.',
 'På perrongen säger en röst i högtalaren att man inte ska lämna bagage utan uppsikt. Kvarlämnat bagage tas bort av säkerhetsskäl. En väska står ensam vid en bänk, men en man kommer snabbt tillbaka och tar den.',
 'Kenji har bokat platser i färdriktningen, eftersom Yuki mår illa när hon åker baklänges. Men när de sätter sig, ser de bakåt. – Vi är i fel vagn! säger Kenji. De går till rätt vagn.',
 'Tåget gör uppehåll i Linköping och Nässjö. Där går många resenärer på, och det blir fullt.',
 'Kenji går till bistrovagnen och köper kaffe och två smörgåsar. Där träffar han en kvinna som skulle ha rest i går men blev sjuk. – Som tur var var min biljett återbetalningsbar, så jag fick pengarna tillbaka, säger hon.',
 'I Malmö är det sent och mörkt. – Nästa gång tar vi med mindre bagage, skrattar Yuki.'],
 [ch('q1', 'detail', 'Var lämnar Yuki och Kenji sina väskor?', ['I en förvaringsbox', 'I bagageförvaringen', 'På perrongen', 'I bistrovagnen'],
     'Bagageförvaringen är stängd i dag, så deras stora väskor lämnar de i en förvaringsbox på stationen.', '{手荷物預|てにもつあず}かり{所|じょ}が{閉|し}まっているので、{二人|ふたり}は{駅|えき}のコインロッカーに{大|おお}きなかばんを{入|い}れます。'),
  ch('q2', 'usage', 'Vad betyder det att lämna bagage utan uppsikt?', ['Att gå ifrån det så att ingen tittar efter det', 'Att låsa in det i ett skåp', 'Att ha det med sig hela tiden', 'Att skicka det med posten'],
     'På perrongen säger en röst i högtalaren att man inte ska lämna bagage utan uppsikt.', '「utan uppsikt」は{誰|だれ}も{見|み}ていない{状態|じょうたい}という{意味|いみ}です。{荷物|にもつ}から{離|はな}れて{放置|ほうち}してはいけません。'),
  tf('q3', 'inference', 'Yuki vill helst inte åka baklänges.', True,
     'Kenji har bokat platser i färdriktningen, eftersom Yuki mår illa när hon åker baklänges.', 'ユキは{後|うし}ろ{向|む}きに{乗|の}ると{気分|きぶん}が{悪|わる}くなるので、ケンジは{進行方向|しんこうほうこう}{向|む}きの{席|せき}を{予約|よやく}しました。'),
  tf('q4', 'detail', 'Tåget kör direkt till Malmö utan att stanna.', False,
     'Tåget gör uppehåll i Linköping och Nässjö.', '{列車|れっしゃ}はリンショーピングとネッシェーに{停車|ていしゃ}します。'),
  ch('q5', 'inference', 'Varför fick kvinnan pengarna tillbaka?', ['Hennes biljett var återbetalningsbar.', 'Tåget var försenat.', 'Hon klagade i bistrovagnen.', 'Hon hade ingen biljett.'],
     '– Som tur var var min biljett återbetalningsbar, så jag fick pengarna tillbaka, säger hon.', '{女性|じょせい}の{切符|きっぷ}は{払|はら}い{戻|もど}しができるものだったので、{旅行|りょこう}に{行|い}けなかったときにお{金|かね}が{戻|もど}ってきました。')])
conv = ('Ni pratar om att resa med tåg: bagage, platser och biljetter.',
 ['Vill du helst sitta i färdriktningen eller spelar det ingen roll?', 'Var lämnar du dina väskor när du har några timmar i en stad?',
  'Köper du återbetalningsbara biljetter, eller tar du de billigaste?', 'Hur är det att resa med tåg i Japan jämfört med Sverige?'])
v4(184, 'vaskor-och-platser-pa-taget', 'Väskor och platser på tåget', '{列車|れっしゃ}の{荷物|にもつ}と{座席|ざせき}',
   'Lär dig förstå meddelanden om bagage på stationen, välja plats på tåget och förstå vad som gäller för din biljett.',
   '{駅|えき}での{荷物|にもつ}についてのアナウンスを{理解|りかい}し、{列車|れっしゃ}の{座席|ざせき}を{選|えら}んで、{自分|じぶん}の{切符|きっぷ}の{条件|じょうけん}がわかるようになります。',
   'B2', reading, conv, tags=['resor', 'tåg'])
