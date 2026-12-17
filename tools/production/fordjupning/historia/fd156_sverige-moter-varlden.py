import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.eldupphör.1', examples=[
    {'sv': 'Klockan sex gällde eldupphör längs hela gränsen.', 'ja': '{六時|ろくじ}に、{国境|こっきょう}{全体|ぜんたい}で{停戦|ていせん}となりました。'},
    {'sv': 'Trots eldupphöret hördes skott under natten.', 'ja': '{停戦|ていせん}にもかかわらず、{夜|よる}の{間|あいだ}に{銃声|じゅうせい}が{聞|き}こえました。'}])
reading = ('Sverige möter världen', [
 'På 1960-talet blev världen mindre för svenskarna. Många fick det bättre och kunde för första gången resa till andra länder. En charterresa till Spanien med flyg och hotell blev en vanlig semester. Hemma i Sverige byggdes samtidigt nya förorter i det stora miljonprogrammet.',
 'Även svenska soldater reste ut i världen, men inte för att kriga. Efter andra världskriget bildades FN, en världsomspännande organisation för fred. Sverige skickade fredssoldater till många konfliktområden, till exempel till Cypern från 1964 till 1993.',
 'Efter kriget på Cypern år 1974 bevakade FN en buffertzon mellan den norra och den södra delen av ön. Ingen av sidorna fick ha soldater där. Vid varje kontrollpost stoppade fredssoldaterna bilar och såg till att inga vapen kom in i zonen.',
 'Ofta börjar ett fredsarbete med ett eldupphör: båda sidor lovar att sluta skjuta. Sedan kan FN skicka observatörer, som ser vad som händer och berättar om det utan att själva delta. Om freden ska hålla måste man också avväpna de grupper som har slagits.',
 'Även när kriget är slut finns farorna kvar. Minor ligger gömda i marken i många år. Därför är minröjning ett viktigt arbete, och svenska soldater har hjälpt till med det i flera länder.',
 ], [
  ch('q1', 'detail', 'Vad ingick i en charterresa?', ['Flyg och hotell', 'Bara flyget', 'En bil och ett tält', 'En ny bostad'],
     'En charterresa till Spanien med flyg och hotell blev en vanlig semester.', 'スペインへの{飛行機|ひこうき}とホテル{付|つ}きのパック{旅行|りょこう}が、よくある{休暇|きゅうか}になりました。', correct=1),
  ch('q2', 'detail', 'Hur länge fanns svenska fredssoldater på Cypern?', ['Från 1964 till 1993', 'Från 1945 till 1964', 'Bara under år 1974', 'Från 1993 till i dag'],
     'Sverige skickade fredssoldater till många konfliktområden, till exempel till Cypern från 1964 till 1993.', 'スウェーデンは1964{年|ねん}から1993{年|ねん}まで、キプロスに{平和維持|へいわいじ}の{兵士|へいし}を{送|おく}りました。', correct=0),
  ch('q3', 'usage', 'Vad gör en observatör?', ['Ser vad som händer och berättar om det', 'Slåss för en av sidorna', 'Tar bort minor ur marken', 'Stoppar bilar vid gränsen'],
     'Sedan kan FN skicka observatörer, som ser vad som händer och berättar om det utan att själva delta.', '{監視員|かんしいん}は、{自分|じぶん}は{参加|さんか}せずに、{起|お}きていることを{見|み}て{報告|ほうこく}します。', correct=3),
  tf('q4', 'detail', 'I buffertzonen fick båda sidor ha soldater.', False,
     'Ingen av sidorna fick ha soldater där.', '{緩衝地帯|かんしょうちたい}には、どちらの{側|がわ}も{兵士|へいし}を{置|お}くことができませんでした。'),
  tf('q5', 'inference', 'Minor kan skada människor långt efter att kriget är slut.', True,
     'Minor ligger gömda i marken i många år.', '{地雷|じらい}は{何年|なんねん}も{地面|じめん}に{隠|かく}れたまま{残|のこ}ります。'),
 ])
conv = ('Ni pratar om hur Sverige och svenskarna har mött resten av världen sedan 1960-talet.',
 ['Har du gjort en charterresa? Vart åkte du?', 'Vad tycker du att FN ska göra i ett konfliktområde?', 'Skulle du vilja arbeta som observatör? Varför eller varför inte?', 'Skickar ditt hemland soldater till fredsarbete i andra länder?'])
fd(156, 'globaliseringens-historia', 'Sverige möter världen', '{世界|せかい}と{出会|であ}うスウェーデン',
   'Lär dig berätta om hur svenskarna började resa på charter, och om hur svenska fredssoldater arbetade för FN med buffertzoner, kontrollposter och minröjning.',
   'スウェーデン{人|じん}がパック{旅行|りょこう}で{外国|がいこく}へ{行|い}くようになったこと、そしてスウェーデンの{兵士|へいし}が{国連|こくれん}の{平和維持|へいわいじ}のために{緩衝地帯|かんしょうちたい}や{検問所|けんもんじょ}、{地雷除去|じらいじょきょ}などで{働|はたら}いたことについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', '1900-talet', 'fred'])
