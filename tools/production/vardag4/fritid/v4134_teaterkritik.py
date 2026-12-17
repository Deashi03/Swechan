import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.fjärde-väggen.1', defSv='Den vägg mellan scenen och publiken som inte finns på riktigt, men som skådespelarna låtsas finns där, så att de spelar som om ingen tittade.',
    defJa='{舞台|ぶたい}と{客席|きゃくせき}の{間|あいだ}に、{本当|ほんとう}はないけれど{俳優|はいゆう}たちがあるつもりでいる{壁|かべ}。そのため{俳優|はいゆう}は、{誰|だれ}も{見|み}ていないかのように{演|えん}じる。')

reading = ('En fars i parken', [
 'Varje sommar spelar teatern i Karins stad en fars i parken. I år går Karin och Jonas på premiären. De tar med sig en picknick och sätter sig i gräset framför scenen. Friluftsteater är populärt, och snart är alla platser upptagna.',
 'Innan föreställningen börjar finns det en dockteater för barnen bredvid scenen. Barnen skrattar högt när en liten docka tappar sin hatt.',
 'Farsen handlar om en man som har glömt att han ska gifta sig. Folk springer in och ut genom dörrar, och missförstånden blir fler och fler. Skådespelarna spelar med stor spelglädje. Mitt i andra akten bryter huvudpersonen fjärde väggen: han vänder sig till publiken och frågar om någon har sett hans fru.',
 'I pausen ser Karin två scenarbetare i svarta kläder som snabbt bygger om scenen. Jonas läser i programbladet att musiken är ny och skriven just för den här uppsättningen. – Så i kväll är det uruppförande av musiken också, säger han.',
 'Nästa dag läser de recensionerna. En recensent skriver att pjäsen är rolig men för lång, och hon tror att den blir en flopp. En annan skriver: ”Årets bästa sommarfars. Det här blir en succé!” Efter en vecka är alla föreställningar slutsålda.',
 ],
 [
  ch('q1', 'detail', 'Vad finns det för barnen innan föreställningen börjar?', ['En dockteater', 'En konsert', 'En fotbollsmatch', 'En glassbil'],
     'Innan föreställningen börjar finns det en dockteater för barnen bredvid scenen.', '{開演前|かいえんまえ}に、{舞台|ぶたい}の{横|よこ}で{子|こ}どもたちのための{人形劇|にんぎょうげき}があります。'),
  ch('q2', 'usage', 'Vad gör huvudpersonen när han bryter fjärde väggen?', ['Han pratar direkt med publiken', 'Han går av scenen', 'Han slår sönder en vägg', 'Han glömmer vad han ska säga'],
     'Mitt i andra akten bryter huvudpersonen fjärde väggen: han vänder sig till publiken och frågar om någon har sett hans fru.', '{主人公|しゅじんこう}は{観客|かんきゃく}のほうを{向|む}いて、{直接|ちょくせつ}{話|はな}しかけます。これが「{第四|だいよん}の{壁|かべ}を{破|やぶ}る」ことです。'),
  tf('q3', 'detail', 'Scenarbetarna bygger om scenen under pausen.', True,
     'I pausen ser Karin två scenarbetare i svarta kläder som snabbt bygger om scenen.', '{休憩中|きゅうけいちゅう}に、{黒|くろ}い{服|ふく}を{着|き}た{裏方|うらかた}が{二人|ふたり}で{舞台|ぶたい}をすばやく{作|つく}り{変|か}えます。'),
  ch('q4', 'inference', 'Vilken recensent verkar ha rätt?', ['Den som trodde att pjäsen blir en succé', 'Den som trodde att pjäsen blir en flopp', 'Ingen av dem', 'Båda två'],
     'Efter en vecka är alla föreställningar slutsålda.', '1{週間後|しゅうかんご}には{全部|ぜんぶ}の{公演|こうえん}が{売|う}り{切|き}れたので、「{大成功|だいせいこう}になる」と{書|か}いた{批評家|ひひょうか}が{正|ただ}しかったようです。'),
  tf('q5', 'usage', 'Musiken i föreställningen har spelats många gånger förut.', False,
     '– Så i kväll är det uruppförande av musiken också, säger han.', '{音楽|おんがく}はこの{上演|じょうえん}のために{書|か}かれた{新|あたら}しいもので、{今夜|こんや}が{初演|しょえん}です。'),
 ])
conv = ('Ni pratar om teater på sommaren och om föreställningar ni har sett.',
 ['Har du sett friluftsteater eller dockteater? Hur var det?', 'Tycker du om farser? Varför eller varför inte?', 'Läser du recensioner innan du går på teater eller bio?', 'Vad gör att en föreställning blir en succé, tror du?'])
v4(134, 'sommarteater-och-recensioner', 'Sommarteater och recensioner', '{夏|なつ}の{演劇|えんげき}と{劇評|げきひょう}',
   'Lär dig berätta om en teaterkväll på sommaren och förstå vad en recensent tycker om en föreställning, om den blir en succé eller en flopp.',
   '{夏|なつ}の{観劇|かんげき}の{夜|よる}について{話|はな}し、{批評家|ひひょうか}が{公演|こうえん}をどう{評価|ひょうか}しているか、{大成功|だいせいこう}になるか{失敗|しっぱい}に{終|お}わるかを{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['teater', 'kultur', 'recensioner'])
