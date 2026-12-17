import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från alliansfri till Nato', [
 'Sverige har inte varit i krig sedan 1814. Under mycket lång tid var Sverige alliansfritt, alltså inte med i någon militär allians. Men landet hade ett eget försvar, och Försvarsmakten skulle kunna skydda Sverige om någon angrep landet.',
 'Nato är en försvarsallians som bildades 1949. Det viktigaste är löftet om ömsesidigt försvar: ett angrepp mot ett medlemsland räknas som ett angrepp mot alla. Tanken är att ingen ska våga angripa, eftersom alla länderna står tillsammans.',
 'När Ryssland angrep Ukraina 2022 förändrades säkerhetsläget i Europa. Sverige och Finland ansökte då om medlemskap i Nato. Men alla medlemsländer måste säga ja till ett nytt land, och Turkiet och Ungern väntade länge med att säga ja till Sverige.',
 'Förhandlingarna tog lång tid. Ett genombrott kom i samband med Natos toppmöte sommaren 2023, när Sverige och Turkiet kom fram till en uppgörelse. Finland blev medlem redan 2023, och Sverige blev medlem i mars 2024.',
 'Men samarbete mellan länder handlar inte bara om försvar. I det nordiska samarbetet kan man till exempel resa, bo och arbeta i de andra nordiska länderna. Länderna samarbetar också om miljö, forskning och handel, eftersom många problem är lättare att lösa tillsammans.'],
 [ch('q1', 'detail', 'Vad betyder det att Sverige var alliansfritt?', ['Att Sverige inte var med i någon militär allians', 'Att Sverige inte hade något försvar', 'Att Sverige inte var med i EU', 'Att Sverige inte hade några grannländer'],
     'Under mycket lång tid var Sverige alliansfritt, alltså inte med i någon militär allians.', 'どの{軍事同盟|ぐんじどうめい}にも{加|くわ}わっていなかったということです。'),
  ch('q2', 'detail', 'När blev Sverige medlem i Nato?', ['I mars 2024', 'År 2022', 'År 2023', 'År 1949'],
     'Finland blev medlem redan 2023, och Sverige blev medlem i mars 2024.', 'スウェーデンは2024{年|ねん}3{月|がつ}に{加盟|かめい}しました。'),
  ch('q3', 'usage', 'Vad betyder löftet om ömsesidigt försvar i Nato?', ['Ett angrepp mot ett land räknas som ett angrepp mot alla', 'Varje land skyddar bara sig själv', 'Länderna köper vapen av varandra', 'Länderna har samma regering'],
     'Det viktigaste är löftet om ömsesidigt försvar: ett angrepp mot ett medlemsland räknas som ett angrepp mot alla.', '{一国|いっこく}への{攻撃|こうげき}は、すべての{加盟国|かめいこく}への{攻撃|こうげき}とみなされます。'),
  tf('q4', 'inference', 'Sverige kunde bli medlem i Nato utan att alla medlemsländer sa ja.', False,
     'Men alla medlemsländer måste säga ja till ett nytt land, och Turkiet och Ungern väntade länge med att säga ja till Sverige.', '{新|あたら}しい{国|くに}が{加盟|かめい}するには、すべての{加盟国|かめいこく}の{賛成|さんせい}が{必要|ひつよう}です。'),
  tf('q5', 'detail', 'Genombrottet i förhandlingarna kom i samband med ett toppmöte.', True,
     'Ett genombrott kom i samband med Natos toppmöte sommaren 2023, när Sverige och Turkiet kom fram till en uppgörelse.', '2023{年|ねん}{夏|なつ}のNATO{首脳会議|しゅのうかいぎ}の{際|さい}に、スウェーデンとトルコが{合意|ごうい}し、{大|おお}きな{進展|しんてん}がありました。')])
conv = ('Ni pratar om försvar, allianser och samarbete mellan länder.',
 ['Vad tror du att det betyder för vanliga människor att Sverige är med i Nato?', 'Varför tror du att Sverige var alliansfritt så länge?',
  'Vilka samarbeten har Japan med andra länder om säkerhet?', 'Vilka problem är lättare att lösa om länder samarbetar?'])
fd(45, 'allianser-och-samarbete', 'Allianser och samarbete', '{同盟|どうめい}と{協力|きょうりょく}',
   'Lär dig förklara hur länder samarbetar för sin säkerhet, vad en försvarsallians lovar och hur Sverige gick från alliansfrihet till medlemskap i Nato.',
   '{国|くに}どうしが{安全|あんぜん}のためにどう{協力|きょうりょく}するか、{防衛同盟|ぼうえいどうめい}が{何|なに}を{約束|やくそく}するか、そしてスウェーデンが{非同盟|ひどうめい}からNATO{加盟|かめい}へとどう{変|か}わったかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['politik', 'internationellt', 'säkerhet'],
   factSources=[('Sverige blev medlem i Nato i mars 2024 och Finland 2023.', 'Regeringskansliet, regeringen.se', 'aldrig'),
                ('Sverige och Turkiet nådde en uppgörelse i samband med Natos toppmöte i Vilnius i juli 2023.', 'Nato, nato.int', 'aldrig')])
