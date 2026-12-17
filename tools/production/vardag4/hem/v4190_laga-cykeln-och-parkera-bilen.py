import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Cykeln och bilen', [
 'Ida ska cykla till jobbet, men bakdäcket är platt. Hon har en lagningssats i hallen, så hon försöker laga punktering själv. Med två däckjärn får hon av däcket och tar ut slangen.',
 'Men hålet är för stort. Hon bestämmer sig för att byta slang i stället. Det går snabbare, och efter tjugo minuter är cykeln klar.',
 'När hon bromsar i backen låter det illa. Bromsklossarna är slitna. På eftermiddagen lämnar hon cykeln på cykelverkstaden nära jobbet.',
 'Hennes sambo Johan har tagit bilen till stan. Han kör runt länge innan han hittar en lucka på gatan. Han är dålig på att fickparkera, men till sist står bilen rätt.',
 'Hemma har de boendeparkering, så det kostar inte så mycket att stå på gatan. Men i kväll gäller datumparkering, och de måste flytta bilen till andra sidan.',
 'Förra månaden fick Johan en kontrollavgift på parkeringen vid affären, för han hade glömt att betala. – Det händer inte igen, säger han.'],
 [ch('q1', 'detail', 'Vad använder Ida för att få av däcket?', ['Två däckjärn', 'En lagningssats', 'En ny slang', 'En bromskloss'],
     'Med två däckjärn får hon av däcket och tar ut slangen.', 'イーダはタイヤレバーを2{本|ほん}{使|つか}ってタイヤを{外|はず}し、チューブを{取|と}り{出|だ}します。'),
  tf('q2', 'inference', 'Ida lagar hålet i den gamla slangen.', False,
     'Hon bestämmer sig för att byta slang i stället.', '{穴|あな}が{大|おお}きすぎるので、イーダはパンクを{直|なお}すのをやめて、チューブを{交換|こうかん}します。'),
  ch('q3', 'detail', 'Varför lämnar Ida cykeln på cykelverkstaden?', ['Bromsklossarna är slitna.', 'Däcket är platt igen.', 'Hon har ingen lagningssats.', 'Cykeln är för gammal.'],
     'Bromsklossarna är slitna.', 'ブレーキシューがすり{減|へ}っているので、{自転車|じてんしゃ}を{修理|しゅうり}{店|てん}に{預|あず}けます。'),
  ch('q4', 'usage', 'Vad betyder det att fickparkera?', ['Parkera längs gatan mellan två bilar', 'Parkera på en privat plats', 'Parkera utan att betala', 'Parkera i ett garage'],
     'Han är dålig på att fickparkera, men till sist står bilen rätt.', '「fickparkera」は、{道|みち}に{沿|そ}って2{台|だい}の{車|くるま}の{間|あいだ}に{止|と}める{縦列駐車|じゅうれつちゅうしゃ}のことです。'),
  tf('q5', 'inference', 'Johan och Ida kan låta bilen stå på samma plats hela natten.', False,
     'Men i kväll gäller datumparkering, och de måste flytta bilen till andra sidan.', '{今夜|こんや}は{日付|ひづけ}{制|せい}{駐車|ちゅうしゃ}の{規制|きせい}があるので、{車|くるま}を{道|みち}の{反対側|はんたいがわ}に{移|うつ}さなければなりません。')])
conv = ('Ni pratar om att laga en cykel själv och om att parkera bilen i en svensk stad.',
 ['Kan du laga punktering eller byta slang själv?', 'Lämnar du cykeln på en verkstad när något går sönder?',
  'Är det svårt att fickparkera, tycker du?', 'Finns det regler som liknar datumparkering i Japan?'])
v4(190, 'laga-cykeln-och-parkera-bilen', 'Laga cykeln och parkera bilen', '{自転車|じてんしゃ}の{修理|しゅうり}と{車|くるま}の{駐車|ちゅうしゃ}',
   'Lär dig berätta hur du lagar en enkel skada på cykeln och förstå reglerna för att parkera på gatan i en svensk stad.',
   '{自転車|じてんしゃ}の{簡単|かんたん}な{故障|こしょう}の{直|なお}し{方|かた}を{説明|せつめい}し、スウェーデンの{町|まち}で{路上|ろじょう}{駐車|ちゅうしゃ}するときの{規則|きそく}を{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['cykel', 'bil', 'trafik'])
