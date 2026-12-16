import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.virusinfektion.1', examples=[
 {'sv': 'Medicin mot bakterier hjälper inte mot en virusinfektion.', 'ja': '{細菌|さいきん}に{効|き}く{薬|くすり}は、ウイルス{感染|かんせん}には{効|き}きません。'}],
 explanation={'sv': 'En virusinfektion kommer av virus, till exempel en förkylning, influensa eller covid. Medicin som dödar bakterier hjälper inte mot virus.',
  'ja': 'ウイルス{感染|かんせん}はウイルスによって{起|お}こります。たとえば{風邪|かぜ}、インフルエンザ、コロナです。{細菌|さいきん}を{殺|ころ}す{薬|くすり}は、ウイルスには{効|き}きません。'})
fix('s.bakteriofag.1', explanation={
 'sv': 'En bakteriofag är ett virus som infekterar bakterier och inte människor. Många bakteriofager har ett huvud med arvsmassa, ett rör och tunna ben, så att de ser ut som en liten maskin. Bakteriofagen sätter sig på bakterien och sprutar in sin arvsmassa. Forskare undersöker om bakteriofager kan användas mot bakterier som vanlig medicin inte längre biter på.',
 'ja': 'バクテリオファージは、{人間|にんげん}ではなく{細菌|さいきん}に{感染|かんせん}するウイルスです。{多|おお}くのファージは、{遺伝情報|いでんじょうほう}の{入|はい}った{頭|あたま}、{管|くだ}、{細|ほそ}い{脚|あし}をもち、{小|ちい}さな{機械|きかい}のように{見|み}えます。ファージは{細菌|さいきん}にとりついて、{遺伝情報|いでんじょうほう}を{注入|ちゅうにゅう}します。ふつうの{薬|くすり}がもう{効|き}かない{細菌|さいきん}に{使|つか}えないか、{研究|けんきゅう}が{進|すす}められています。'})
reading = ('Virus – inte riktigt levande', [
 'Alla bakterier är inte farliga. I tarmen lever miljarder bakterier som tillsammans kallas tarmfloran. De hjälper till att bryta ner maten och skyddar oss mot andra bakterier. Mjölksyrabakterier är ett annat exempel på nyttiga bakterier. De gör mjölk till yoghurt och fil och finns också naturligt i tarmen.',
 'Ett virus är något helt annat än en bakterie. Det är ingen cell, och det är så litet att man inte kan se det i ett vanligt mikroskop. Först när elektronmikroskopet kom på 1930-talet kunde forskarna se hur virus ser ut. Ett virus består bara av arvsmassa och ett proteinhölje som skyddar den.',
 'Ett virus kan inte äta, växa eller bli fler på egen hand. Därför diskuterar forskare om virus verkligen är levande. För att bli fler måste viruset infektera en cell, som då kallas värdcell. Viruset får värdcellen att göra nya virus i stället för det som cellen brukar göra. Till slut går cellen ofta sönder, och tusentals nya virus kommer ut.',
 'Vissa virus angriper inte människor, utan bara bakterier. De kallas bakteriofager. En bakteriofag sätter sig på en bakterie och sprutar in sin arvsmassa. Forskare undersöker om man kan använda bakteriofager för att behandla svåra infektioner.',
 'Den vanligaste virusinfektionen hos människor är förkylning. Viruset infekterar cellerna i näsan och halsen, och man får snuva och ont i halsen. Medicin som dödar bakterier hjälper inte mot virus. Det bästa är oftast att vila, dricka mycket och vänta tills kroppen själv har blivit av med viruset.'],
 [ch('q1', 'detail', 'Vad gör tarmfloran, enligt texten?', ['Den hjälper till att bryta ner maten', 'Den gör mjölk till yoghurt', 'Den gör nya virus', 'Den gör oss förkylda'],
     'De hjälper till att bryta ner maten och skyddar oss mot andra bakterier.', '{腸内細菌|ちょうないさいきん}は{食|た}べ{物|もの}の{分解|ぶんかい}を{助|たす}け、ほかの{細菌|さいきん}からわたしたちを{守|まも}ります。'),
  ch('q2', 'detail', 'Vad består ett virus av?', ['Arvsmassa och ett proteinhölje', 'En cell med en flagell', 'Tusentals små bakterier', 'Protein och fett från värdcellen'],
     'Ett virus består bara av arvsmassa och ett proteinhölje som skyddar den.', 'ウイルスは{遺伝情報|いでんじょうほう}と、それを{守|まも}るタンパク{質|しつ}の{殻|から}だけでできています。'),
  tf('q3', 'inference', 'Man kan se ett virus i ett vanligt mikroskop.', False,
     'Det är ingen cell, och det är så litet att man inte kan se det i ett vanligt mikroskop.', 'ウイルスはとても{小|ちい}さいので、ふつうの{顕微鏡|けんびきょう}では{見|み}えません。{電子顕微鏡|でんしけんびきょう}が{必要|ひつよう}です。'),
  ch('q4', 'usage', 'Vad är en värdcell?', ['En cell som ett virus använder för att bli fler', 'En cell som skyddar kroppen mot virus', 'En bakterie som lever i tarmen', 'Ett virus som angriper bakterier'],
     'För att bli fler måste viruset infektera en cell, som då kallas värdcell.', 'ウイルスが{増|ふ}えるために{感染|かんせん}する{細胞|さいぼう}を{宿主細胞|しゅくしゅさいぼう}と{言|い}います。'),
  tf('q5', 'detail', 'Medicin mot bakterier hjälper inte mot förkylning.', True,
     'Medicin som dödar bakterier hjälper inte mot virus.', '{風邪|かぜ}はウイルスによるので、{細菌|さいきん}を{殺|ころ}す{薬|くすり}は{効|き}きません。')])
conv = ('Ni pratar om virus, bakterier och om hur man tar hand om sig när man är sjuk.',
 ['Vad gör du när du har fått en förkylning?', 'Äter du mat med mjölksyrabakterier, till exempel yoghurt eller natto?',
  'Tycker du att virus är levande? Varför eller varför inte?', 'Vad gör man i Japan för att inte sprida virus till andra?'])
fd(241, 'virus-och-viruspartiklar', 'Virus och viruspartiklar', 'ウイルスとウイルス{粒子|りゅうし}',
   'Lär dig förklara skillnaden mellan virus och bakterier och beskriva hur ett virus tar sig in i en cell och blir fler.',
   'ウイルスと{細菌|さいきん}の{違|ちが}いを{説明|せつめい}し、ウイルスがどのように{細胞|さいぼう}に{入|はい}り{込|こ}んで{増|ふ}えるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'virus'])
