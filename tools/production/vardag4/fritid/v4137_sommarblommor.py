import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *

reading = ('Midsommar på landet', [
 'Kenji firade midsommar hos sin kollega Anna och hennes familj på landet. På förmiddagen gick de ut på ängen för att plocka blommor. Där växte vita prästkragar, blå blåklockor och små gula smörblommor.',
 'Vid åkern lyste röda vallmor, och mitt bland dem stod några klarblå kornblålor. – Förr fanns det många fler, sa Annas mamma. Längs järnvägen växte rosa rallarros. – Ingen har satt de här blommorna. De är vildblommor och växer av sig själva, sa hon.',
 'I skogen visade Anna en liten rosa blomma på marken. – Det här är linnea. Det är Smålands landskapsblomma, sa hon. Vid sjön låg vita näckrosor på vattnet, och vid huset doftade kaprifolen.',
 'Efter lunch satte sig alla och band blomsterkransar av midsommarblomster, prästkragar och blåklockor. Resten av blommorna satte de i en stor vas på bordet. Kenji fick en blomsterkrans på huvudet.',
 'På natten berättade Anna om en gammal tradition: man plockar sju sorters blommor och lägger dem under kudden. Då drömmer man om den man ska gifta sig med. Kenji försökte, men han drömde bara om sill. Nästa dag hade blommorna i vasen redan börjat vissna.',
 ],
 [
  ch('q1', 'detail', 'Vilka blommor växte på ängen?', ['Prästkragar, blåklockor och smörblommor', 'Näckrosor och kaprifol', 'Bara vallmor', 'Linnea och rallarros'],
     'Där växte vita prästkragar, blå blåklockor och små gula smörblommor.', 'フランスギク、イトシャジン、キンポウゲが{生|は}えていました。', correct=0),
  ch('q2', 'usage', 'Vad menar Annas mamma med att blommorna är vildblommor?', ['De växer i naturen utan att någon har satt dem där', 'Någon har köpt dem i en affär', 'De växer bara i vatten', 'De är mycket stora'],
     '– Ingen har satt de här blommorna.', '{誰|だれ}も{植|う}えていない、{自然|しぜん}にひとりでに{生|は}えた{花|はな}のことです。', correct=1),
  ch('q3', 'detail', 'Var växte linnean?', ['På marken i skogen', 'Vid järnvägen', 'På vattnet i sjön', 'I en vas på bordet'],
     'I skogen visade Anna en liten rosa blomma på marken.', '{森|もり}の{地面|じめん}に{生|は}えていました。', correct=3),
  tf('q4', 'detail', 'Kenji drömde om den han ska gifta sig med.', False,
     'Kenji försökte, men han drömde bara om sill.', 'ケンジはニシンの{夢|ゆめ}しか{見|み}ませんでした。'),
  tf('q5', 'inference', 'Kornblålor var vanligare förr än i dag.', True,
     '– Förr fanns det många fler, sa Annas mamma.', '{昔|むかし}はもっとたくさんありました。'),
 ])
conv = ('Ni pratar om sommarblommor och om traditioner med blommor.',
 ['Vilken är din favoritblomma på sommaren?', 'Har du gjort en blomsterkrans någon gång?', 'Finns det en tradition med blommor i Japan som liknar sju sorters blommor?', 'Vilken blomma skulle du välja som symbol för din stad eller prefektur?'])
v4(137, 'sommarblommor', 'Sommarblommor', '{夏|なつ}の{花|はな}',
   'Lär dig namnen på vanliga svenska sommarblommor och hur blommor hör ihop med midsommar och andra traditioner.',
   'スウェーデンでよく{見|み}られる{夏|なつ}の{花|はな}の{名前|なまえ}と、{夏至祭|げしさい}などの{伝統|でんとう}と{花|はな}とのかかわりを{学|まな}びます。',
   'B1', reading, conv, tags=['natur', 'växter', 'blommor'], factSources=[('Linnea (Linnaea borealis) är Smålands landskapsblomma och är uppkallad efter Carl von Linné.', 'Uppsala universitet, Linnémuseet; Nationalencyklopedin, ”linnea”', 'aldrig'), ('Kornblålan minskade kraftigt när jordbruket började bekämpa ogräs.', 'Nationalencyklopedin, ”blåklint”', 'aldrig'), ('Rallarrosen växer gärna på öppna platser, till exempel längs järnvägar och där skog har huggits ned.', 'Nationalencyklopedin, ”mjölkört”', 'aldrig'), ('Sju sorters blommor under kudden på midsommarnatten är en svensk folktradition.', 'Institutet för språk och folkminnen, ”Midsommar”', 'aldrig')])
