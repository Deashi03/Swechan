import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.app.1', defSv='Något som man har i mobilen, surfplattan eller datorn och använder till en viss sak, till exempel för att köpa biljetter eller läsa nyheter.',
    defJa='スマホやタブレット、パソコンに{入|い}れて、{切符|きっぷ}を{買|か}ったりニュースを{読|よ}んだりするなど、ある{目的|もくてき}のために{使|つか}うもの。',
    examples=[{'sv': 'Jag köper bussbiljetter i en app.', 'ja': 'バスの{切符|きっぷ}はアプリで{買|か}っています。'}])
fix('s.garderob.3', examples=[{'sv': 'Hela hennes garderob är svart.', 'ja': '{彼女|かのじょ}の{持|も}っている{服|ふく}は、すべて{黒|くろ}です。'}])
fix('s.basutställning.1', explanation={
    'sv': 'En basutställning är den utställning som ett museum alltid har. Den visar det viktigaste som museet äger och står kvar i många år. Bredvid basutställningen har de flesta museer andra utställningar, som bara finns kvar några månader. Ordet används mest om museer, inte om konsthallar.',
    'ja': '「basutställning」は、{博物館|はくぶつかん}がいつも{見|み}せている{展示|てんじ}、つまり{常設展|じょうせつてん}です。{館|かん}のいちばん{大切|たいせつ}な{所蔵品|しょぞうひん}を{見|み}せ、{何年|なんねん}も{続|つづ}きます。そのほかに、{数|すう}か{月|げつ}だけのほかの{展示|てんじ}を{開|ひら}く{館|かん}が{多|おお}いです。おもに{博物館|はくぶつかん}について{使|つか}い、{美術館|びじゅつかん}にはあまり{使|つか}いません。'})
reading = ('En dag vid kusten', [
 'Anna och Kenji är på semester i en liten stad vid kusten. Den första morgonen går de till turistbyrån vid torget. Kvinnan där är vänlig och ger dem en gratis karta.',
 'Hon informerar dem också om veckans evenemang: en konsert i parken på lördag och en loppis i hamnen på söndag. – Allt finns också i stadens app, säger hon. Där kan ni se vad som händer varje dag.',
 'På förmiddagen åker de på sightseeing med båt. Båten går runt de små öarna, och en guide berättar om fyren och de gamla husen vid vattnet.',
 'Efter lunch går de till stadens museum. Entrén är gratis för barn, men vuxna får betala. Anna och Kenji lämnar jackorna i garderoben och får en nummerlapp. Kenji tar en audioguide på japanska, men Anna väljer visningen klockan två.',
 'Basutställningen handlar om fiske och båtar förr i tiden. – Den här utställningen har funnits här i trettio år, säger guiden. Efteråt pratar de om det de har hört. Kenji vet nu mycket om båtarna, och Anna har hört många roliga historier. – Nästa gång går vi båda på visningen, säger Kenji.'],
 [ch('q1', 'detail', 'Vad får Anna och Kenji på turistbyrån?', ['En gratis karta', 'En biljett till båten', 'En audioguide', 'En nummerlapp'],
     'Kvinnan där är vänlig och ger dem en gratis karta.', '{無料|むりょう}の{地図|ちず}をもらいます。'),
  ch('q2', 'usage', 'Vad gör de med jackorna på museet?', ['De lämnar dem i garderoben', 'De har dem på sig hela tiden', 'De hänger dem i båten', 'De lämnar dem på turistbyrån'],
     'Anna och Kenji lämnar jackorna i garderoben och får en nummerlapp.', 'クロークに{上着|うわぎ}を{預|あず}けて、{番号札|ばんごうふだ}をもらいます。'),
  tf('q3', 'detail', 'Kenji går på visningen klockan två.', False,
     'Kenji tar en audioguide på japanska, men Anna väljer visningen klockan två.', 'ケンジは{日本語|にほんご}の{音声|おんせい}ガイドを{使|つか}い、ガイドツアーに{参加|さんか}するのはアンナです。'),
  ch('q4', 'inference', 'Varför är utställningen om fiske museets basutställning?', ['Den har funnits på museet länge', 'Den är gratis för alla', 'Den är bara för barn', 'Den finns bara i appen'],
     '– Den här utställningen har funnits här i trettio år, säger guiden.', '30{年|ねん}もずっと{同|おな}じ{場所|ばしょ}にある{常設展|じょうせつてん}だからです。'),
  tf('q5', 'inference', 'Anna och Kenji fick höra olika saker på museet.', True,
     'Kenji vet nu mycket om båtarna, och Anna har hört många roliga historier.', 'ケンジは{船|ふね}についてよく{知|し}り、アンナはおもしろい{話|はなし}をたくさん{聞|き}きました。')])
conv = ('Den ena är turist och den andra arbetar på en turistbyrå.',
 ['Vad är mest värt att se i din stad? Ge turisten tips.', 'Använder du hellre en app eller turistbyrån när du reser?',
  'Tar du hellre en audioguide eller går du på en visning på ett museum? Varför?', 'Vad kan man göra gratis i din stad?'])
vd(189, 'turistbyran-och-museet', 'Turistbyrån och museet', '{観光案内所|かんこうあんないじょ}と{博物館|はくぶつかん}',
   'Lär dig att fråga efter information på en resa och att klara ett besök på ett museum, från biljetten till utställningen.',
   '{旅行先|りょこうさき}で{情報|じょうほう}をたずね、{入場|にゅうじょう}から{展示|てんじ}まで、{博物館|はくぶつかん}での{見学|けんがく}ができるようになります。',
   'B1', reading, conv, tags=['resor', 'turism', 'museum'])
