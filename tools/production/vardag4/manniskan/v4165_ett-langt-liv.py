import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Elsa fyller hundra', [
 'Daniel jobbar som vårdbiträde på ett äldreboende i Malmö. Han hjälper de äldre med omvårdnad, till exempel att äta, duscha och klä på sig. I dag är en speciell dag: Elsa fyller hundra år.',
 'Personalen har bakat tårta och satt upp flaggor. Elsa är boendets första hundraåring. – Jag trodde aldrig att jag skulle bli så gammal, säger hon och skrattar.',
 'Elsa är ett tidsvittne. Hon var barn under andra världskriget och kommer ihåg hur det var. – Under mina första levnadsår fanns det lite av allt, berättar hon. Ibland kommer skolklasser och lyssnar på henne. – Hennes berättelser berikar lektionerna, säger en lärare.',
 'Daniel tycker om att prata med Elsa. Hon är livsklok och ger honom ofta goda råd. – Med åren lär man sig att de små sakerna är de viktigaste, säger hon.',
 'Hon har inte slutat lära sig nya saker. I fjol lärde hon sig att ringa med mobilen så att hon kan se sina barnbarn i Australien. – Man kan börja med nya saker även i hög ålder, säger hon. Livets höst kan vara en fin tid.'],
 [ch('q1', 'detail', 'Vad gör Daniel i sitt jobb?', ['Han hjälper de äldre med omvårdnad.', 'Han undervisar skolklasser.', 'Han lagar mat på en restaurang.', 'Han är läkare.'],
     'Han hjälper de äldre med omvårdnad, till exempel att äta, duscha och klä på sig.', 'ダニエルは、{食事|しょくじ}やシャワー、{着替|きが}えなど、{高齢者|こうれいしゃ}の{身|み}の{回|まわ}りの{介護|かいご}をしています。'),
  tf('q2', 'detail', 'Elsa är den första på boendet som har fyllt hundra år.', True,
     'Elsa är boendets första hundraåring.', 'エルサはこの{施設|しせつ}で{初|はじ}めての100{歳|さい}の{人|ひと}です。'),
  ch('q3', 'usage', 'Varför kallas Elsa ett tidsvittne?', ['Hon kan berätta om en viktig tid som hon själv var med om.', 'Hon har en gammal klocka.', 'Hon har sett en olycka.', 'Hon kommer alltid i tid.'],
     'Hon var barn under andra världskriget och kommer ihåg hur det var.', 'エルサは{第二次世界大戦|だいにじせかいたいせん}の{時代|じだい}を{自分|じぶん}で{経験|けいけん}し、それについて{語|かた}れるからです。'),
  tf('q4', 'inference', 'Elsa tycker att man är för gammal för att lära sig nya saker.', False,
     '– Man kan börja med nya saker även i hög ålder, säger hon.', 'エルサは、{高齢|こうれい}になっても{新|あたら}しいことを{始|はじ}められると{言|い}っています。'),
  ch('q5', 'detail', 'Vad lärde sig Elsa i fjol?', ['Att ringa med mobilen och se barnbarnen', 'Att spela piano', 'Att baka tårta', 'Att måla'],
     'I fjol lärde hon sig att ringa med mobilen så att hon kan se sina barnbarn i Australien.', 'エルサは、オーストラリアにいる{孫|まご}たちに{顔|かお}を{見|み}ながら{携帯電話|けいたいでんわ}で{話|はな}すことを{覚|おぼ}えました。')])
conv = ('Ni pratar om att bli gammal och om vad äldre människor kan lära oss.',
 ['Känner du någon som är mycket livsklok? Vad har hen lärt dig?', 'Vad skulle du vilja göra under livets höst?',
  'Varför är det viktigt att lyssna på tidsvittnen?', 'Finns det många hundraåringar i Japan?'])
v4(165, 'ett-langt-liv', 'Ett långt liv', '{長|なが}い{人生|じんせい}',
   'Lär dig prata om ålder, erfarenhet och ett långt liv och om arbetet med att ta hand om äldre.',
   '{年齢|ねんれい}や{経験|けいけん}、{長|なが}い{人生|じんせい}について、また{高齢者|こうれいしゃ}の{介護|かいご}の{仕事|しごと}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'äldre', 'livet'])
