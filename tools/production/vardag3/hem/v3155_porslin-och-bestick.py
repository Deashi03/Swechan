import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Kalas med den fina servisen', [
 'Eriks mamma fyller sjuttio år, och familjen har kalas hemma på söndagen. Aiko tar fram den fina servisen som de fick när de gifte sig. Den har ett blått mönster och används bara till fest.',
 'Mia hjälper till att duka. Vid varje plats ställer hon en kopp på ett tefat och en assiett för kakan. Bredvid lägger hon en dessertsked till tårtan. – Glöm inte smörkniven till brödet, säger Aiko.',
 'När Mia tar fram koppar ser hon att en av dem är kantstött. – Den kan vi inte använda, säger hon. Hon ställer den längst in i skåpet och tar en annan.',
 'Till vardags dricker familjen kaffe och te ur stora muggar, men i dag är allt finare. Erik ställer en karaff med vatten mitt på bordet. Besticken ligger rakt bredvid tallrikarna.',
 'Klockan tre ringer det på dörren. Gästerna kommer in, och den första som säger något är Eriks farbror. – Grattis! Men var är toaletten? Jag har suttit i bilen i två timmar. Alla skrattar, och Leo visar honom vägen.'],
 [ch('q1', 'detail', 'När använder familjen den fina servisen?', ['Bara till fest', 'Varje dag', 'Bara på morgonen', 'Bara när Mia vill'],
     'Den har ett blått mönster och används bara till fest.', '{青|あお}い{模様|もよう}の{食器|しょっき}セットは、お{祝|いわ}いのときだけ{使|つか}います。'),
  ch('q2', 'detail', 'Vad ställer Mia koppen på?', ['Ett tefat', 'En assiett', 'En mugg', 'En karaff'],
     'Vid varje plats ställer hon en kopp på ett tefat och en assiett för kakan.', 'ミアはカップをソーサーの{上|うえ}に{置|お}きます。'),
  ch('q3', 'usage', 'Varför använder Mia inte en av kopparna?', ['Den är kantstött.', 'Den är smutsig.', 'Den är för stor.', 'Den hör inte till servisen.'],
     'När Mia tar fram koppar ser hon att en av dem är kantstött.', 'ふちが{欠|か}けているので、そのカップは{使|つか}いません。'),
  tf('q4', 'detail', 'Familjen dricker kaffe ur muggar på kalaset.', False,
     'Till vardags dricker familjen kaffe och te ur stora muggar, men i dag är allt finare.', 'マグカップを{使|つか}うのはふだんの{日|ひ}で、{今日|きょう}はもっと{上品|じょうひん}な{食器|しょっき}を{使|つか}います。'),
  tf('q5', 'inference', 'Farbrodern behöver gå på toaletten efter den långa resan.', True,
     'Jag har suttit i bilen i två timmar.', '2{時間|じかん}{車|くるま}に{乗|の}っていたので、すぐにトイレに{行|い}きたいのです。')])
conv = ('Ni pratar om porslin, bestick och om att duka till fest.',
 ['Har du en fin servis som du bara använder till fest?', 'Hur dukar man till fest i Japan? Vad är annorlunda i Sverige?', 'Vad gör du med en kopp som har blivit kantstött?', 'Dricker du kaffe eller te ur mugg eller kopp?'])
v3(155, 'porslin-och-bestick', 'Porslin och bestick', '{食器|しょっき}とカトラリー',
   'Lär dig duka ett bord till fest, säga vad olika saker på bordet heter och prata om porslin som man har till vardags och till fest.',
   'お{祝|いわ}いのテーブルを{準備|じゅんび}し、テーブルの{上|うえ}のいろいろな{物|もの}の{名前|なまえ}を{言|い}って、ふだん{用|よう}とお{祝|いわ}い{用|よう}の{食器|しょっき}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'hemmet', 'kök'])
