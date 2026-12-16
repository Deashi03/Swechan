import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.drejskiva.1', defSv='En rund skiva som snurrar, där man formar skålar och koppar av lera.',
    defJa='{粘土|ねんど}でお{椀|わん}やカップの{形|かたち}を{作|つく}るための、{回|まわ}る{丸|まる}い{台|だい}。')
fix('s.dreja.1', defSv='Forma en skål, en kopp eller något annat av lera på en drejskiva.',
    defJa='ろくろの{上|うえ}で、{粘土|ねんど}からお{椀|わん}やカップなどの{形|かたち}を{作|つく}る。')
fix('s.brännugn.1', defSv='En mycket varm ugn där man bränner skålar och koppar av lera, så att de blir hårda.',
    defJa='{粘土|ねんど}のお{椀|わん}やカップを{焼|や}いて{硬|かた}くするための、とても{熱|あつ}い{窯|かま}。')
fix('s.lergods.1', explanation={'sv': 'Lergods är en enkel sorts keramik. Den bränns vid ungefär tusen grader, är lätt att arbeta med och passar för nybörjare. Många röda krukor för blommor är av lergods. Porslin bränns vid högre värme och blir hårdare, vitare och tunnare.',
    'ja': '「lergods」は{簡単|かんたん}な{種類|しゅるい}の{焼|や}き{物|もの}です。{約|やく}1000{度|ど}で{焼|や}き、{扱|あつか}いやすいので{初心者|しょしんしゃ}に{向|む}いています。{花|はな}を{植|う}える{赤|あか}い{鉢|はち}の{多|おお}くは「lergods」です。「porslin（{磁器|じき}）」はもっと{高|たか}い{温度|おんど}で{焼|や}くので、より{硬|かた}く、{白|しろ}く、{薄|うす}くなります。'})

reading = ('Lera på kvällskursen', [
 'Yuki går en kvällskurs hos en keramiker i Malmö. Varje tisdag sitter hon vid drejskivan och försöker dreja en skål. De första skålarna blir sneda och går sönder, men till sist lyckas hon.',
 '– I Japan har vi mycket fin keramik, berättar Yuki. Min mormor har en servis som hon fick av sin mamma. Nu vill jag lära mig göra egna saker.',
 'Keramikern, som heter Ingrid, förklarar hur man gör. Först får skålen torka i en vecka. Sedan bränner man den en gång i brännugnen. Efter det glaserar man den och bränner den igen. Då blir glasyren blank och hård.',
 'På kursen gör de saker av lergods, som bränns vid låg värme. – Lergods är lätt att arbeta med, säger Ingrid. Porslin bränns vid högre värme och blir hårdare och vitare.',
 'Efter tio veckor har Yuki gjort tre skålar och en liten vas. Hon väljer en blå glasyr till vasen. När den kommer ut ur ugnen sätter hon några blommor i den och tar en bild till sin mormor.',
 ], [
  ch('q1', 'detail', 'Var sitter Yuki när hon drejar?', ['Vid drejskivan', 'Vid brännugnen', 'I butiken', 'Hemma i köket'],
     'Varje tisdag sitter hon vid drejskivan och försöker dreja en skål.', 'ろくろの{前|まえ}に{座|すわ}っています。'),
  ch('q2', 'detail', 'När glaserar man skålen?', ['Efter den första gången i brännugnen', 'Innan man drejar den', 'Medan man drejar den', 'Efter den andra gången i brännugnen'],
     'Efter det glaserar man den och bränner den igen.', '{一度|いちど}{窯|かま}で{焼|や}いてから{釉薬|ゆうやく}をかけ、もう{一度|いちど}{焼|や}きます。'),
  ch('q3', 'usage', 'Vad är skillnaden mellan lergods och porslin?', ['Porslin bränns vid högre värme.', 'Lergods är alltid vitt.', 'Porslin bränns inte.', 'Lergods är hårdare.'],
     'Porslin bränns vid högre värme och blir hårdare och vitare.', '{磁器|じき}のほうが{高|たか}い{温度|おんど}で{焼|や}くので、より{硬|かた}く{白|しろ}くなります。'),
  tf('q4', 'detail', 'Yuki lyckas med den första skålen.', False,
     'De första skålarna blir sneda och går sönder, men till sist lyckas hon.', '{最初|さいしょ}のお{椀|わん}はゆがんで{割|わ}れてしまいました。'),
  tf('q5', 'inference', 'Yuki vill visa vasen för sin mormor.', True,
     'När den kommer ut ur ugnen sätter hon några blommor i den och tar en bild till sin mormor.', 'ユキは{花瓶|かびん}の{写真|しゃしん}を{撮|と}って、おばあさんに{送|おく}ります。'),
 ])
conv = ('Ni pratar om keramik och hantverk, i Sverige och i Japan.',
 ['Har du provat att dreja? Hur gick det?', 'Vilken keramik från Japan tycker du om?', 'Har du något hemma som någon har gjort för hand?', 'Vad skulle du vilja lära dig på en kvällskurs?'])
v2(195, 'keramik-pa-kvallskurs', 'Keramik på kvällskurs', '{夜間講座|やかんこうざ}で{陶芸|とうげい}',
   'Lär dig berätta hur man gör keramik: hur man drejar, glaserar och bränner, och vad som skiljer olika sorters keramik åt.',
   '{焼|や}き{物|もの}の{作|つく}り{方|かた}、つまりろくろの{使|つか}い{方|かた}、{釉薬|ゆうやく}のかけ{方|かた}、{焼|や}き{方|かた}と、{焼|や}き{物|もの}の{種類|しゅるい}の{違|ちが}いについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'hantverk', 'keramik'],
   factSources=[('Lergods bränns vid lägre temperatur än porslin.', 'Nationalencyklopedin, keramik', 'aldrig')])
