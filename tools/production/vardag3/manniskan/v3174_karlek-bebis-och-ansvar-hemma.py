import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.kolik.2', defSv='Mycket stark smärta i magen som kommer och går, till exempel när en liten sten har fastnat inne i kroppen.',
    defJa='{体|からだ}の{中|なか}で{小|ちい}さな{石|いし}が{詰|つ}まったときなどに{起|お}こる、{強|つよ}くなったり{弱|よわ}くなったりするお{腹|なか}の{激|はげ}しい{痛|いた}み。',
    examples=[{'sv': 'Han fick kolik och åkte till sjukhuset.', 'ja': '{彼|かれ}は{激|はげ}しい{腹痛|ふくつう}に{襲|おそ}われ、{病院|びょういん}へ{行|い}きました。'}])
fix('s.bli-torr.1', defSv='Inte behöva blöja längre, eftersom man kan gå på toaletten själv.',
    defJa='{自分|じぶん}でトイレに{行|い}けるようになり、もうおむつがいらなくなる。')
fix('s.förälskelse.1', explanation={
    'sv': 'Förälskelse betyder den starka känslan i början av en kärlek, när man tänker på personen hela tiden och har fjärilar i magen. Förälskelse går ofta över efter en tid, och då kan den bli till en lugnare kärlek. Adjektivet är förälskad.',
    'ja': '「förälskelse」は、{恋|こい}の{始|はじ}まりの{強|つよ}い{気持|きも}ちで、{相手|あいて}のことをいつも{考|かんが}え、{胸|むね}がどきどきする{状態|じょうたい}です。しばらくするとおさまることが{多|おお}く、もっと{落|お}ち{着|つ}いた{愛|あい}に{変|か}わることもあります。{形容詞|けいようし}は「förälskad」です。'})
reading = ('Sofia och Daniel blir föräldrar', [
 'Sofia och Daniel träffades på en fest för fem år sedan. Det var en stark förälskelse från början. Daniel var så kärlekskrank att han inte kunde äta. Nu har de en dotter som heter Ida.',
 'De första månaderna var tunga. Ida hade kolik och grät flera timmar varje kväll. Det enda som hjälpte var att bära henne i bärselen. Då somnade hon nästan direkt. På dagen gick de långa promenader med barnvagnen.',
 'När Ida var ett år gick Sofia tillbaka till jobbet. Daniel blev hemmapappa i sex månader. – Det var den bästa tiden i mitt liv, säger han. Men det var också mer jobb än jag trodde.',
 'Daniels mormor var hemmafru på 1950-talet. Hans mamma jobbade heltid och gjorde nästan allt hemma också. Det var dubbelarbete. – Så vill vi inte ha det, säger Sofia. Vi delar på allt.',
 'Nu är Ida två och ett halvt år. Hon har blivit torr och är stolt över det. Sofias mamma avlastar familjen genom att hämta Ida på förskolan på fredagar. Då får Sofia och Daniel en kväll för sig själva.',
 ], [
  ch('q1', 'detail', 'Vad hjälpte när Ida hade kolik?', ['Att bära henne i bärselen', 'Att ge henne mat', 'Att köra henne i bilen', 'Att lägga henne i sängen'],
     'Det enda som hjälpte var att bära henne i bärselen.', '{抱|だ}っこひもで{抱|だ}っこすることだけが{効|き}きました。'),
  tf('q2', 'detail', 'Daniel var hemmapappa i ett år.', False,
     'Daniel blev hemmapappa i sex månader.', 'ダニエルが{家|いえ}で{子育|こそだ}てをしたのは6か{月|げつ}です。'),
  ch('q3', 'usage', 'Varför hade Daniels mamma dubbelarbete?', ['Hon jobbade heltid och gjorde nästan allt hemma också.', 'Hon hade två jobb.', 'Hon var hemmafru.', 'Hon tog hand om två familjer.'],
     'Hans mamma jobbade heltid och gjorde nästan allt hemma också.', 'フルタイムで{働|はたら}きながら、{家|いえ}のこともほとんど{一人|ひとり}でしていたからです。'),
  tf('q4', 'detail', 'Ida behöver inte blöja längre.', True,
     'Hon har blivit torr och är stolt över det.', 'イーダはおむつが{取|と}れました。'),
  ch('q5', 'inference', 'Hur hjälper Sofias mamma familjen?', ['Hon hämtar Ida på förskolan på fredagar.', 'Hon lagar mat varje dag.', 'Hon bor hos dem.', 'Hon betalar förskolan.'],
     'Sofias mamma avlastar familjen genom att hämta Ida på förskolan på fredagar.', '{金曜日|きんようび}に{保育園|ほいくえん}へイーダを{迎|むか}えに{行|い}き、{家族|かぞく}の{負担|ふたん}を{軽|かる}くしています。'),
 ])
conv = ('Ni pratar om att få barn och om hur man delar på ansvaret hemma.',
 ['Vem gjorde mest hemma när du var liten?', 'Vad tycker du om att vara hemmapappa eller hemmafru?', 'Vem kan avlasta en familj med små barn?', 'Hur delar föräldrar på ansvaret i Japan och i Sverige?'])
v3(174, 'karlek-bebis-och-ansvar-hemma', 'Kärlek, bebis och ansvar hemma', '{恋|こい}、{赤|あか}ちゃん、{家庭|かてい}での{役割|やくわり}',
   'Lär dig berätta om förälskelse och livet med en liten bebis, och prata om hur föräldrar delar på arbetet hemma, förr och nu.',
   '{恋|こい}をしたときの{気持|きも}ちや{赤|あか}ちゃんとの{生活|せいかつ}について{話|はな}し、{昔|むかし}と{今|いま}で{親|おや}が{家|いえ}の{仕事|しごと}をどう{分|わ}けているかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['familj', 'barn', 'jämställdhet'])
