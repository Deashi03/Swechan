import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.säga-upp.1', defSv='Säga att man vill sluta hyra något eller avsluta ett avtal.',
    defJa='{借|か}りるのをやめたい、または{契約|けいやく}を{終|お}わりにしたいと{伝|つた}える。')
fix('s.uppsägningstid.1', defSv='Den tid man måste vänta från att man säger upp något tills det slutar gälla.',
    defJa='{解約|かいやく}を{伝|つた}えてから、それが{実際|じっさい}に{終|お}わるまでに{待|ま}たなければならない{期間|きかん}。')
fix('s.förlänga.1', frame={'subject': 'De', 'complement': 'semestern'})
reading = ('Dags att flytta', [
 'Johan hyr en liten lägenhet i ett gammalt hus. Han trivs, men grannen ovanför spelar musik sent på kvällarna. En kväll är det så mycket oväsen att Johan inte kan sova.',
 'Han skriver en vänlig lapp och sätter den på grannens dörr: ”Hej! Kan du sänka musiken efter klockan tio? Tack!” Det hjälper en vecka, men sedan börjar det igen.',
 'Nu har Johan fått ett nytt jobb i en annan stad, och han säger upp lägenheten. Uppsägningstiden är tre månader. Han förlänger sin semester med en vecka för att hinna med flytten.',
 'Innan han flyttar ut städar han. Han vädrar alla rum och torkar golvlisterna. I hallen är det klinker, som är lätt att göra ren. Men i sovrummet finns en gammal heltäckningsmatta, och den är svår att få ren.',
 'Den sista dagen kommer grannen ovanför ner. – Förlåt för allt oväsen, säger hon. Jag visste inte att det hördes så mycket. Johan skrattar. – Nu är det lite sent, men tack!'],
 [ch('q1', 'detail', 'Varför kan Johan inte sova en kväll?', ['Grannen spelar musik högt.', 'Han har för mycket att göra.', 'Det är för varmt i lägenheten.', 'Han ska flytta nästa dag.'],
     'En kväll är det så mycket oväsen att Johan inte kan sova.', 'ある{晩|ばん}、{騒音|そうおん}がひどくて、ヨハンは{眠|ねむ}れませんでした。'),
  tf('q2', 'usage', 'Johan skriver en arg lapp till grannen.', False,
     'Han skriver en vänlig lapp och sätter den på grannens dörr: ”Hej! Kan du sänka musiken efter klockan tio? Tack!”', 'ヨハンは{怒|おこ}ったメモではなく、{丁寧|ていねい}なメモを{書|か}きました。'),
  ch('q3', 'detail', 'Hur lång är uppsägningstiden?', ['Tre månader', 'En vecka', 'En månad', 'Ett år'],
     'Uppsägningstiden är tre månader.', '{解約予告期間|かいやくよこくきかん}は3か{月|げつ}です。'),
  ch('q4', 'detail', 'Vad är svårt att få ren?', ['Heltäckningsmattan i sovrummet', 'Klinkern i hallen', 'Golvlisterna', 'Fönstren'],
     'Men i sovrummet finns en gammal heltäckningsmatta, och den är svår att få ren.', '{寝室|しんしつ}の{古|ふる}い{敷|し}き{込|こ}みカーペットはきれいにするのが{難|むずか}しいです。'),
  tf('q5', 'inference', 'Grannen visste att hennes musik hördes mycket.', False,
     'Jag visste inte att det hördes så mycket.', '{隣人|りんじん}は、{音楽|おんがく}がそんなに{聞|き}こえていたとは{知|し}りませんでした。')])
conv = ('Du hyr en lägenhet och ska flytta. Ni pratar om grannar, hur man säger upp en bostad och hur man städar innan man flyttar ut.',
 ['Har du haft en granne som störde dig? Vad gjorde du?', 'Hur lång uppsägningstid är det på en hyreslägenhet i Japan?',
  'Vilket golv tycker du bäst om: trä, klinker eller heltäckningsmatta?', 'Hur ofta vädrar du hemma?'])
vd(41, 'saga-upp-lagenheten', 'Säga upp lägenheten', 'アパートを{解約|かいやく}する',
   'Lär dig prata om att säga upp en hyreslägenhet, städa inför flytten och be en granne vara tystare på ett vänligt sätt.',
   '{賃貸|ちんたい}アパートの{解約|かいやく}、{引|ひ}っ{越|こ}し{前|まえ}の{掃除|そうじ}、そして{隣人|りんじん}に{丁寧|ていねい}に{静|しず}かにしてほしいと{頼|たの}むことについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hemmet', 'boende'])
