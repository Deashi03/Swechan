import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('En natt och en morgon hos familjen', [
 'Mia sov över hos sin kompis Ella i fredags. Leo var ensam i rummet och var lite rädd. Han drömde att en stor hund sprang efter honom.',
 'Mitt i natten vaknade Aiko. Erik snarkade högt bredvid henne. Hon gick upp, drack ett glas vatten och lade sig igen, men hon kunde inte somna om. Först vid fyra somnade hon till slut.',
 'På morgonen lyste morgonsolen in i sovrummet. Klockan var redan sju. – Nu har vi bråttom! sa Aiko. Erik skulle gå hemifrån halv åtta, och Leo skulle till skolan.',
 'Det blev ingen lugn frukost den dagen. Erik åt en smörgås på språng i hallen. Aiko gjorde en näringsrik smoothie med banan och havre till Leo. – Drick den i bilen, sa hon.',
 'Sedan packade hon två lunchlådor med ris och kyckling från middagen. – Glöm inte att ta med dig lunchlådan, sa hon till Erik. Han tog den, men han glömde nycklarna. Två minuter senare stod han i dörren igen.'],
 [ch('q1', 'detail', 'Var sov Mia i fredags?', ['Hos sin kompis Ella', 'I sitt eget rum', 'Hos mormor', 'I föräldrarnas säng'],
     'Mia sov över hos sin kompis Ella i fredags.', 'ミアは{金曜日|きんようび}、{友達|ともだち}のエラの{家|いえ}に{泊|と}まりました。'),
  ch('q2', 'inference', 'Varför vaknade Aiko mitt i natten?', ['Erik snarkade högt.', 'Leo var sjuk.', 'Morgonsolen lyste in.', 'Hon var hungrig.'],
     'Erik snarkade högt bredvid henne.', '{隣|となり}でエリックが{大|おお}きないびきをかいていたからです。'),
  tf('q3', 'detail', 'Aiko somnade om direkt.', False,
     'Hon gick upp, drack ett glas vatten och lade sig igen, men hon kunde inte somna om.', 'アイコはまた{横|よこ}になりましたが、なかなか{眠|ねむ}れませんでした。'),
  ch('q4', 'usage', 'Erik äter frukost ”på språng”. Vad betyder det?', ['Han äter medan han är på väg och har bråttom.', 'Han äter mycket långsamt.', 'Han äter ingen frukost.', 'Han äter på ett kafé.'],
     'Erik åt en smörgås på språng i hallen.', '「på språng」は、{急|いそ}いでいて{座|すわ}らずに{移動|いどう}しながら、という{意味|いみ}です。'),
  tf('q5', 'inference', 'Erik kom tillbaka eftersom han hade glömt något.', True,
     'Han tog den, men han glömde nycklarna.', 'エリックは{鍵|かぎ}を{忘|わす}れたので、{戻|もど}ってきました。')])
conv = ('Ni pratar om sömn och om hur morgnarna ser ut hemma.',
 ['Brukar du somna om när du vaknar på natten? Vad gör du då?', 'Kommer du ihåg vad du drömde i natt?', 'Äter du frukost i lugn och ro eller på språng?', 'Är det vanligt med lunchlåda i Japan och i Sverige? Vad har du i din?'])
v3(116, 'somn-och-morgonbradska', 'Sömn och morgonbrådska', '{睡眠|すいみん}と{朝|あさ}のあわただしさ',
   'Lär dig berätta hur du har sovit, vad som hände på natten och hur du gör när det är bråttom på morgonen innan du går hemifrån.',
   'よく{眠|ねむ}れたか、{夜|よる}に{何|なに}があったか、{家|いえ}を{出|で}る{前|まえ}の{急|いそ}がしい{朝|あさ}をどう{過|す}ごすかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'sömn', 'morgon'])
