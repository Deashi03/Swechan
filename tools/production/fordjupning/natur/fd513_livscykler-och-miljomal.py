import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från en enskild vara till hela landet', [
 'Hur mycket påverkar en mobiltelefon miljön? För att svara på det gör man en livscykelanalys. Man följer telefonen från vagga till grav: från gruvan där metallerna tas upp, via fabriken och transporten, till användningen hemma och till sist till återvinningen eller soporna.',
 'Analysen visar ofta något som många inte väntar sig. För en mobiltelefon kommer den största delen av utsläppen från tillverkningen, inte från användningen. Den viktigaste åtgärden är därför att använda telefonen länge. För en bil är det tvärtom: där kommer mest utsläpp från tiden när man kör den.',
 'Man kan också mäta en hel livsstil. Ett ekologiskt fotavtryck visar hur stor yta av jorden som behövs för att ge en person allt hon använder: mat, bostad, resor och saker. Om alla människor levde som svenskar gör i genomsnitt, skulle vi behöva flera jordklot.',
 'För hela landet har riksdagen bestämt svenska miljömål. Överst står generationsmålet: vi ska lämna över ett samhälle till nästa generation där man har löst de stora miljöproblemen. Under det finns sexton miljökvalitetsmål, som beskriver hur till exempel luften, skogen och havet ska må. Etappmålen är steg på vägen, som ska nås före ett visst år.',
 'Mål räcker inte. Kommuner, myndigheter och företag behöver ett konkret miljöarbete. Många gör en handlingsplan som säger vad som ska göras, vem som ska göra det och när det ska vara klart. Varje år följer man upp hur det har gått.'],
 [ch('q1', 'detail', 'Var kommer den största delen av utsläppen från för en mobiltelefon?', ['Från tillverkningen', 'Från användningen', 'Från återvinningen', 'Från transporten'],
     'För en mobiltelefon kommer den största delen av utsläppen från tillverkningen, inte från användningen.', '{携帯電話|けいたいでんわ}の{場合|ばあい}、{排出|はいしゅつ}の{大部分|だいぶぶん}は{使用|しよう}ではなく{製造|せいぞう}から{出|で}ます。'),
  tf('q2', 'detail', 'För en bil kommer mest utsläpp från tiden när man kör den.', True,
     'För en bil är det tvärtom: där kommer mest utsläpp från tiden när man kör den.', '{車|くるま}の{場合|ばあい}は{反対|はんたい}で、{走|はし}ることから{最|もっと}も{多|おお}く{排出|はいしゅつ}されます。'),
  ch('q3', 'usage', 'Vilket mål står överst bland de svenska miljömålen?', ['Generationsmålet', 'Ett etappmål', 'Ett miljökvalitetsmål', 'En handlingsplan'],
     'Överst står generationsmålet: vi ska lämna över ett samhälle till nästa generation där man har löst de stora miljöproblemen.', 'いちばん{上|うえ}にあるのは{世代目標|せだいもくひょう}で、{大|おお}きな{環境問題|かんきょうもんだい}を{解決|かいけつ}した{社会|しゃかい}を{次|つぎ}の{世代|せだい}に{渡|わた}すことです。'),
  ch('q4', 'usage', 'Vad visar ett ekologiskt fotavtryck?', ['Hur stor yta av jorden en person behöver', 'Hur långt en person går varje dag', 'Hur mycket en vara kostar', 'Hur många miljömål ett land har'],
     'Ett ekologiskt fotavtryck visar hur stor yta av jorden som behövs för att ge en person allt hon använder: mat, bostad, resor och saker.', 'エコロジカル・フットプリントは、{一人|ひとり}が{使|つか}うものすべてをまかなうのに{地球|ちきゅう}のどれだけの{面積|めんせき}が{必要|ひつよう}かを{示|しめ}します。'),
  tf('q5', 'inference', 'En svensk använder i genomsnitt mer av jordens resurser än det finns plats för om alla levde likadant.', True,
     'Om alla människor levde som svenskar gör i genomsnitt, skulle vi behöva flera jordklot.', 'みんなが{平均的|へいきんてき}なスウェーデン{人|じん}のように{暮|く}らすと、{地球|ちきゅう}がいくつも{必要|ひつよう}になります。')])
conv = ('Ni pratar om hur stor påverkan en vara eller en livsstil har på miljön.',
 ['Hur länge brukar du ha samma mobiltelefon?', 'Vad tror du är den största delen av ditt eget ekologiska fotavtryck?',
  'Har Japan miljömål som liknar de svenska?', 'Vilket miljömål tycker du är viktigast? Varför?'])
fd(513, 'livscykler-och-miljomal', 'Livscykler och miljömål', '{製品|せいひん}のライフサイクルと{環境目標|かんきょうもくひょう}',
   'Lär dig förklara hur man mäter en varas eller en livsstils påverkan på miljön och hur de svenska miljömålen är uppbyggda.',
   '{製品|せいひん}や{生活|せいかつ}のしかたが{環境|かんきょう}に{与|あた}える{影響|えいきょう}をどう{測|はか}るか、スウェーデンの{環境目標|かんきょうもくひょう}がどのようにできているかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['miljö', 'miljömål'],
   factSources=[('Sveriges miljömål består av ett generationsmål, sexton miljökvalitetsmål och etappmål.', 'Naturvårdsverket, sverigesmiljomal.se', 'årligen')])
