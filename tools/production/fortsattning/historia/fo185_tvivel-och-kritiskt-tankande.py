import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.sinnesvilla.1', examples=[{'sv': 'Att en rak pinne ser böjd ut i vattnet är en sinnesvilla.', 'ja': 'まっすぐな{棒|ぼう}が{水|みず}の{中|なか}で{曲|ま}がって{見|み}えるのは{錯覚|さっかく}です。'},
    {'sv': 'När det är varmt kan en torr väg se våt ut. Det är en sinnesvilla.', 'ja': '{暑|あつ}いときには、{乾|かわ}いた{道|みち}がぬれているように{見|み}えることがあります。それは{錯覚|さっかく}です。'}],
    explanation={'sv': 'En sinnesvilla är när ögonen eller andra sinnen ger en felaktig bild av verkligheten. Ett klassiskt exempel är en rak pinne som ser böjd ut när den står i vatten. Filosofer har använt sinnesvillor för att visa att vi inte alltid kan lita på sinnena.',
    'ja': '「sinnesvilla」は、{目|め}やほかの{感覚|かんかく}が{現実|げんじつ}を{誤|あやま}って{伝|つた}えることです。{有名|ゆうめい}な{例|れい}は、まっすぐな{棒|ぼう}が{水|みず}に{入|い}ると{曲|ま}がって{見|み}えることです。{哲学者|てつがくしゃ}たちは{錯覚|さっかく}を{例|れい}に、{感覚|かんかく}はいつも{信頼|しんらい}できるわけではないことを{示|しめ}してきました。'})
fix('s.dogm.1', explanation={'sv': 'En dogm är något som en grupp bestämmer är sant, utan att man ska pröva det. Kyrkan hade dogmer om tron, men på 1500- och 1600-talet krockade en del av kyrkans läror med det som forskarna såg. Man kan också använda ordet negativt om idéer som någon håller fast vid utan att tänka: Han är fast i gamla dogmer.',
    'ja': '「dogm」は、{確|たし}かめることなく、あるグループが{真実|しんじつ}だと{決|き}めたことです。{教会|きょうかい}には{信仰|しんこう}についての{教義|きょうぎ}がありましたが、16～17{世紀|せいき}には、{教会|きょうかい}の{教|おし}えの{一部|いちぶ}が{学者|がくしゃ}たちの{観察|かんさつ}と{衝突|しょうとつ}しました。よく{考|かんが}えずにしがみついている{考|かんが}えについて、{否定的|ひていてき}に{使|つか}うこともあります：Han är fast i gamla dogmer（{彼|かれ}は{古|ふる}い{固定観念|こていかんねん}にとらわれている）。'})
fix('s.kritiskt-tänkande.1', defSv='När man inte tror på allt direkt, utan tar reda på om det stämmer och vem som säger det.')
fix('s.vittnesmål.1', examples=[{'sv': 'Hennes vittnesmål var mycket viktigt för domstolens beslut.', 'ja': '{彼女|かのじょ}の{証言|しょうげん}は、{裁判所|さいばんしょ}の{判断|はんだん}にとってとても{重要|じゅうよう}でした。'},
    {'sv': 'Domstolen ansåg att vittnesmålen gick isär på flera punkter.', 'ja': '{裁判所|さいばんしょ}は、{証言|しょうげん}がいくつかの{点|てん}で{食|く}い{違|ちが}っていると{判断|はんだん}しました。'}],
    explanation={'sv': 'Ett vittnesmål är vittnets berättelse om det som vittnet har sett eller hört. I domstolen lämnar vittnet sitt vittnesmål efter att ha lovat att tala sanning. Domstolen bedömer sedan hur mycket man kan lita på vittnesmålet.',
    'ja': '「vittnesmål」は、{証人|しょうにん}が{見|み}たり{聞|き}いたりしたことについての{話|はなし}です。{裁判所|さいばんしょ}では、{証人|しょうにん}は{真実|しんじつ}を{話|はな}すと{約束|やくそく}したうえで{証言|しょうげん}します。そのあと{裁判所|さいばんしょ}が、その{証言|しょうげん}をどれくらい{信頼|しんらい}できるかを{判断|はんだん}します。'})

reading = ('Kan vi lita på det vi ser?', [
 'Våra sinnen kan bedra oss. En rak pinne som står i vatten ser böjd ut, och på en varm väg kan det se ut som om det finns vatten längre bort. Sådana sinnesvillor visar att vi inte alltid kan lita på det vi ser.',
 'Redan i antikens Grekland fanns det filosofer som menade att vi aldrig kan veta något helt säkert. Den tanken kallas skepticism. På 1600-talet gick Descartes ett steg längre. Med metodiskt tvivel tvivlade han på allt som gick att tvivla på: sinnena, minnet och till och med att han var vaken.',
 'Descartes letade efter något som var ovedersägligt. Han kom fram till att han inte kunde tvivla på att han själv tänkte. ”Jag tänker, alltså är jag” blev en av filosofins mest kända meningar.',
 'Under samma tid hade kyrkan dogmer som man inte fick ifrågasätta, till exempel att jorden låg i centrum. Forskarna började i stället pröva idéer med iakttagelser och försök. Det var ett nytt sätt att söka kunskap.',
 'I dag talar man om kritiskt tänkande. Den som är lättlurad tror på allt, men den som tänker kritiskt frågar vem som säger något och varför. Det gäller också i domstolen: även ett vittnesmål kan vara fel, eftersom ett vittne kan minnas fel eller vilja vilseleda domstolen.',
 ], [
 ch('q1', 'detail', 'Vad tvivlade Descartes på?', ['Allt som gick att tvivla på', 'Bara kyrkans dogmer', 'Bara det andra sa', 'Ingenting alls'],
    'Med metodiskt tvivel tvivlade han på allt som gick att tvivla på: sinnena, minnet och till och med att han var vaken.',
    'デカルトは、{感覚|かんかく}や{記憶|きおく}、{自分|じぶん}が{起|お}きていることさえ、{疑|うたが}えるものはすべて{疑|うたが}いました。'),
 ch('q2', 'usage', 'Vad är en sinnesvilla?', ['När sinnena ger en felaktig bild', 'En dogm i kyrkan', 'Ett vittnesmål i domstolen', 'En känd mening'],
    'Sådana sinnesvillor visar att vi inte alltid kan lita på det vi ser.',
    '「sinnesvilla」は、{感覚|かんかく}にだまされて、{実際|じっさい}とは{違|ちが}うように{見|み}えることです。'),
 tf('q3', 'detail', 'Descartes kom fram till att han inte kunde tvivla på att han tänkte.', True,
    'Han kom fram till att han inte kunde tvivla på att han själv tänkte.',
    'デカルトは、{自分|じぶん}が{考|かんが}えていることだけは{疑|うたが}えないという{結論|けつろん}に{達|たっ}しました。'),
 ch('q4', 'inference', 'Varför kan ett vittnesmål vara fel?', ['Vittnet kan minnas fel', 'Domstolen är lättlurad', 'Vittnen får inte tala', 'Det finns aldrig vittnen'],
    'Det gäller också i domstolen: även ett vittnesmål kan vara fel, eftersom ett vittne kan minnas fel eller vilja vilseleda domstolen.',
    '{証人|しょうにん}は{記憶|きおく}ちがいをしたり、わざと{裁判所|さいばんしょ}を{誤解|ごかい}させようとしたりすることがあるからです。'),
 tf('q5', 'inference', 'Den som tänker kritiskt tror på allt som står i en text.', False,
    'Den som är lättlurad tror på allt, men den som tänker kritiskt frågar vem som säger något och varför.',
    '{批判的|ひはんてき}に{考|かんが}える{人|ひと}は、{誰|だれ}が{何|なん}のために{言|い}っているのかを{問|と}います。'),
 ])
conv = ('Ni pratar om tvivel, sanning och hur man vet vad som stämmer.',
 ['Har dina sinnen någon gång lurat dig? Berätta.', 'När är det bra att tvivla, och när blir det för mycket?',
  'Hur gör du för att veta om en nyhet på nätet stämmer?', 'Varför tror du att människor ibland är lättlurade?'])
fo(185, 'tvivel-och-kritiskt-tankande', 'Tvivel och kritiskt tänkande', '{懐疑|かいぎ}と{批判的思考|ひはんてきしこう}',
   'Lär dig förklara varför filosofer har tvivlat på sinnena, vad Descartes kom fram till och hur man tänker kritiskt i dag.',
   'なぜ{哲学者|てつがくしゃ}たちが{感覚|かんかく}を{疑|うたが}ってきたのか、デカルトがどんな{結論|けつろん}に{達|たっ}したのか、そして{今日|こんにち}どのように{批判的|ひはんてき}に{考|かんが}えるのかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['historia', 'filosofi', 'kunskapsteori'],
   factSources=[('Skepticismen har rötter i antikens Grekland (bland annat Pyrrhon). Descartes använde metodiskt tvivel och kom fram till ”jag tänker, alltså är jag” (cogito ergo sum).', 'Nationalencyklopedin, artiklarna skepticism och René Descartes', 'aldrig')])
