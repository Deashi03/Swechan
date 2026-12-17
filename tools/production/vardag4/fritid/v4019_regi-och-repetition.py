import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('En kväll i repetitionssalen', [
 'Kenjis teatergrupp på studieförbundet ska sätta upp en komedi i vår. Gruppen träffas varje tisdag i en repetitionssal med stora speglar. Ingrid står för regin. Hon har arbetat på teater i trettio år.',
 'Den första kvällen var en genomläsning. Alla satt runt ett bord och läste sina roller högt. Sedan började de studera in pjäsen, scen för scen. Ingrid strök några repliker som var för långa.',
 'Varje repetition börjar med uppvärmning. De sträcker på sig, går runt i salen och gör röstövningar. – Tala tydligt! säger Ingrid. Publiken längst bak måste höra varje ord. Ibland gör de improvisation: de får en situation och hittar på repliker själva.',
 'I en komedi är timing viktigt. Om en replik kommer en sekund för sent skrattar ingen. Därför måste de ta om samma scen många gånger. – En gång till, vi tar om från början! ropar Ingrid.',
 'En vecka före den första föreställningen vill Ingrid dra igenom hela pjäsen utan att stanna. Dagen innan är det genrep med kostymer och ljus. En kvinna sitter vid ett bord bredvid scenen och ger signaler till ljus och ljud. Alla är trötta men glada.'],
 [ch('q1', 'detail', 'Vad gjorde gruppen den första kvällen?', ['En genomläsning runt ett bord', 'Ett genrep med kostymer', 'En föreställning för publik', 'En lång improvisation'],
     'Den första kvällen var en genomläsning.', '{初日|しょにち}は{読|よ}み{合|あ}わせでした。'),
  ch('q2', 'detail', 'Varför strök Ingrid några repliker?', ['De var för långa', 'De var för roliga', 'Skådespelarna glömde dem', 'De var på engelska'],
     'Ingrid strök några repliker som var för långa.', '{長|なが}すぎる{台詞|せりふ}を{削|けず}りました。'),
  ch('q3', 'usage', 'Vad betyder det att gruppen tar om en scen?', ['De spelar samma scen en gång till', 'De hoppar över scenen', 'De skriver en ny scen', 'De spelar scenen för publik'],
     'Därför måste de ta om samma scen många gånger.', '{同|おな}じ{場面|ばめん}をもう{一度|いちど}やります。'),
  tf('q4', 'detail', 'På genrepet har skådespelarna sina vanliga kläder.', False,
     'Dagen innan är det genrep med kostymer och ljus.', 'ゲネプロでは{衣装|いしょう}を{着|き}ます。'),
  tf('q5', 'inference', 'I en komedi kan en replik som kommer för sent förstöra ett skämt.', True,
     'Om en replik kommer en sekund för sent skrattar ingen.', '{一秒|いちびょう}{遅|おそ}れるだけで{誰|だれ}も{笑|わら}いません。')])
conv = ('Ni pratar om att repetera en pjäs och om att spela teater på fritiden.',
 ['Skulle du vilja gå med i en teatergrupp? Varför eller varför inte?', 'Vad tror du är svårast för en regissör?', 'Har du provat improvisation? Hur kändes det?', 'Hur förbereder du dig när du ska tala inför andra?'])
v4(19, 'regi-och-repetition', 'Regi och repetition', '{演出|えんしゅつ}と{稽古|けいこ}',
   'Lär dig förstå och berätta hur en teatergrupp repeterar en pjäs: från den första läsningen till de sista dagarna före premiären.',
   '{劇団|げきだん}が{劇|げき}を{稽古|けいこ}するようすを、{最初|さいしょ}の{読|よ}み{合|あ}わせから{初日|しょにち}{前|まえ}の{最後|さいご}の{数日|すうじつ}まで、{理解|りかい}して{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'fritid', 'teater'])
