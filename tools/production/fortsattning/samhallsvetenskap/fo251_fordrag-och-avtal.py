import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.immunitet.2', examples=[{'sv': 'Den som har haft sjukdomen har ofta immunitet mot den.', 'ja': 'その{病気|びょうき}にかかったことのある{人|ひと}は、たいていそれに{対|たい}する{免疫|めんえき}を{持|も}っています。'}])
fix('s.fördrag.1', usageNote={'sv': 'Ett fördrag är alltid ett avtal mellan stater. Ett avtal kan också vara mellan företag eller personer.',
    'ja': '「fördrag」はいつも{国家|こっか}どうしの{取|と}り{決|き}めです。「avtal」は{会社|かいしゃ}どうしや{個人|こじん}どうしの{契約|けいやく}にも{使|つか}えます。'})
reading = ('Sverige och andra länder', [
 'Utrikespolitik är den politik som ett land har för sina kontakter med andra länder. I Sverige ansvarar regeringen för utrikespolitiken, och mycket av arbetet görs på Utrikesdepartementet.',
 'Sverige och Japan har haft diplomatiska förbindelser länge. Redan 1868 skrev länderna under ett fördrag om vänskap och handel. I dag har båda länderna en ambassad i det andra landets huvudstad.',
 'Ibland reser en delegation med politiker och experter från Sverige till Japan för att prata om handel eller miljö. Det mest högtidliga besöket är ett statsbesök. Då reser kungen till ett annat land eller tar emot en annan statschef i Sverige.',
 'Diplomater som arbetar i ett värdland har immunitet. Det betyder att de inte kan straffas enligt landets lagar. De måste ändå följa lagarna, och om en diplomat gör något allvarligt kan värdlandet utvisa henne.',
 'När två länder blir osams kan ett land kalla hem sin ambassadör. Det är ett tydligt sätt att visa att man är missnöjd, men länderna har fortfarande kontakt med varandra. Senare kan ambassadören resa tillbaka.'],
 [ch('q1', 'detail', 'Vem ansvarar för Sveriges utrikespolitik?', ['Regeringen', 'Kungen', 'Kommunerna', 'Ambassadören i Japan'],
     'I Sverige ansvarar regeringen för utrikespolitiken, och mycket av arbetet görs på Utrikesdepartementet.', 'スウェーデンの{外交政策|がいこうせいさく}は{政府|せいふ}が{責任|せきにん}を{持|も}っています。'),
  tf('q2', 'detail', 'Sverige och Japan skrev under ett fördrag redan på 1800-talet.', True,
     'Redan 1868 skrev länderna under ett fördrag om vänskap och handel.', '1868{年|ねん}に、{両国|りょうこく}は{友好|ゆうこう}と{通商|つうしょう}の{条約|じょうやく}に{署名|しょめい}しました。'),
  ch('q3', 'usage', 'Vad är ett statsbesök?', ['Ett högtidligt besök av en statschef', 'Ett möte i kommunen', 'En resa för experter', 'Ett besök på ett departement'],
     'Det mest högtidliga besöket är ett statsbesök.', '「statsbesök」は{国家元首|こっかげんしゅ}によるもっとも{格式|かくしき}の{高|たか}い{訪問|ほうもん}です。'),
  tf('q4', 'inference', 'En diplomat med immunitet behöver inte följa lagarna i värdlandet.', False,
     'De måste ändå följa lagarna, och om en diplomat gör något allvarligt kan värdlandet utvisa henne.', '{外交官|がいこうかん}も{法律|ほうりつ}を{守|まも}らなければならず、{重大|じゅうだい}なことをすれば{追放|ついほう}されます。'),
  ch('q5', 'inference', 'Varför kallar ett land hem sin ambassadör?', ['För att visa att det är missnöjt', 'För att ambassadören ska få semester', 'För att bryta all kontakt för alltid', 'För att göra ett statsbesök'],
     'Det är ett tydligt sätt att visa att man är missnöjd, men länderna har fortfarande kontakt med varandra.', '{大使|たいし}を{呼|よ}び{戻|もど}すのは、{不満|ふまん}をはっきり{示|しめ}す{方法|ほうほう}です。')])
conv = ('Du och en vän läser en nyhet om att två länder har blivit osams.',
 ['Vad kan länder göra när de blir osams?', 'Är det rätt att diplomater har immunitet? Varför?',
  'Vilka länder tycker du att Sverige eller Japan borde ha bättre kontakter med?', 'Vad borde en delegation prata om när den besöker ett annat land?'])
fo(251, 'fordrag-och-avtal', 'Fördrag och avtal', '{条約|じょうやく}と{協定|きょうてい}',
   'Lär dig berätta om hur länder har kontakt med varandra genom fördrag, besök och diplomater, och vad som händer när de blir osams.',
   '{国|くに}どうしが{条約|じょうやく}、{訪問|ほうもん}、{外交官|がいこうかん}を{通|つう}じてどのように{関係|かんけい}を{持|も}ち、{対立|たいりつ}したときに{何|なに}が{起|お}こるかを{話|はな}せるようになります。',
   'C1', reading, conv, tags=['politik', 'internationellt', 'japan'],
   factSources=[('Sverige(-Norge) och Japan slöt ett vänskaps- och handelsfördrag 1868', 'Sveriges ambassad i Tokyo / Utrikesdepartementet', 'aldrig')])
