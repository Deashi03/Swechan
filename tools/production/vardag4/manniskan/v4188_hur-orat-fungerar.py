import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Ida och den stora modellen', [
 'Ida är fem år och har haft ont i örat hela natten. På morgonen går hennes pappa Ali med henne till vårdcentralen. Läkaren tittar in i örat med en liten lampa. – Det är en öroninflammation, säger hon. Det är vanligt efter en förkylning.',
 'Ida är nyfiken, så läkaren tar fram en stor modell av ett öra. – Det här är ytterörat, det du kan se. Längst ner sitter örsnibben, där många har örhängen. Här inne bildas också öronvax, som skyddar örat.',
 '– Bakom trumhinnan finns mellanörat. Där sitter tre hörselben, de minsta benen i hela kroppen. Det är här du har inflammationen nu, och därför gör det så ont.',
 '– Längst in är innerörat. Där finns snäckan, som ser ut som ett litet skal och gör ljudet till signaler till hjärnan. Bredvid sitter balansorganet. Det är därför man blir yr när man snurrar runt länge.',
 'I väntrummet hänger en gammal lapp från pandemin om massvaccination i idrottshallen. Ali berättar för Ida att han själv fick sin spruta där. Men nu är det glass som gäller, tycker Ida.'],
 [ch('q1', 'detail', 'Vad har Ida för sjukdom?', ['Öroninflammation', 'Förkylning', 'Ont i halsen', 'Feber'],
     '– Det är en öroninflammation, säger hon.', 'イーダは{中耳炎|ちゅうじえん}です。'),
  ch('q2', 'usage', 'Var sitter örsnibben?', ['Längst ner på ytterörat', 'Bakom trumhinnan', 'I innerörat', 'Bredvid snäckan'],
     'Längst ner sitter örsnibben, där många har örhängen.', '{耳|みみ}たぶは{外耳|がいじ}のいちばん{下|した}にあります。'),
  tf('q3', 'detail', 'Hörselbenen är de minsta benen i kroppen.', True,
     'Där sitter tre hörselben, de minsta benen i hela kroppen.', '{耳小骨|じしょうこつ}は{体|からだ}でいちばん{小|ちい}さな{骨|ほね}です。'),
  ch('q4', 'inference', 'Varför blir man yr när man snurrar runt länge?', ['Balansorganet i innerörat blir förvirrat.', 'Öronvaxet rör sig.', 'Örsnibben blir kall.', 'Hörselbenen går sönder.'],
     'Det är därför man blir yr när man snurrar runt länge.', '{内耳|ないじ}の{平衡器官|へいこうきかん}が{頭|あたま}の{動|うご}きを{感|かん}じるので、ぐるぐる{回|まわ}るとめまいがします。'),
  tf('q5', 'inference', 'Ali fick sin spruta på vårdcentralen.', False,
     'Ali berättar för Ida att han själv fick sin spruta där.', 'アリは{体育館|たいいくかん}での{集団予防接種|しゅうだんよぼうせっしゅ}で{注射|ちゅうしゃ}を{受|う}けました。')])
conv = ('Ni pratar om öronen och om att höra bra.',
 ['Har du haft öroninflammation? Hur kändes det?', 'Vad gör du för att skydda öronen mot höga ljud?',
  'Har du hål i örsnibbarna?', 'Hur gick massvaccinationen till i Japan under pandemin?'])
v4(188, 'hur-orat-fungerar', 'Hur örat fungerar', '{耳|みみ}のしくみ',
   'Lär dig örats delar och förstå när en läkare förklarar hur vi hör och håller balansen.',
   '{耳|みみ}の{部分|ぶぶん}の{名前|なまえ}を{覚|おぼ}え、{聞|き}こえやバランスのしくみについての{医者|いしゃ}の{説明|せつめい}を{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['vardag', 'kroppen', 'hälsa'])
