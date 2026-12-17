import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.brukare.1', explanation={
    'sv': 'Brukare är ett ord som används i äldreomsorgen och i hemtjänsten för den som får hjälp. Ordet visar att personen inte bara är patient, utan själv ska få vara med och bestämma om sin vardag.',
    'ja': '「brukare」は、{高齢者介護|こうれいしゃかいご}や{訪問介護|ほうもんかいご}で、{支援|しえん}を{受|う}ける{人|ひと}を{指|さ}す{言葉|ことば}です。その{人|ひと}がただの{患者|かんじゃ}ではなく、{自分|じぶん}の{毎日|まいにち}の{生活|せいかつ}について{一緒|いっしょ}に{決|き}める{人|ひと}であることを{表|あらわ}しています。'})
reading = ('Lena och Lars', [
 'Lena och Lars har varit gifta i femtio år. Lars arbetade länge på värmeverket i stan, där soporna går till förbränning och blir värme till husen. Men för två år sedan fick han demens, och nu behöver han mycket hjälp.',
 'Lena tar hand om honom hemma, men det är tungt. Därför får hon avlösning två eftermiddagar i veckan. Då kan hon träffa sina vänner eller ta en promenad.',
 'Lars är brukare i hemtjänsten. Hans kontaktperson heter Omar. Tillsammans med Lena och Lars har Omar skrivit en genomförandeplan. Där står det till exempel att Lars vill läsa tidningen i lugn och ro innan han duschar.',
 'De får också matdistribution, så att Lena inte behöver laga lunch varje dag. På natten kommer nattpatrullen två gånger för tillsyn. Lars har ett trygghetslarm runt handleden. Om han ramlar kan Lena trycka på knappen, och då kommer hjälp.',
 'Men Lars blir sämre. Han vaknar på natten och vill gå ut. Omar har pratat med Lena om ett demensboende. – Jag vill inte att han flyttar, säger Lena. Men jag vet inte hur länge jag orkar.'],
 [ch('q1', 'detail', 'Var arbetade Lars förut?', ['På värmeverket i stan', 'I hemtjänsten', 'På ett demensboende', 'I ett stort kök'],
     'Lars arbetade länge på värmeverket i stan, där soporna går till förbränning och blir värme till husen.', 'ラーシュは{長|なが}い{間|あいだ}、ごみを{燃|も}やして{家|いえ}を{暖|あたた}める{町|まち}の{熱供給所|ねつきょうきゅうじょ}で{働|はたら}いていました。'),
  ch('q2', 'usage', 'Vad är avlösning för Lena?', ['Tid då någon annan tar hand om Lars', 'Mat som körs hem', 'Ett larm runt handleden', 'En plan för hemtjänsten'],
     'Därför får hon avlösning två eftermiddagar i veckan.', '{週|しゅう}に{二回|にかい}、ほかの{人|ひと}がラーシュの{世話|せわ}を{代|か}わってくれるので、レーナは{休|やす}めます。'),
  tf('q3', 'detail', 'I genomförandeplanen står det vad Lars vill göra innan han duschar.', True,
     'Där står det till exempel att Lars vill läsa tidningen i lugn och ro innan han duschar.', '{実施計画|じっしけいかく}には、ラーシュがシャワーの{前|まえ}に{落|お}ち{着|つ}いて{新聞|しんぶん}を{読|よ}みたいと{書|か}いてあります。'),
  tf('q4', 'detail', 'Nattpatrullen kommer en gång i veckan.', False,
     'På natten kommer nattpatrullen två gånger för tillsyn.', '{夜間巡回|やかんじゅんかい}チームは、{毎晩|まいばん}{二回|にかい}{見守|みまも}りに{来|き}ます。'),
  ch('q5', 'inference', 'Hur känner sig Lena när Omar pratar om ett demensboende?', ['Hon vill inte, men hon är trött.', 'Hon är glad och lättad.', 'Hon är arg på Omar.', 'Hon tycker att Lars mår bra hemma.'],
     'Men jag vet inte hur länge jag orkar.', 'レーナはラーシュに{引|ひ}っ{越|こ}してほしくありませんが、いつまで{続|つづ}けられるかわからないほど{疲|つか}れています。')])
conv = ('Du pratar med en vän om hur man tar hand om äldre i familjen.',
 ['Vem i din familj behöver eller har behövt hjälp i vardagen?', 'Vad tycker du är viktigast när man får hjälp hemma?',
  'Vad kan en anhörig göra för att orka i längden?', 'Hur tar man hand om äldre i Japan jämfört med i Sverige?'])
v4(124, 'omsorg-om-aldre-i-vardagen', 'Omsorg om äldre i vardagen', '{日常|にちじょう}の{高齢者介護|こうれいしゃかいご}',
   'Lär dig förstå och prata om vilken hjälp en äldre person och hens anhöriga kan få från kommunen, hemma och på boende.',
   '{高齢者|こうれいしゃ}とその{家族|かぞく}が、{自宅|じたく}や{施設|しせつ}で{自治体|じちたい}からどんな{支援|しえん}を{受|う}けられるかを{理解|りかい}し、{話|はな}せるようになります。',
   'B2', reading, conv, tags=['samhälle', 'äldreomsorg', 'hemtjänst'])
