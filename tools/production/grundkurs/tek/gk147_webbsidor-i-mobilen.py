import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.brytpunkt.1', defSv='En tidpunkt när något ändras och blir annorlunda.',
    defJa='{物事|ものごと}が{変|か}わって、それまでと{違|ちが}うものになる{時点|じてん}。')
fix('s.hamburgermeny.1', defSv='En knapp med tre korta streck som öppnar menyn, ofta i en mobil.',
    defJa='{短|みじか}い{三本|さんぼん}の{線|せん}が{描|か}かれたボタンで、{押|お}すとメニューが{開|ひら}く。スマホでよく{使|つか}われる。')
fix('s.formulär.1', defSv='En sida på en webbplats med tomma platser där man skriver uppgifter, till exempel namn och adress, och sedan skickar dem.',
    defJa='{名前|なまえ}や{住所|じゅうしょ}などを{書|か}き{込|こ}む{空|あ}いた{場所|ばしょ}があって、{入力|にゅうりょく}した{後|あと}に{送信|そうしん}する、ウェブサイトのページ。')

reading = ('Ett formulär i mobilen', [
 'En restaurang vill att kunderna ska kunna boka bord på webbplatsen. Sara bygger sidan. Hon gör ett formulär med fyra fält: namn, telefonnummer, dag och tid. I datorn ser formuläret bra ut. Men de flesta kunder kommer att boka i mobilen, så Sara måste testa där också.',
 'En mobil har mycket mindre bredd än en dator. Därför sätter Sara en brytpunkt. När sidan är smalare än brytpunkten byts layouten: de två kolumnerna läggs under varandra, och menyn göms bakom en hamburgermeny med tre korta streck.',
 'Sedan håller hon mobilen i stående läge. Rubriken är så lång att radbrytningen hamnar mitt i ett namn, och det ser konstigt ut. Hon gör rubriken kortare. När hon vrider mobilen till liggande läge blir sidan bredare, men nu täcker tangentbordet nästan hela formuläret när hon skriver.',
 'Till sist ber Sara en kollega att boka ett bord. Kollegan märker att texten i fälten är så liten att hon måste zooma in för att läsa den. Det är ett tecken på dålig användarupplevelse. En kund som måste zooma, leta efter knappar eller skriva samma sak två gånger lämnar ofta sidan utan att boka.',
 'Sara gör texten större och testar igen. Nu går det att boka ett bord på en halv minut, både i datorn och i mobilen.'],
 [ch('q1', 'detail', 'Hur många fält har formuläret?', ['Fyra', 'Två', 'Tre', 'Fem'],
     'Hon gör ett formulär med fyra fält: namn, telefonnummer, dag och tid.', 'フォームには、{名前|なまえ}、{電話番号|でんわばんごう}、{日|ひ}、{時間|じかん}の{四|よっ}つの{入力欄|にゅうりょくらん}があります。'),
  tf('q2', 'detail', 'När sidan är smalare än brytpunkten göms menyn bakom en hamburgermeny.', True,
     'När sidan är smalare än brytpunkten byts layouten: de två kolumnerna läggs under varandra, och menyn göms bakom en hamburgermeny med tre korta streck.', 'ブレークポイントより{狭|せま}いと、メニューはハンバーガーメニューの{中|なか}に{隠|かく}れます。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Jag håller mobilen i … när jag läser, så att den är högre än den är bred.”', ['stående läge', 'liggande läge', 'brytpunkt', 'radbrytning'],
     'Sedan håller hon mobilen i stående läge.', '{縦|たて}が{横|よこ}より{長|なが}い{向|む}きは「stående läge（{縦向|たてむ}き）」です。'),
  tf('q4', 'inference', 'Att kunden måste zooma in för att läsa är ett gott tecken.', False,
     'Det är ett tecken på dålig användarupplevelse.', 'ズームしないと{読|よ}めないのは、ユーザー{体験|たいけん}が{悪|わる}いしるしです。'),
  ch('q5', 'inference', 'Varför testar Sara formuläret i mobilen?', ['De flesta kunder kommer att boka i mobilen', 'Datorn är trasig', 'Kollegan har ingen dator', 'Formuläret fungerar inte i datorn'],
     'Men de flesta kunder kommer att boka i mobilen, så Sara måste testa där också.', 'ほとんどのお{客|きゃく}さんはスマホで{予約|よやく}するので、スマホでも{確|たし}かめる{必要|ひつよう}があります。')])
conv = ('Ni pratar om att boka och beställa saker i mobilen.',
 ['Vad bokar eller beställer du oftast i mobilen?', 'Håller du mobilen i stående eller liggande läge när du läser? Och när du tittar på film?',
  'Vad gör ett formulär lätt eller svårt att fylla i, tycker du?', 'Har du lämnat en sida för att den gav en dålig användarupplevelse? Vad hände?'])
gk(147, 'webbsidor-i-mobilen', 'Webbsidor i mobilen', 'スマホで{見|み}るウェブページ',
   'Lär dig beskriva vad som händer med en webbsida när den visas i mobilen, och vad som gör ett formulär lätt eller svårt att använda.',
   'ウェブページがスマホで{表示|ひょうじ}されるときに{何|なに}が{起|お}こるか、そしてフォームが{使|つか}いやすいか{使|つか}いにくいかを{決|き}めるものは{何|なに}かを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['webb', 'design', 'teknik'])
