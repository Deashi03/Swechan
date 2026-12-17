import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('När staden föll', [
 'Efter flera veckors belägring hade stenarna från kastmaskinerna splittrat porten och slagit en bräsch i muren. En tidig morgon gav kungen order om stormning. Det första anfallet slogs tillbaka, men det andra lyckades, och soldaterna trängde in i staden.',
 'Det blev kaos på gatorna. Många av invånarna försökte fly genom de andra portarna. Andra tog sin tillflykt till kyrkan och hoppades att de skulle vara säkra där.',
 'Under medeltiden var det vanligt att soldaterna fick plundra en stad som de hade stormat. Plundringen kunde pågå i flera dagar. Soldaterna tog pengar, mat, kläder och djur, och de satte eld på många hus. Kriget drabbade också landet runt staden, där arméer skövlade byar och åkrar.',
 'Men en stad kunde också försöka slippa en stormning. Försvararna kunde hissa en vit flagga och skicka ut en parlamentär för att förhandla. En del kungar lovade att skona en stad om den gav upp utan strid. En stad kunde också köpa sig fri genom att betala en brandskatt. Då fick soldaterna inte bränna och plundra.',
 'Ett känt exempel är Visby. År 1361 kom kung Valdemar av Danmark till Gotland med en stor armé. Han besegrade bönderna på Gotland i en strid utanför stadsmuren. Borgarna i Visby släppte då in kungen utan strid, och staden fick betala en stor brandskatt. Enligt en gammal sägen fick de fylla tre stora fat med silver och guld.',
 ], [
  ch('q1', 'detail', 'Hur gick det med det första anfallet?', ['Det slogs tillbaka', 'Det lyckades direkt', 'Det blev aldrig av', 'Det skedde på natten'],
     'Det första anfallet slogs tillbaka, men det andra lyckades, och soldaterna trängde in i staden.', '{最初|さいしょ}の{攻撃|こうげき}は{撃退|げきたい}されましたが、{二度目|にどめ}は{成功|せいこう}し、{兵士|へいし}たちは{町|まち}に{突入|とつにゅう}しました。'),
  ch('q2', 'usage', 'Vad gjorde en parlamentär?', ['Han förhandlade med fienden', 'Han satte eld på husen', 'Han slog sönder porten', 'Han plundrade kyrkan'],
     'Försvararna kunde hissa en vit flagga och skicka ut en parlamentär för att förhandla.', '{守|まも}る{側|がわ}は{白旗|しろはた}を{揚|あ}げ、{交渉|こうしょう}のために{軍使|ぐんし}を{送|おく}り{出|だ}すことができました。'),
  tf('q3', 'detail', 'Plundringen av en stad tog bara några timmar.', False,
     'Plundringen kunde pågå i flera dagar.', '{略奪|りゃくだつ}は{何日|なんにち}も{続|つづ}くことがありました。'),
  ch('q4', 'inference', 'Varför betalade en stad brandskatt?', ['För att slippa bli bränd och plundrad', 'För att få en ny mur', 'För att kungen var sjuk', 'För att köpa vapen'],
     'Då fick soldaterna inte bränna och plundra.', '{上納金|じょうのうきん}を{払|はら}えば、{兵士|へいし}たちは{町|まち}を{焼|や}いたり{略奪|りゃくだつ}したりできませんでした。'),
  tf('q5', 'inference', 'Visby blev stormat av kung Valdemars armé.', False,
     'Borgarna i Visby släppte då in kungen utan strid, och staden fick betala en stor brandskatt.', 'ヴィスビューの{市民|しみん}は{戦|たたか}わずに{王|おう}を{町|まち}に{入|い}れ、{多額|たがく}の{上納金|じょうのうきん}を{払|はら}いました。'),
 ])
conv = ('Ni pratar om vad som hände med en stad när den föll.',
 ['Varför tror du att det var vanligt att soldaterna fick plundra?', 'Vad skulle du ha gjort om du bodde i en stad som var belägrad?', 'Är det rätt att betala en fiende för att slippa bli anfallen? Varför?', 'Finns det städer i Japan med en liknande historia?'])
fd(380, 'stormning-och-plundring', 'Stormning och plundring', '{突撃|とつげき}と{略奪|りゃくだつ}',
   'Lär dig vad som hände när en stad togs med våld, och hur en stad kunde slippa bli bränd och plundrad.',
   '{町|まち}が{力|ちから}ずくで{奪|うば}われたときに{何|なに}が{起|お}きたのか、そして{町|まち}が{焼|や}かれたり{略奪|りゃくだつ}されたりするのをどう{避|さ}けられたのかを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'medeltiden', 'krig'])
