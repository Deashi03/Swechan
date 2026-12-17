import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Det blev för mycket', [
 'Maria har arbetat på ett lager i fem år. Förut var arbetsklimatet gott, men sedan en ny kollega kom har det blivit sämre.',
 'Den nya kollegan skämtar ofta om Marias ursprung och säger elaka saker när chefen inte hör. Några andra skrattar med. Ibland får Maria inte veta när det är möten.',
 'En morgon orkar Maria inte gå till jobbet. Hon sjukanmäler sig och går till vårdcentralen. Läkaren säger att hon är mycket stressad, och Maria blir sjukskriven i tre veckor. Hon får ett sjukintyg som hon skickar till arbetsgivaren.',
 'Maria är med i facket, så hon ringer det fackliga ombudet på lagret. – Det du berättar låter som trakasserier och kränkande särbehandling, säger han. Det är inte bara samarbetssvårigheter. Arbetsgivaren måste göra något.',
 'Tillsammans går de till personalavdelningen. Efter det får chefen gå en kurs i konflikthantering, och den nya kollegan får ett allvarligt samtal. När Maria kommer tillbaka känns det lite bättre.'],
 [ch('q1', 'detail', 'När blev arbetsklimatet sämre?', ['När en ny kollega kom', 'När Maria blev sjuk', 'När lagret fick en ny chef', 'När Maria gick med i facket'],
     'Förut var arbetsklimatet gott, men sedan en ny kollega kom har det blivit sämre.', '{新|あたら}しい{同僚|どうりょう}が{来|き}てから、{職場|しょくば}の{雰囲気|ふんいき}が{悪|わる}くなりました。'),
  tf('q2', 'usage', 'Maria säger till jobbet att hon är sjuk.', True,
     'Hon sjukanmäler sig och går till vårdcentralen.', 'マリアは{職場|しょくば}に{病欠|びょうけつ}の{連絡|れんらく}をしてから、{診療所|しんりょうじょ}へ{行|い}きます。'),
  ch('q3', 'detail', 'Vad skickar Maria till arbetsgivaren?', ['Ett sjukintyg', 'Ett brev från facket', 'En plan mot trakasserier', 'Ett mejl till kollegan'],
     'Hon får ett sjukintyg som hon skickar till arbetsgivaren.', 'マリアは{病気|びょうき}の{証明書|しょうめいしょ}を{雇用主|こようぬし}に{送|おく}ります。'),
  tf('q4', 'inference', 'Det fackliga ombudet tycker att problemet är Marias eget fel.', False,
     'Arbetsgivaren måste göra något.', '{組合|くみあい}の{代表|だいひょう}は、これは{嫌|いや}がらせであり、{雇用主|こようぬし}が{対応|たいおう}しなければならないと{言|い}っています。'),
  ch('q5', 'detail', 'Vad händer efter mötet med personalavdelningen?', ['Chefen går en kurs i konflikthantering.', 'Maria får ett nytt jobb.', 'Den nya kollegan blir sjukskriven.', 'Maria lämnar facket.'],
     'Efter det får chefen gå en kurs i konflikthantering, och den nya kollegan får ett allvarligt samtal.', '{人事部|じんじぶ}との{話|はな}し{合|あ}いの{後|あと}、{上司|じょうし}は{対立|たいりつ}への{対処|たいしょ}の{講座|こうざ}を{受|う}けます。')])
conv = ('Du pratar med en kollega om hur man har det på jobbet.',
 ['Vad gör ett gott arbetsklimat för dig?', 'Vem skulle du prata med om du hade problem med en kollega?',
  'Vad tycker du att en chef ska göra när det finns en konflikt?', 'Hur sjukanmäler man sig i Sverige och i Japan?'])
v4(152, 'arbetsplatskonflikter', 'Arbetsplatskonflikter', '{職場|しょくば}の{対立|たいりつ}',
   'Lär dig berätta om problem med kollegor och förstå vem du kan vända dig till, och vad du gör när du blir sjuk av stress.',
   '{同僚|どうりょう}との{問題|もんだい}について{話|はな}し、{誰|だれ}に{相談|そうだん}できるか、ストレスで{体調|たいちょう}を{崩|くず}したときにどうするかがわかるようになります。',
   'B2', reading, conv, tags=['arbete', 'konflikt', 'arbetsmiljö'])
