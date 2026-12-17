import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Sara och Johan blir tre', [
 'För ett år sedan fick Sara och Johan en dotter, Elin. Redan första dagen var Johan helt betagen. Han satt i timmar och tittade på henne. – Hon är det finaste jag har sett, sa han.',
 'Nu är Elin ett år. Varje månad går de till BVC, där sköterskan mäter och väger henne och skriver in det i en tillväxtkurva. – Linjen går fint uppåt, säger sköterskan. Förra veckan tog Elin sina första steg. Det var en stor milstolpe för hela familjen.',
 'Elin vill inte somna utan sin napp. Ibland tappar hon den under sängen mitt i natten, och då vaknar alla. Sara och Johan är trötta, och ibland gnatar de på varandra om disken och tvätten.',
 'Därför har de bestämt att de behöver mer kvalitetstid. En lördag i månaden passar Saras mamma Elin, och då har de dejtkväll. De går på bio eller äter middag och pratar om annat än blöjor.',
 'Johan tror också på vardagsromantik. Han lägger en lapp i Saras väska eller köper hennes favoritchoklad. På natten tycker de om att sova sked, och Sara tycker att han är kärleksfull. – Vi har det jobbigt ibland, säger hon. Men vi har det bra.',
 ], [
  ch('q1', 'detail', 'Hur kände sig Johan första dagen med Elin?', ['Han var helt betagen.', 'Han var arg.', 'Han var rädd.', 'Han var trött och sur.'],
     'Redan första dagen var Johan helt betagen.', 'ヨハンはすっかり{心|こころ}を{奪|うば}われました。'),
  ch('q2', 'usage', 'Vad visar en tillväxtkurva?', ['Hur ett barn växer i längd och vikt', 'Hur mycket barnet sover', 'Vad barnet äter', 'Hur många ord barnet kan'],
     'Varje månad går de till BVC, där sköterskan mäter och väger henne och skriver in det i en tillväxtkurva.', '{子|こ}どもの{身長|しんちょう}と{体重|たいじゅう}がどう{増|ふ}えているかを{示|しめ}します。'),
  tf('q3', 'detail', 'Elin kan somna utan sin napp.', False,
     'Elin vill inte somna utan sin napp.', 'エリンはおしゃぶりがないと{寝|ね}ようとしません。'),
  tf('q4', 'inference', 'Saras mamma hjälper paret att få tid för sig själva.', True,
     'En lördag i månaden passar Saras mamma Elin, och då har de dejtkväll.', 'サラのお{母|かあ}さんがエリンを{見|み}てくれるので、{二人|ふたり}はデートができます。'),
  ch('q5', 'detail', 'Vad gör Johan som är vardagsromantik?', ['Han lägger en lapp i Saras väska.', 'Han tar med Sara på en lång resa.', 'Han köper ett nytt hus.', 'Han diskar varje dag.'],
     'Han lägger en lapp i Saras väska eller köper hennes favoritchoklad.', 'サラのかばんにメモを{入|い}れたり、{好|す}きなチョコレートを{買|か}ったりします。'),
 ])
conv = ('Ni pratar om livet som förälder och om att ha tid för varandra.',
 ['Vad är en viktig milstolpe i ditt liv?', 'Hur får man kvalitetstid när man har små barn?', 'Vad är vardagsromantik för dig?', 'Hur ser föräldrar i Japan på dejtkvällar?'])
v3(248, 'foraldrar-och-barn', 'Föräldrar och barn', '{親|おや}と{子|こ}ども',
   'Lär dig berätta om livet med ett litet barn, om hur barnet växer och utvecklas och om hur föräldrarna tar hand om sin egen relation.',
   '{小|ちい}さな{子|こ}どもとの{生活|せいかつ}、{子|こ}どもの{成長|せいちょう}や{発達|はったつ}、また{親|おや}が{自分|じぶん}たちの{関係|かんけい}をどう{大切|たいせつ}にしているかについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['familj', 'barn', 'relationer'])
