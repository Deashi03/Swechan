import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.frossa.1', explanation={
    'sv': 'Frossa är när man skakar och fryser i hela kroppen, ofta när febern går upp. Det känns som att det är kallt, fast kroppen egentligen är varm. Man vill gärna ligga under många täcken. När febern har slutat gå upp brukar frossan gå över, och då kan man i stället bli varm och börja svettas.',
    'ja': '「frossa」は、{熱|ねつ}が{上|あ}がるときによく{起|お}こる、{全身|ぜんしん}が{震|ふる}えて{寒|さむ}く{感|かん}じる{状態|じょうたい}です。{体|からだ}は{本当|ほんとう}は{熱|あつ}いのに、{寒|さむ}く{感|かん}じます。{布団|ふとん}をたくさんかけて{寝|ね}たくなります。{熱|ねつ}が{上|あ}がりきると{寒気|さむけ}はおさまり、{今度|こんど}は{暑|あつ}くなって{汗|あせ}をかき{始|はじ}めることがあります。'})
fix('s.kallsvett.1', explanation={
    'sv': 'Kallsvett är svett som känns kall och blöt på huden. Den kommer inte för att det är varmt, utan för att kroppen är stressad, till exempel vid feber, stark smärta eller rädsla. Man kan säga att man vaknar i kallsvett efter en dålig dröm. Ordet kallsvettas betyder att man har kallsvett.',
    'ja': '「kallsvett」は、{肌|はだ}に{冷|つめ}たくじっとりと{感|かん}じる{汗|あせ}です。{暑|あつ}いからではなく、{熱|ねつ}・{強|つよ}い{痛|いた}み・{恐怖|きょうふ}など、{体|からだ}にストレスがかかったときに{出|で}ます。{悪|わる}い{夢|ゆめ}のあとに「{冷|ひ}や{汗|あせ}をかいて{目|め}が{覚|さ}める」と{言|い}えます。{動詞|どうし}の「kallsvettas」は{冷|ひ}や{汗|あせ}をかくという{意味|いみ}です。'},
    usageNote={
    'sv': 'Att ha feber eller vara febrig betyder att man är varm, ibland glödhet, men kallsvett är kall och blöt. Frossa är att frysa och skaka, inte att svettas. Kallsvett kan man få både när man måste ligga till sängs och när man är rädd.',
    'ja': '「ha feber（{熱|ねつ}がある）」や「febrig（{熱|ねつ}っぽい）」は{体|からだ}が{熱|あつ}いこと、ときには「glödhet（{燃|も}えるように{熱|あつ}い）」ことですが、「kallsvett」は{冷|つめ}たくじっとりした{汗|あせ}です。「frossa」は{寒|さむ}くて{震|ふる}えることで、{汗|あせ}をかくことではありません。{冷|ひ}や{汗|あせ}は、{寝込|ねこ}んでいるときにも、{怖|こわ}いときにも{出|で}ることがあります。'})
fix('s.febernedsättande.1', explanation={
    'sv': 'Febernedsättande betyder att något sänker febern. Det används mest om medicin, till exempel febernedsättande tabletter som man kan köpa utan recept. Sådana mediciner tar ofta också bort smärta. Man ska följa vad det står på förpackningen och inte ta mer än man får.',
    'ja': '「febernedsättande」は、{熱|ねつ}を{下|さ}げるという{意味|いみ}です。おもに{薬|くすり}について{使|つか}い、たとえば{処方箋|しょほうせん}なしで{買|か}える{解熱剤|げねつざい}があります。こうした{薬|くすり}は{痛|いた}み{止|ど}めにもなることが{多|おお}いです。{箱|はこ}に{書|か}いてあることを{守|まも}り、{決|き}められた{量|りょう}より{多|おお}く{飲|の}んではいけません。'})
reading = ('Nils blir sjuk', [
 'På tisdagen känner sig Nils konstig redan på morgonen. Han är trött och har ont i huvudet. På eftermiddagen säger hans kompis Omar, som han bor med: – Du ser febrig ut. Ska vi ta tempen?',
 'Termometern visar 38,9. – Du har feber, säger Omar. Det är bäst att du stannar hemma i morgon. Nils lägger sig i sängen med två täcken, men han fryser ändå. Han har frossa och skakar i hela kroppen.',
 'Mitt i natten vaknar han med kallsvett på pannan. Omar lägger handen på hans panna. – Du är ju glödhet, säger han och hämtar ett glas vatten och en febernedsättande tablett.',
 'Efter en stund mår Nils lite bättre. Han har fortfarande lite temp, men han kan sova igen. På morgonen har han en stark sjukdomskänsla. Han orkar inte läsa, inte titta på tv och inte ens äta.',
 'Nils mejlar sin lärare och berättar att han är sjuk. Efter tre dagar är febern borta. – Tack för att du tog hand om mig, säger han till Omar. – Det var så lite, säger Omar. Men nästa gång är det din tur.'],
 [ch('q1', 'detail', 'Vad visar termometern?', ['38,9 grader', '37 grader', '40,5 grader', '36,5 grader'],
     'Termometern visar 38,9.', '{体温計|たいおんけい}は38.9{度|ど}を{示|しめ}しています。'),
  ch('q2', 'usage', 'Nils har ”frossa”. Vad betyder det?', ['Han fryser och skakar fast han har feber', 'Han svettas mycket', 'Han har ont i magen', 'Han kan inte sova'],
     'Han har frossa och skakar i hela kroppen.', '「frossa」は、{熱|ねつ}があるのに{寒|さむ}くて{体|からだ}が{震|ふる}えることです。'),
  tf('q3', 'detail', 'Omar ger Nils en febernedsättande tablett.', True,
     '– Du är ju glödhet, säger han och hämtar ett glas vatten och en febernedsättande tablett.', 'オマルは{水|みず}と{解熱剤|げねつざい}を{持|も}ってきます。'),
  tf('q4', 'inference', 'På morgonen har Nils energi att göra saker.', False,
     'Han orkar inte läsa, inte titta på tv och inte ens äta.', 'ニルスは{本|ほん}を{読|よ}むことも、テレビを{見|み}ることも、{食|た}べることさえできません。'),
  ch('q5', 'inference', 'Vad menar Omar med ”nästa gång är det din tur”?', ['Att Nils ska ta hand om honom när han blir sjuk', 'Att Nils ska laga mat i morgon', 'Att Nils ska ringa en läkare', 'Att Nils ska flytta'],
     'Men nästa gång är det din tur.', '{今度|こんど}オマルが{病気|びょうき}になったら、ニルスが{世話|せわ}をする{番|ばん}だという{意味|いみ}です。')])
conv = ('Ni pratar om att ha feber.',
 ['Vad gör du när du har feber?', 'Vem tog hand om dig när du var sjuk som barn?',
  'Hur tar man tempen i Japan? Är det samma som i Sverige?', 'När tycker du att man ska kontakta vården om man har feber?'])
vd(176, 'hemma-med-hog-feber', 'Hemma med hög feber', '{高熱|こうねつ}で{家|いえ}で{寝|ね}ている',
   'Lär dig berätta hur det känns att ha feber, och prata om att mäta den och ta hand om någon som är sjuk.',
   '{熱|ねつ}があるときの{感|かん}じを{話|はな}し、{体温|たいおん}を{測|はか}ることや、{病気|びょうき}の{人|ひと}の{世話|せわ}をすることについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hälsa', 'feber', 'sjukdom'])
