import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.ställa-om.3', defSv='Lära sig att leva eller arbeta på ett nytt sätt (ställa om sig).',
    defJa='{新|あたら}しい{生活|せいかつ}や{働|はたら}き{方|かた}に{慣|な}れていく（ställa om sig）。')

reading = ('Kenji och tiden i Sverige', [
 'Kenji har bott i Sverige i nästan ett decennium. Han kom hit vid ett årsskifte, mitt i den mörka vintern, och han minns fortfarande hur kallt det var.',
 'I dag ska han fylla i en blankett hos tandläkaren. Han skriver dagens datum överst och sedan sitt födelsedatum. – I Japan skriver vi årtalet först, säger han. – Det gör vi också, svarar kvinnan bakom disken. År, månad, dag.',
 'Hans dotter Saki är född den 29 februari, ett skottår. – Jag har bara födelsedag vart fjärde år, säger hon. Men familjen firar henne den 28 februari de andra åren.',
 'Varje vår och höst blir Kenji lite förvirrad. Sista söndagen i mars går Sverige över till sommartid, och man ställer om klockan en timme framåt. I Japan har man inte sommartid alls.',
 'I oktober kommer vintertid igen, och då får man sova en timme längre. – Det är det bästa med hösten, säger Kenji.',
 'Vilken årstid tycker han bäst om? – Sommaren, säger han. Då är det ljust nästan hela natten.',
 ], [
  ch('q1', 'detail', 'När kom Kenji till Sverige?', ['Vid ett årsskifte', 'På sommaren', 'I oktober', 'För två år sedan'],
     'Han kom hit vid ett årsskifte, mitt i den mörka vintern, och han minns fortfarande hur kallt det var.', 'ケンジは{暗|くら}い{冬|ふゆ}の{年末年始|ねんまつねんし}にスウェーデンに{来|き}ました。'),
  tf('q2', 'detail', 'I Sverige skriver man årtalet först i ett datum, som i Japan.', True,
     'År, månad, dag.', 'スウェーデンでも{日本|にほん}と{同|おな}じく、{年|ねん}・{月|つき}・{日|ひ}の{順|じゅん}に{書|か}きます。'),
  ch('q3', 'inference', 'Varför har Saki bara födelsedag vart fjärde år?', ['Hon är född den 29 februari.', 'Familjen glömmer den.', 'Hon vill inte fira.', 'Hon är född på nyår.'],
     'Hans dotter Saki är född den 29 februari, ett skottår.', 'サキはうるう{年|どし}の2{月|がつ}29{日|にち}{生|う}まれなので、{誕生日|たんじょうび}は4{年|ねん}に1{回|かい}です。'),
  ch('q4', 'usage', 'Vad gör man när Sverige går över till sommartid?', ['Man ställer klockan en timme framåt.', 'Man ställer klockan en timme bakåt.', 'Man sover en timme längre.', 'Man byter datum.'],
     'Sista söndagen i mars går Sverige över till sommartid, och man ställer om klockan en timme framåt.', '3{月|がつ}の{最後|さいご}の{日曜日|にちようび}に{夏時間|なつじかん}になり、{時計|とけい}を1{時間|じかん}{進|すす}めます。'),
  tf('q5', 'inference', 'Kenji tycker om att klockan ändras på hösten.', True,
     'I oktober kommer vintertid igen, och då får man sova en timme längre.', '{冬時間|ふゆじかん}になると1{時間|じかん}{長|なが}く{寝|ね}られるので、ケンジはそれが{好|す}きです。'),
 ])
conv = ('Ni pratar om datum, år och årstider i Sverige och i Japan.',
 ['Vilken årstid tycker du bäst om? Varför?', 'Hur skriver man datum i ditt land?', 'Vad tycker du om sommartid och vintertid?', 'Vad gör du vid årsskiftet?'])
v2(180, 'datum-artal-och-sommartid', 'Datum, årtal och sommartid', '{日付|ひづけ}・{年|とし}・{夏時間|なつじかん}',
   'Lär dig skriva och säga datum och år, förstå när klockan ändras i Sverige och prata om årstiderna.',
   '{日付|ひづけ}や{年|とし}を{書|か}いたり{言|い}ったりし、スウェーデンで{時計|とけい}が{変|か}わる{時期|じき}を{理解|りかい}して、{季節|きせつ}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['tid', 'datum', 'årstider'],
   factSources=[('Sommartid börjar sista söndagen i mars och slutar sista söndagen i oktober', 'EU-direktiv 2000/84/EG om sommartid', 'årligen')])
