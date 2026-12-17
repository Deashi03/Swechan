import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Elins lördag', [
 'Elin har haft en stressig vecka, och nu är det lördag. Hon har många göromål som hon inte hann med i veckan. Därför börjar hon dagen med att skriva en att göra-lista.',
 'Hon skriver upp allt: hämta ett paket, lämna tillbaka böcker till biblioteket, köpa en present till mamma och veckohandla. – Nu har jag överblick, tänker hon. Då känns det inte lika mycket.',
 'Klockan tio börjar hon sin ärenderunda. Hon cyklar först till biblioteket och sedan till affären där paketet ligger. I en liten butik i centrum hittar hon en fin kopp till mamma.',
 'Sist veckohandlar hon i den stora mataffären. Hon följer sin lista noga, så att hon inte köper för mycket.',
 'Klockan ett är hon hemma igen. Hon har uträttat allt på sin lista och stryker det sista med en penna. Det känns skönt.',
 'Nu kan hon slå sig ner i soffan med en kopp te och lyssna på en podd om resor. Det är det mest avkopplande hon vet. Resten av dagen har hon inga planer alls.',
 ], [
  ch('q1', 'detail', 'Vad gör Elin först på lördagen?', ['Hon skriver en att göra-lista.', 'Hon veckohandlar.', 'Hon lyssnar på en podd.', 'Hon ringer sin mamma.'],
     'Därför börjar hon dagen med att skriva en att göra-lista.', 'エリンはまず、やることリストを{書|か}いて{一日|いちにち}を{始|はじ}めます。'),
  ch('q2', 'usage', 'Varför känns det bättre när Elin har skrivit listan?', ['Hon ser allt hon ska göra.', 'Listan är kort.', 'Hon får hjälp.', 'Hon har mer tid.'],
     'Nu har jag överblick, tänker hon.', 'リストを{書|か}くと、やることの{全体|ぜんたい}が{見|み}えるからです。'),
  tf('q3', 'detail', 'Elin åker bil på sin ärenderunda.', False,
     'Hon cyklar först till biblioteket och sedan till affären där paketet ligger.', 'エリンは{車|くるま}ではなく、{自転車|じてんしゃ}で{回|まわ}ります。'),
  ch('q4', 'detail', 'Vad köper Elin till sin mamma?', ['En kopp', 'En bok', 'Te', 'En blomma'],
     'I en liten butik i centrum hittar hon en fin kopp till mamma.', '{中心街|ちゅうしんがい}の{小|ちい}さな{店|みせ}で、お{母|かあ}さんにすてきなカップを{見|み}つけます。'),
  tf('q5', 'inference', 'Elin har fler saker att göra på eftermiddagen.', False,
     'Resten av dagen har hon inga planer alls.', '{午後|ごご}はもう{何|なに}も{予定|よてい}がありません。'),
 ])
conv = ('Ni pratar om hur ni planerar vardagen.',
 ['Skriver du att göra-listor? På papper eller i mobilen?', 'Vilka göromål gör du oftast på helgen?', 'När veckohandlar du?', 'Vad är det mest avkopplande du vet?'])
v2(230, 'att-gora-listor', 'Att göra-listor', 'やることリスト',
   'Lär dig planera dina ärenden med en lista, berätta vad du har gjort och hur du kopplar av efteråt.',
   'リストを{使|つか}って{用事|ようじ}を{計画|けいかく}し、{何|なに}をしたか、そのあとどうくつろぐかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'planering', 'helg'])
