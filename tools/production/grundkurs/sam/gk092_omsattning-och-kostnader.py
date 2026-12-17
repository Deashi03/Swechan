import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.hantverkare.1', defSv='En person som arbetar med händerna, till exempel med att bygga eller laga hus.')
fix('s.tjänsteföretag.1', examples=[{'sv': 'Ett företag som städar kontor är ett tjänsteföretag.', 'ja': 'オフィスを{掃除|そうじ}する{会社|かいしゃ}はサービス{業|ぎょう}の{会社|かいしゃ}です。'}])
fix('s.intäkt.1', explanation={
    'sv': 'Intäkter är alla pengar som kommer in till ett företag, till exempel från försäljning, men också från hyra eller pengar från staten. Motsatsen är de pengar som företaget måste betala, till exempel för hyra och löner. För en person säger man oftare inkomst, men i företag talar man om intäkter. Ordet används oftast i plural.',
    'ja': '「intäkter」は、{会社|かいしゃ}に{入|はい}ってくるすべてのお{金|かね}です。{販売|はんばい}からだけでなく、{家賃|やちん}や{国|くに}から{入|はい}るお{金|かね}も{含|ふく}みます。{反対|はんたい}は、{家賃|やちん}や{給料|きゅうりょう}など、{会社|かいしゃ}が{払|はら}わなければならないお{金|かね}です。{個人|こじん}については「inkomst（{収入|しゅうにゅう}）」と{言|い}うことが{多|おお}いですが、{会社|かいしゃ}では「intäkter」と{言|い}います。たいてい{複数形|ふくすうけい}で{使|つか}います。'})
fix('s.intäkt.1', examples=[
 {'sv': 'Restaurangens största intäkt kommer från lunchen.', 'ja': 'そのレストランの{最大|さいだい}の{収益|しゅうえき}はランチから{来|き}ています。'},
 {'sv': 'Intäkterna räckte inte till allt som företaget måste betala.', 'ja': '{収益|しゅうえき}だけでは、{会社|かいしゃ}が{払|はら}わなければならないものすべてをまかなえませんでした。'}])
fix('s.fast-kostnad.1', explanation={
    'sv': 'En fast kostnad är lika stor varje månad, hur mycket man än säljer, till exempel hyra och el. Därför måste man betala den även en månad när det går dåligt.',
    'ja': '{固定費|こていひ}は、どれだけ{売|う}れても{毎月|まいつき}{同|おな}じ{金額|きんがく}の{費用|ひよう}で、たとえば{家賃|やちん}や{電気代|でんきだい}です。そのため、{売|う}り{上|あ}げが{少|すく}ない{月|つき}でも{払|はら}わなければなりません。'})

reading = ('Emmas butik med blommor', [
 'Emma har en butik som säljer blommor i Lund. Förra året var omsättningen ungefär 1,8 miljoner kronor. Försäljningen är störst i maj och december. Intäkterna kommer mest från blommor, men också från kurser där Emma lär ut hur man sätter ihop blommor.',
 'Men alla pengar som kommer in är inte Emmas. Butiken har många kostnader. Hyran och el är fasta kostnader – de är ungefär lika stora varje månad. Inköpen av blommor är en rörlig kostnad: när hon säljer mer, köper hon också in mer.',
 'Emma säljer varor, men hon köper också tjänster av andra. När taket i butiken gick sönder fick hon ringa en hantverkare. Hantverkaren arbetar på ett tjänsteföretag som lagar hus. Det blev en stor kostnad som Emma inte hade räknat med.',
 'Varje år tar Emma också hjälp av en konsult som kan mycket om ekonomi. Konsulten går igenom alla siffror och visar hur stor vinsten blev, alltså vad som är kvar när man har betalat alla kostnader.',
 'Konsulten säger att en stor omsättning inte är allt. – Ett företag kan sälja mycket men ändå förlora pengar, om kostnaderna är större än intäkterna, säger hon.'],
 [ch('q1', 'detail', 'När är Emmas försäljning störst?', ['I maj och december', 'I januari', 'På sommaren', 'I oktober'],
     'Försäljningen är störst i maj och december.', '5{月|がつ}と12{月|がつ}です。'),
  ch('q2', 'usage', 'Varför är inköpen av blommor en rörlig kostnad?', ['De blir större när hon säljer mer', 'De är lika stora varje månad', 'Hon betalar dem en gång om året', 'Staten betalar dem'],
     'Inköpen av blommor är en rörlig kostnad: när hon säljer mer, köper hon också in mer.', '{多|おお}く{売|う}ると、{仕入|しい}れも{増|ふ}えるからです。'),
  tf('q3', 'detail', 'Hyran för butiken är en fast kostnad.', True,
     'Hyran och el är fasta kostnader – de är ungefär lika stora varje månad.', '{家賃|やちん}と{電気代|でんきだい}は、{毎月|まいつき}ほぼ{同|おな}じ{金額|きんがく}の{固定費|こていひ}です。'),
  tf('q4', 'inference', 'Emma hade planerat att betala hantverkaren.', False,
     'Det blev en stor kostnad som Emma inte hade räknat med.', 'エンマはその{大|おお}きな{費用|ひよう}を{予想|よそう}していませんでした。'),
  tf('q5', 'inference', 'Omsättningen visar hur mycket pengar Emma själv får behålla.', False,
     'Ett företag kan sälja mycket men ändå förlora pengar, om kostnaderna är större än intäkterna, säger hon.', '{費用|ひよう}が{収益|しゅうえき}より{大|おお}きければ、たくさん{売|う}ってもお{金|かね}を{失|うしな}うことがあるので、{売上高|うりあげだか}は{手元|てもと}に{残|のこ}るお{金|かね}を{示|しめ}しません。')])
conv = ('Ni pratar om vad det kostar att driva en liten butik.',
 ['Vilka fasta kostnader har du själv varje månad?', 'Varför kan ett företag med stor omsättning ändå förlora pengar?',
  'När har du behövt ringa en hantverkare?', 'Vilka tjänsteföretag använder du ofta?'])
gk(92, 'omsattning-och-kostnader', 'Omsättning och kostnader', '{売上高|うりあげだか}と{費用|ひよう}',
   'Lär dig skilja mellan det som ett företag får in och det som det måste betala, och varför stor försäljning inte alltid betyder vinst.',
   '{会社|かいしゃ}に{入|はい}ってくるお{金|かね}と{払|はら}わなければならないお{金|かね}を{区別|くべつ}し、たくさん{売|う}れても{利益|りえき}が{出|で}るとは{限|かぎ}らない{理由|りゆう}を{学|まな}びます。',
   'B1', reading, conv, tags=['ekonomi', 'företagande'])
