import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

fix('s.fordonsfel.1', examples=[
    {'sv': 'Tåget går inte i dag på grund av fordonsfel.', 'ja': '{車両|しゃりょう}{故障|こしょう}のため、{今日|きょう}その{列車|れっしゃ}は{運休|うんきゅう}です。'},
    {'sv': 'Bussen fick fordonsfel, och vi fick vänta på en ny.', 'ja': 'バスが{故障|こしょう}して、{私|わたし}たちは{新|あたら}しいバスを{待|ま}たなければなりませんでした。'}],
    explanation={
    'sv': 'Ett fordonsfel betyder att det är något fel på själva tåget eller bussen, till exempel på motorn eller dörrarna. Man hör ordet ofta i utrop och ser det i appar när ett tåg är försenat eller inte går alls.',
    'ja': '「fordonsfel」は、エンジンやドアなど、{列車|れっしゃ}やバスそのものに{故障|こしょう}があることを{意味|いみ}します。{列車|れっしゃ}が{遅|おく}れたりまったく{走|はし}らなかったりするとき、アナウンスやアプリでよく{見聞|みき}きします。'})
fix('s.ombokningsbar.1', explanation={
    'sv': 'En ombokningsbar biljett kan man ändra till en annan avgång, ofta mot en liten avgift eller gratis. De billigaste biljetterna är ofta inte ombokningsbara. Men om tåget inte går alls eller är kraftigt försenat får man i Sverige oftast boka om utan att betala.',
    'ja': '「ombokningsbar」な{切符|きっぷ}は、よく{少額|しょうがく}の{手数料|てすうりょう}か{無料|むりょう}で、{別|べつ}の{便|びん}に{変更|へんこう}できます。いちばん{安|やす}い{切符|きっぷ}は{変更|へんこう}できないことが{多|おお}いです。でもスウェーデンでは、{列車|れっしゃ}がまったく{走|はし}らなかったり{大幅|おおはば}に{遅|おく}れたりしたときは、たいてい{無料|むりょう}で{変更|へんこう}できます。'})

reading = ('Fast på tåget', [
 'Ali ska åka tåg från Göteborg till Stockholm för att gå på en väns födelsedag. Han har köpt en billig biljett som inte är ombokningsbar. Tåget går klockan tolv.',
 'Efter en timme stannar tåget mitt ute på landet. Lokföraren säger i högtalaren att det är ett tekniskt fel. En stund senare kommer mer information: det är fordonsfel, och en dörr går inte att stänga.',
 'De sitter fast i nästan två timmar. Ali tittar i appen. Där står det att resan är kraftigt försenad och att beräknad ankomst är halv sju i stället för tre.',
 'Han ringer kundtjänst. – Kan jag omboka min resa hem? frågar han. Han vill åka tillbaka på söndag morgon i stället för på lördag kväll. – Ja, eftersom tåget är så sent får du boka om gratis, säger kvinnan.',
 'På söndagen kommer ett meddelande: tåget har en ändrad tid. Ny avgångstid är tio i stället för nio. Ali skrattar och skriver till sin vän: ”Nu får vi en timme till med frukost.”',
 ], [
  tf('q1', 'detail', 'Alis biljett är ombokningsbar.', False,
     'Han har köpt en billig biljett som inte är ombokningsbar.', 'アリが{買|か}ったのは、{変更|へんこう}できない{安|やす}い{切符|きっぷ}です。'),
  ch('q2', 'usage', 'Vad betyder det att det är fordonsfel?', ['Det är fel på själva tåget.', 'Det är fel på spåret.', 'Lokföraren är sjuk.', 'Det är för många resenärer.'],
     'En stund senare kommer mer information: det är fordonsfel, och en dörr går inte att stänga.', '「fordonsfel」は{列車|れっしゃ}そのものの{故障|こしょう}で、ここではドアが{閉|し}まりません。'),
  ch('q3', 'detail', 'Vad står det om beräknad ankomst i appen?', ['Halv sju', 'Klockan tre', 'Klockan tolv', 'Klockan tio'],
     'Där står det att resan är kraftigt försenad och att beräknad ankomst är halv sju i stället för tre.', '{到着|とうちゃく}{予定|よてい}は3{時|じ}ではなく6{時|じ}{半|はん}です。'),
  ch('q4', 'inference', 'Varför får Ali omboka gratis?', ['Tåget är mycket försenat.', 'Han har en dyr biljett.', 'Han känner kvinnan.', 'Det är lördag.'],
     '– Ja, eftersom tåget är så sent får du boka om gratis, säger kvinnan.', '{列車|れっしゃ}が{大幅|おおはば}に{遅|おく}れたので、{無料|むりょう}で{予約|よやく}を{変更|へんこう}できます。'),
  tf('q5', 'detail', 'Tåget på söndagen går en timme senare än först.', True,
     'Ny avgångstid är tio i stället för nio.', '{新|あたら}しい{発車|はっしゃ}{時刻|じこく}は9{時|じ}ではなく10{時|じ}です。'),
 ])
conv = ('Ni pratar om förseningar och om att boka om resor.',
 ['Har du suttit fast på ett tåg eller ett flyg? Vad gjorde du?', 'Köper du hellre billiga biljetter eller biljetter som är ombokningsbara?', 'Vad gör du medan du väntar på ett försenat tåg?', 'Hur informerar man om förseningar i Japan?'])
v3(244, 'forsening-och-ombokning', 'Försening och ombokning', '{遅延|ちえん}と{予約|よやく}{変更|へんこう}',
   'Lär dig förstå information när ditt tåg är försenat och be om att få boka om din resa.',
   '{列車|れっしゃ}が{遅|おく}れたときの{案内|あんない}を{理解|りかい}し、{旅|たび}の{予約|よやく}{変更|へんこう}を{頼|たの}めるようになります。',
   'B1', reading, conv, tags=['vardag', 'tåg', 'resa'])
