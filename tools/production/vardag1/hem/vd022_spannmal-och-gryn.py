import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.skörda.1', defSv='Ta in det som har växt i jorden, när det är färdigt.',
    defJa='{土|つち}で{育|そだ}ったものが{実|みの}ったときに{取|と}り{入|い}れる。',
    examples=[{'sv': 'Mormor skördar potatisen i augusti.', 'ja': 'おばあちゃんは8{月|がつ}にじゃがいもを{収穫|しゅうかく}します。'}],
    frame={'subject': 'Hon', 'complement': 'potatisen'})
fix('s.korn.2', examples=[{'sv': 'Korn växer bra i Sverige.', 'ja': '{大麦|おおむぎ}はスウェーデンでよく{育|そだ}ちます。'}])
fix('s.böna.1', defSv='Ett litet frö som man äter. Bönor kan vara vita, bruna, röda eller gröna.',
    defJa='{食|た}べる{小|ちい}さな{種|たね}。{白|しろ}、{茶色|ちゃいろ}、{赤|あか}、{緑|みどり}のものがある。')
reading = ('Från jorden till bordet', [
 'Eriks farbror Anders har en gård på landet. Där odlar han spannmål: vete, råg, havre och korn. Han odlar också bönor. En dag i augusti hälsar Aiko och Erik på honom.',
 '– Nu skördar vi, säger Anders. Kornen är torra och hårda. Då är de färdiga.',
 'Förr malde man spannmålen i en kvarn nära gården. I dag åker den till en stor fabrik. Där maler man den till mjöl eller gör gryn av den.',
 'På morgonen äter de frukost tillsammans. Anders har kokat gryn av havre, och han äter dem med mjölk. På bordet finns också bröd av råg och vete. – Mjölet kommer från min egen gård, säger han stolt.',
 '– Vad äter man till frukost i Japan? frågar Anders. – Ofta fisk och soppa, säger Aiko. Och ibland bönor.',
 'Till middag lagar de en soppa med bönor från gården. – Nästan allt vi har ätit i dag har vuxit här, säger Aiko.'],
 [ch('q1', 'detail', 'När är kornen färdiga, enligt Anders?', ['När de är torra och hårda', 'När de är gröna och mjuka', 'När det har regnat', 'När det är vinter'],
     'Kornen är torra och hårda.', '{粒|つぶ}が{乾|かわ}いて{固|かた}くなったら、{収穫|しゅうかく}の{時期|じき}です。'),
  ch('q2', 'detail', 'Vad gör man med spannmålen i fabriken?', ['Man maler den till mjöl eller gör gryn av den.', 'Man odlar den.', 'Man kokar soppa av den.', 'Man ger den till fåglarna.'],
     'Där maler man den till mjöl eller gör gryn av den.', '{工場|こうじょう}では{穀物|こくもつ}を{粉|こな}にひいたり、ひき{割|わ}りにしたりします。'),
  tf('q3', 'usage', 'Förr gjorde man mjöl i en kvarn.', True,
     'Förr malde man spannmålen i en kvarn nära gården.', '{昔|むかし}は{農場|のうじょう}の{近|ちか}くの{製粉所|せいふんじょ}で{穀物|こくもつ}をひいて{粉|こな}にしていました。'),
  tf('q4', 'detail', 'Anders har köpt mjölet i en affär.', False,
     '– Mjölet kommer från min egen gård, säger han stolt.', '{小麦粉|こむぎこ}はアンデシュ{自身|じしん}の{農場|のうじょう}のものです。'),
  ch('q5', 'inference', 'Vad menar Aiko med att nästan allt har vuxit här?', ['Maten kommer från Anders gård.', 'Maten är köpt i Japan.', 'De har ätit mycket.', 'Anders har en stor affär.'],
     '– Nästan allt vi har ätit i dag har vuxit här, säger Aiko.', 'その{日|ひ}に{食|た}べたものはほとんどアンデシュの{農場|のうじょう}で{育|そだ}ったという{意味|いみ}です。')])
conv = ('Ni pratar om spannmål och frukost: vad man äter till frukost i Sverige och i Japan, bröd och ris, och var maten kommer ifrån.',
 ['Vad äter du helst till frukost?', 'Hur viktigt är ris i Japan, och vad motsvarar det i Sverige?',
  'Har du ätit gröt eller knäckebröd? Vad tyckte du?', 'Vet du var maten du äter kommer ifrån?'])
vd(22, 'spannmal-och-gryn', 'Spannmål och gryn', '{穀物|こくもつ}とひき{割|わ}り',
   'Lär dig berätta hur spannmål går från gården till frukostbordet och vilken mat man gör av den.',
   '{穀物|こくもつ}が{農場|のうじょう}から{朝食|ちょうしょく}のテーブルに{届|とど}くまでと、そこからどんな{食|た}べ{物|もの}ができるかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['mat'])
