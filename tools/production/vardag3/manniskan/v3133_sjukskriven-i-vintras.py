import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.astmatiker.1', defSv='En person som har en sjukdom som gör att det ibland blir svårt att andas, till exempel av damm, kyla eller träning.', defJa='ほこりや{寒|さむ}さや{運動|うんどう}などで、ときどき{息|いき}が{苦|くる}しくなる{病気|びょうき}（{喘息|ぜんそく}）のある{人|ひと}。')
fix('s.astmaanfall.1', defSv='När en astmatiker plötsligt får mycket svårt att andas.', defJa='{喘息|ぜんそく}の{人|ひと}が、{急|きゅう}にとても{息|いき}が{苦|くる}しくなること。')
reading = ('En svår vinter', [
 'I januari är det stor smittspridning på Jonas jobb. Många är förkylda, och flera har fått covid. Chefen sätter upp en lapp: ”Stanna hemma om du är sjuk, och hosta i armvecket!”',
 'Jonas är astmatiker, och han är rädd för att bli sjuk. En måndag får han feber och hosta. Först tror läkaren att det bara är en vanlig förkylning, men det visar sig vara en feldiagnos. Ett test visar att han har covid.',
 'På onsdagen får han ett astmaanfall mitt i natten. Han kan nästan inte andas, och hans sambo ringer 112. Han får hjälp på sjukhuset, och efter några timmar mår han bättre.',
 'Läkaren bestämmer sig för att sjukskriva honom i två veckor. Eftersom sjukskrivningen är längre än en vecka behöver chefen ett läkarintyg.',
 'Läkaren vill också att Jonas ska träffa en specialist, så att han får färre anfall i framtiden. Men det är lång vårdkö, och han får vänta i nästan tre månader. – Det är för länge, tycker Jonas.'],
 [ch('q1', 'detail', 'Vad står det på chefens lapp?', ['Att man ska stanna hemma om man är sjuk och hosta i armvecket', 'Att alla ska komma till jobbet fast de är sjuka', 'Att alla ska ta ett test', 'Att man ska äta mer frukt'],
     'Chefen sätter upp en lapp: ”Stanna hemma om du är sjuk, och hosta i armvecket!”', '{上司|じょうし}は「{具合|ぐあい}が{悪|わる}ければ{家|いえ}にいること、{咳|せき}はひじの{内側|うちがわ}ですること」という{紙|かみ}を{貼|は}ります。'),
  ch('q2', 'usage', 'Vad betyder det att läkaren först ställde en feldiagnos?', ['Läkaren trodde att det var en annan sjukdom', 'Läkaren gav fel medicin', 'Läkaren kom för sent', 'Läkaren skrev fel namn'],
     'Först tror läkaren att det bara är en vanlig förkylning, men det visar sig vara en feldiagnos.', '「feldiagnos」は{誤診|ごしん}のことです。{医者|いしゃ}は{最初|さいしょ}、ただの{風邪|かぜ}だと{思|おも}いましたが、{実際|じっさい}はコロナでした。'),
  tf('q3', 'detail', 'Jonas får hjälp på sjukhuset.', True,
     'Han får hjälp på sjukhuset, och efter några timmar mår han bättre.', 'ヨナスは{救急|きゅうきゅう}で{手当|てあ}てを{受|う}け、{数時間後|すうじかんご}には{楽|らく}になりました。'),
  ch('q4', 'inference', 'Varför behöver chefen ett läkarintyg?', ['Jonas är sjukskriven längre än en vecka', 'Jonas har bytt jobb', 'Chefen är också sjuk', 'Jonas vill ha semester'],
     'Eftersom sjukskrivningen är längre än en vecka behöver chefen ett läkarintyg.', '{病気休暇|びょうききゅうか}が1{週間|しゅうかん}より{長|なが}いので、{診断書|しんだんしょ}が{必要|ひつよう}です。'),
  tf('q5', 'inference', 'Jonas är nöjd med väntetiden till specialisten.', False,
     '– Det är för länge, tycker Jonas.', 'ヨナスは{待|ま}ち{時間|じかん}が{長|なが}すぎると{思|おも}っています。')])
conv = ('Ni pratar om att vara sjuk och om vården.',
 ['Vad gör du för att inte smitta andra när du är förkyld?', 'Behöver man ett läkarintyg när man är sjuk i Japan?', 'Har du eller någon du känner fått en feldiagnos?',
  'Hur lång är vårdkön där du bor?'])
v3(133, 'sjukskriven-i-vintras', 'Sjuk och sjukskriven', '{病気|びょうき}と{病気休暇|びょうききゅうか}',
   'Lär dig prata om att vara sjuk länge, om sjukskrivning och läkarintyg, och om hur man undviker att smitta andra.',
   '{長|なが}く{病気|びょうき}になること、{病気休暇|びょうききゅうか}や{診断書|しんだんしょ}、そしてほかの{人|ひと}にうつさない{方法|ほうほう}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hälsa', 'sjukdom', 'arbete'],
   factSources=[('Arbetsgivaren behöver ett läkarintyg från och med den åttonde dagen av sjukperioden', 'Försäkringskassan, forsakringskassan.se', 'årligen')])
