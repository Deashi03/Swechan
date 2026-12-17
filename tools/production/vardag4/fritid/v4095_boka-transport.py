import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.bokningsbekräftelse.1', explanation={
    'sv': 'Spara bokningsbekräftelsen. Den visar att du har en tid eller en plats, och där står ofta hur du kan ändra eller ta bort bokningen.',
    'ja': '{予約|よやく}{確認|かくにん}は{保存|ほぞん}しておきましょう。{予約|よやく}があることを{示|しめ}し、{予約|よやく}の{変更|へんこう}や{取|と}り{消|け}しの{仕方|しかた}もよく{書|か}いてあります。'})
fix('s.avbokningsskydd.1', explanation={
    'sv': 'Med avbokningsskydd kan man få tillbaka pengarna om något allvarligt händer före resan, till exempel om man blir akut sjuk. Ofta behövs ett läkarintyg. Man köper skyddet när man bokar, men i vissa hemförsäkringar ingår det redan. Avbokningsskyddet gäller alltså innan resan börjar. För det som händer under själva resan behöver man en annan försäkring.',
    'ja': '「avbokningsskydd」があると、{出発前|しゅっぱつまえ}に{急|きゅう}な{病気|びょうき}など{重大|じゅうだい}なことが{起|お}きたとき、お{金|かね}を{返|かえ}してもらえます。たいてい{診断書|しんだんしょ}が{必要|ひつよう}です。{予約|よやく}のときに{買|か}いますが、{一部|いちぶ}の{家財保険|かざいほけん}にはすでに{含|ふく}まれています。つまり、キャンセル{補償|ほしょう}は{旅行|りょこう}が{始|はじ}まる{前|まえ}に{適用|てきよう}されます。{旅行中|りょこうちゅう}に{起|お}きることには、{別|べつ}の{保険|ほけん}（{旅行保険|りょこうほけん}）が{必要|ひつよう}です。'})
reading = ('Biljetterna är bokade', [
 'Nu ska Sara och Kenji boka resan. De vill åka tåg från Stockholm till Berlin och sedan vidare till Wien. Kenji letar på en bokningssajt och jämför med tågbolagens egna sidor. – Det lönar sig att boka i förväg, säger han. Biljettpriset för samma sträcka skiljer sig mycket från dag till dag.',
 'Om man köper biljetterna i sista minuten blir det ofta dyrt. De behöver inte tur och retur, eftersom de ska flyga hem från Wien. Därför köper de enkelbiljetter för tågen och ett direktflyg hem.',
 'Deras resa till Berlin har ett byte i Malmö. Kenji väljer en tidig avgång så att de hinner med nästa tåg. Efter några minuter kommer e-biljetterna och en bokningsbekräftelse med mejlet.',
 'Flygbiljetten är billig, men den går inte att boka om eller avboka utan avgift. – Ska vi köpa avbokningsskydd? frågar Sara. – Om en av oss blir akut sjuk före resan kan vi få tillbaka pengarna, säger Kenji. De läser villkoren noga.',
 'Kenji har också bokat biljetter till ett högt torn vid floden Donau i Wien. På bokningssajten ser utsikten hisnande ut. Från toppen kan man blicka ut över hela staden och floden. – Ett sådant panorama vill jag se, säger Sara och sparar bokningsbekräftelsen i mobilen.'],
 [ch('q1', 'detail', 'Varför vill Kenji boka i förväg?', ['Biljettpriset skiljer sig mycket från dag till dag', 'Tågen är alltid fulla', 'Bokningssajten stänger snart', 'Sara vill ha fönsterplats'],
     'Biljettpriset för samma sträcka skiljer sig mycket från dag till dag.', '{同|おな}じ{区間|くかん}でも、{日|ひ}によって{運賃|うんちん}が{大|おお}きく{違|ちが}うからです。'),
  ch('q2', 'inference', 'Varför behöver de inte tur och retur?', ['De ska flyga hem från Wien', 'De ska stanna i Berlin', 'Tågen hem är fulla', 'De vill köra bil hem'],
     'De behöver inte tur och retur, eftersom de ska flyga hem från Wien.', 'ウィーンから{飛行機|ひこうき}で{帰|かえ}るので、{往復|おうふく}は{要|い}りません。'),
  ch('q3', 'detail', 'Var byter de tåg på vägen till Berlin?', ['I Malmö', 'I Berlin', 'I Wien', 'I Göteborg'],
     'Deras resa till Berlin har ett byte i Malmö.', 'マルメで{乗|の}り{換|か}えます。'),
  tf('q4', 'usage', 'Flygbiljetten går att avboka gratis.', False,
     'Flygbiljetten är billig, men den går inte att boka om eller avboka utan avgift.', '{飛行機|ひこうき}の{切符|きっぷ}は、{手数料|てすうりょう}なしでは{変更|へんこう}もキャンセルもできません。'),
  tf('q5', 'inference', 'Sara ser fram emot utsikten från tornet i Wien.', True,
     '– Ett sådant panorama vill jag se, säger Sara och sparar bokningsbekräftelsen i mobilen.', '「あんなパノラマを{見|み}てみたい」と{言|い}っているので、サラはドナウタワーからの{眺|なが}めを{楽|たの}しみにしています。')])
conv = ('Ni ska boka resor och biljetter till en semester.',
 ['Bokar du resor i förväg eller i sista minuten?', 'Var brukar du boka biljetter: på en bokningssajt eller direkt hos bolaget?', 'Vad är viktigast för dig: ett lågt biljettpris eller en resa utan byten?', 'Brukar du köpa avbokningsskydd? Varför eller varför inte?'])
v4(95, 'boka-resor-och-utflykter', 'Boka resor och utflykter', '{旅行|りょこう}と{観光|かんこう}の{予約|よやく}',
   'Hur man bokar tåg, flyg och utflykter till en resa och vad man ska tänka på innan man betalar. Du lär dig jämföra biljetter och priser, förstå en bokningsbekräftelse, tala om att avboka och berätta om en utsikt du ser fram emot.',
   '{旅行|りょこう}のために{列車|れっしゃ}や{飛行機|ひこうき}、{観光|かんこう}を{予約|よやく}するときの{言葉|ことば}を{学|まな}びます。{切符|きっぷ}や{値段|ねだん}を{比|くら}べ、{予約|よやく}{確認|かくにん}を{理解|りかい}し、キャンセルについて{話|はな}し、{楽|たの}しみにしている{眺|なが}めについて{語|かた}れるようになります。',
   'B1', reading, conv, tags=['resor', 'planering', 'transport'],
   factSources=[('Donautornet (Donauturm) i Wien har en utsiktsplattform med utsikt över staden och Donau.', 'Donauturm Wien (donauturm.at)', 'aldrig'), ('Ett avbokningsskydd (avbeställningsskydd) kan ge pengarna tillbaka om något allvarligt händer före resan, till exempel akut sjukdom; ofta krävs läkarintyg. I mer omfattande hemförsäkringar ingår det ofta.', 'Konsumenternas försäkringsbyrå (konsumenternas.se), Avbeställningsskydd och Hemförsäkringens reseskydd', 'årligen')])
