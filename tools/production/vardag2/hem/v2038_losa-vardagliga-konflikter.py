import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.konflikt.2', defSv='När två personer har ändrat samma del av en fil och det inte går att slå ihop automatiskt.',
    examples=[{'sv': 'Det blev en konflikt när vi slog ihop grenarna.', 'ja': 'ブランチを{統合|とうごう}したとき、コンフリクトが{起|お}きました。'},
              {'sv': 'Han löste konflikten och sparade filen igen.', 'ja': '{彼|かれ}はコンフリクトを{解決|かいけつ}して、ファイルをもう{一度|いちど}{保存|ほぞん}しました。'}])
fix('s.ge-med-sig.1', examples=[{'sv': 'Till slut gav Leo med sig.', 'ja': '{最後|さいご}にはレオが{折|お}れました。'},
    {'sv': 'Hon ville inte ge med sig.', 'ja': '{彼女|かのじょ}はどうしても{譲|ゆず}ろうとしませんでした。'}])

reading = ('Bråk om datorn', [
 'Hemma hos Aiko och Erik blir det ofta konflikter om datorn. Både Mia och Leo vill använda den efter skolan, och nu är de osams igen.',
 '– Du har suttit där i en timme! Det är min tur! säger Mia. Leo svarar inte. Mia fortsätter att tjata, och till slut blir Leo arg.',
 'Aiko hör bråket från köket. Hon kommer in och försöker medla. – Nu sätter vi oss och pratar. Vi måste hitta en lösning som är bra för er båda.',
 'Mia säger ifrån: hon behöver datorn för en uppgift till skolan. Leo vill spela med en kompis i Japan, och han kan bara göra det på eftermiddagen, eftersom Japan ligger i en annan tidszon. Där är det redan kväll.',
 'Barnen får kompromissa. Leo spelar först, men han ger med sig och slutar klockan fem på slaget. Sedan får Mia datorn resten av kvällen.',
 'Erik kommer hem och ser att allt är lugnt. – Vad har hänt här? frågar han. – Vi har gjort ett schema, säger Mia och ler.',
 ], [
  ch('q1', 'detail', 'Varför behöver Mia datorn?', ['För en uppgift till skolan', 'För att spela med en kompis', 'För att titta på film', 'För att prata med mormor'],
     'Mia säger ifrån: hon behöver datorn för en uppgift till skolan.', 'ミアは{学校|がっこう}の{課題|かだい}のためにパソコンが{必要|ひつよう}だとはっきり{言|い}います。'),
  tf('q2', 'detail', 'Erik försöker medla mellan barnen.', False,
     'Hon kommer in och försöker medla.', '{仲裁|ちゅうさい}しようとするのはアイコです。エリックはあとで{帰|かえ}ってきます。'),
  ch('q3', 'inference', 'Varför kan Leo bara spela på eftermiddagen?', ['Det är redan kväll i Japan då.', 'Han har skola på kvällen.', 'Datorn fungerar inte på kvällen.', 'Mia vill spela på kvällen.'],
     'Där är det redan kväll.', '{日本|にほん}は{時間帯|じかんたい}が{違|ちが}い、{午後|ごご}にはもう{夜|よる}なので、{友|とも}だちと{遊|あそ}べるのはその{時間|じかん}だけです。'),
  ch('q4', 'usage', 'Vad betyder det att Leo slutar klockan fem på slaget?', ['Han slutar precis klockan fem.', 'Han slutar lite efter fem.', 'Han slutar ungefär klockan fem.', 'Han slutar när han vill.'],
     'Leo spelar först, men han ger med sig och slutar klockan fem på slaget.', '「på slaget」は、ちょうどその{時刻|じこく}に、という{意味|いみ}です。レオは5{時|じ}ちょうどにやめます。'),
  tf('q5', 'inference', 'Barnen hittar en lösning tillsammans.', True,
     '– Vi har gjort ett schema, säger Mia och ler.', '{子|こ}どもたちはスケジュールを{作|つく}って、{二人|ふたり}にとってよい{解決|かいけつ}{策|さく}を{見|み}つけました。'),
 ])
conv = ('Ni pratar om bråk och konflikter hemma eller med vänner, och hur man kan lösa dem.',
 ['Vad bråkade du och dina syskon eller vänner om när du var barn?', 'Är det lätt för dig att säga ifrån?', 'När är det bra att ge med sig, och när är det inte det?', 'Har du någon gång medlat mellan två som var osams?'])
v2(38, 'losa-vardagliga-konflikter', 'Lösa vardagliga konflikter', '{日常|にちじょう}のもめごとを{解決|かいけつ}する',
   'Lär dig prata om bråk hemma och om hur man säger vad man tycker, möts på halva vägen och hittar en lösning tillsammans.',
   '{家|いえ}でのけんかについて{話|はな}し、{自分|じぶん}の{考|かんが}えを{伝|つた}えたり、{歩|あゆ}み{寄|よ}ったりして、いっしょに{解決|かいけつ}{策|さく}を{見|み}つける{言|い}い{方|かた}を{学|まな}びます。',
   'B1', reading, conv, tags=['vardag', 'familj', 'konflikter'])
