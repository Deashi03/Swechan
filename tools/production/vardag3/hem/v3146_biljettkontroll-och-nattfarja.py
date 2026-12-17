import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Med nattfärjan till Finland', [
 'Johan och Yuki ska ta färjan från Stockholm till Helsingfors. Båten går på kvällen och kommer fram nästa morgon. Först måste de ta sig till hamnen med tunnelbanan.',
 'På stationen vet de inte vilket tåg de ska ta. De frågar en stationsvärd, som visar dem rätt perrong. – Byt vid nästa station, säger hon vänligt.',
 'I tunnelbanan är det biljettkontroll. Två kontrollanter går genom vagnen och ber att få se allas biljetter. En ung man har ingen biljett. Han har plankat genom spärren, och nu får han betala en tilläggsavgift. – Det blir mycket dyrare än en biljett, viskar Johan.',
 'På färjan har de bokat en liten hytt med två sängar. På kvällen äter de middag och tittar på havet. Men efter ett tag börjar det blåsa. Det blir hård sjögång, och båten gungar mycket.',
 'Yuki blir sjösjuk och lägger sig i hytten. Johan tar med sig vatten till henne. – Titta inte på havet, ligg bara still, säger han. På morgonen är havet lugnt igen, och Yuki mår bättre. – Nästa gång flyger vi, säger hon och skrattar.'],
 [ch('q1', 'detail', 'Vem hjälper Johan och Yuki att hitta rätt tåg?', ['En stationsvärd', 'En kontrollant', 'En ung man', 'Kaptenen på båten'],
     'De frågar en stationsvärd, som visar dem rätt perrong.', '{駅|えき}の{案内係|あんないがかり}が{正|ただ}しいホームを{教|おし}えてくれます。'),
  ch('q2', 'usage', 'Vad betyder det att mannen har ”plankat”?', ['Han har åkt utan att betala.', 'Han har tappat sin biljett.', 'Han har köpt fel biljett.', 'Han har åkt för långt.'],
     'Han har plankat genom spärren, och nu får han betala en tilläggsavgift.', '「planka」は、お{金|かね}を{払|はら}わずに{乗|の}ることです。'),
  tf('q3', 'detail', 'Johan och Yuki sover i en hytt på färjan.', True,
     'På färjan har de bokat en liten hytt med två sängar.', '{二人|ふたり}はフェリーで、ベッドが2つある{小|ちい}さな{客室|きゃくしつ}を{予約|よやく}しています。'),
  ch('q4', 'inference', 'Varför blir Yuki sjösjuk?', ['Båten gungar mycket i sjögången.', 'Hon har ätit för mycket.', 'Hytten är för liten.', 'Hon har inte sovit.'],
     'Det blir hård sjögång, och båten gungar mycket.', '{海|うみ}が{荒|あ}れて{船|ふね}がよく{揺|ゆ}れたので、{船酔|ふなよ}いしました。'),
  tf('q5', 'inference', 'Yuki vill gärna ta färjan igen nästa gång.', False,
     '– Nästa gång flyger vi, säger hon och skrattar.', 'ユキは{次|つぎ}は{飛行機|ひこうき}で{行|い}こうと{言|い}っています。')])
conv = ('Ni pratar om att resa med tunnelbana och båt.',
 ['Hur tar du dig till jobbet eller skolan?', 'Har du varit med om en biljettkontroll? Vad hände?', 'Har du åkt färja över natten? Hur var det?', 'Blir du lätt sjösjuk? Vad gör du då?'])
v3(146, 'biljettkontroll-och-nattfarja', 'Biljettkontroll och nattfärja', '{検札|けんさつ}と{夜行|やこう}フェリー',
   'Lär dig fråga om vägen i kollektivtrafiken, förstå vad som händer vid en biljettkontroll och berätta om en resa med färja över natten.',
   '{公共交通|こうきょうこうつう}で{道|みち}を{尋|たず}ね、{検札|けんさつ}のときに{何|なに}が{起|お}きるかを{理解|りかい}して、{夜行|やこう}フェリーの{旅|たび}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'resor', 'kollektivtrafik'])
