import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.protein.1', examples=[{'sv': 'Kött och fisk har mycket protein.', 'ja': '{肉|にく}や{魚|さかな}にはたんぱく{質|しつ}がたくさんあります。'}])
reading = ('En helg på gården', [
 'Eriks moster har en liten gård med höns. En helg bor Aiko och Erik där. På morgonen väcker tuppen dem klockan fem.',
 'Aiko får hämta ägg. Varje höna värper nästan ett ägg om dagen. – Ägg är bra mat, säger mostern. De har mycket protein.',
 'På gården finns också två ankor och en stor vit gås. Gåsen springer efter Erik och slår med vingarna. Aiko skrattar.',
 'På kvällen grillar de kyckling: lår och vingar. – I Skåne äter man gås i november, säger mostern.',
 '– Och i USA äter man kalkon, säger Erik. – I Japan äter många kyckling på jul, säger Aiko, och alla skrattar.'],
 [ch('q1', 'detail', 'Vem väcker Aiko och Erik på morgonen?', ['Tuppen', 'Mostern', 'Gåsen', 'En anka'],
     'På morgonen väcker tuppen dem klockan fem.', '{朝|あさ}5{時|じ}に、おんどりが{二人|ふたり}を{起|お}こします。'),
  tf('q2', 'detail', 'En höna värper nästan ett ägg om dagen.', True,
     'Varje höna värper nästan ett ägg om dagen.', 'めんどりはほぼ{毎日|まいにち}{卵|たまご}を1つ{産|う}みます。'),
  ch('q3', 'usage', 'Varför är ägg bra mat, enligt mostern?', ['De har mycket protein.', 'De är billiga.', 'De är lätta att grilla.', 'De är söta.'],
     'De har mycket protein.', '{卵|たまご}にはたんぱく{質|しつ}がたくさんあるからです。'),
  ch('q4', 'detail', 'Vad grillar de på kvällen?', ['Lår och vingar av kyckling', 'En gås', 'En kalkon', 'En anka'],
     'På kvällen grillar de kyckling: lår och vingar.', '{夜|よる}に{鶏|とり}のももと{手羽|てば}をグリルで{焼|や}きます。'),
  tf('q5', 'inference', 'Erik och mostern visste inte att många i Japan äter kyckling på jul.', True,
     '– I Japan äter många kyckling på jul, säger Aiko, och alla skrattar.', 'アイコの{話|はなし}を{聞|き}いてみんなが{笑|わら}うので、{二人|ふたり}は{知|し}らなかったと{考|かんが}えられます。')])
conv = ('Ni pratar om fåglar på en gård och om fågel som mat i Sverige och i Japan.',
 ['Har du varit på en gård med djur? Vad gjorde du där?', 'Vilka rätter med kyckling är vanliga i Japan?',
  'Varför äter många i Japan kyckling på jul, tror du?', 'Grillar du gärna? Vad grillar du?'])
FS = [
 {'text': 'En värphöna lägger ungefär 300 ägg om året, alltså nästan ett om dagen.', 'source': 'Svenska Ägg (branschorganisation): fakta om äggproduktion', 'checked': '2026-11-28', 'recheck': 'årligen'},
 {'text': 'I Skåne äter man gås på Mårtensafton den 10 november.', 'source': 'Nordiska museet: Mårtensafton', 'checked': '2026-11-28', 'recheck': 'aldrig'},
 {'text': 'Kalkon är traditionell mat på Thanksgiving i USA, och i Japan äter många friterad kyckling vid jul.', 'source': 'Nationalencyklopedin: Thanksgiving Day; BBC 2016: Why Japan celebrates Christmas with KFC', 'checked': '2026-11-28', 'recheck': 'aldrig'}]
vd(56, 'faglar-pa-garden-och-tallriken', 'Fåglar på gården och på tallriken', '{農場|のうじょう}の{鳥|とり}と{鳥|とり}の{料理|りょうり}',
   'Lär dig prata om fåglar på en gård och om fågel som mat, och berätta vad man äter till jul och fest i olika länder.',
   '{農場|のうじょう}の{鳥|とり}や{食|た}べ{物|もの}としての{鳥|とり}について{話|はな}し、{国|くに}によってクリスマスやお{祝|いわ}いに{何|なに}を{食|た}べるかを{話|はな}せるようになります。',
   'A2', reading, conv, tags=['mat', 'fågel'], factSources=FS)
