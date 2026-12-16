import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.misstanke.1', examples=[
    {'sv': 'Vid misstanke om brand ska man ringa 112.', 'ja': '{火事|かじ}の{疑|うたが}いがあるときは112に{電話|でんわ}してください。'}])
fix('s.kallelse.1',
    usageNote={'sv': 'En kallelse är brevet eller meddelandet, och bli kallad är det som händer med en. En läkartid kan man boka själv, men en kallelse får man när någon annan har bokat. Ett sms som påminner en om tiden kommer bara för att man inte ska glömma.',
               'ja': '「kallelse」は{手紙|てがみ}やメッセージのことで、「bli kallad」は{呼|よ}び{出|だ}されることです。{診察|しんさつ}の{予約|よやく}（läkartid）は{自分|じぶん}でとれますが、「kallelse」はほかの{人|ひと}が{予約|よやく}したときに{届|とど}きます。{時間|じかん}を{知|し}らせるSMSは、{忘|わす}れないためだけのものです。'},
    explanation={'sv': 'En kallelse betyder att någon annan har bokat en tid åt en och nu kallar en dit. I vården får man till exempel kallelser till kontroller eller samtal med en läkare, ofta i brevlådan eller i en app. Där står det när och var man ska komma. Kan man inte komma ska man höra av sig och boka en ny tid.',
                 'ja': '「kallelse」は、{誰|だれ}かが{自分|じぶん}のために{予約|よやく}をとり、そこへ{来|く}るように{呼|よ}び{出|だ}すものです。{医療|いりょう}では、{検査|けんさ}や{医師|いし}との{面談|めんだん}などの{呼|よ}び{出|だ}しが、{郵便受|ゆうびんう}けやアプリに{届|とど}きます。いつ、どこに{来|く}ればよいかが{書|か}いてあります。{行|い}けないときは{連絡|れんらく}して、{新|あたら}しい{時間|じかん}を{予約|よやく}しなければなりません。'})
fix('s.kroppsvisitera.1', examples=[
    {'sv': 'De kroppsvisiterade honom i säkerhetskontrollen på flygplatsen.', 'ja': '{彼|かれ}は{空港|くうこう}の{保安検査|ほあんけんさ}でボディチェックを{受|う}けました。'},
    {'sv': 'Polisen kan kroppsvisitera en person som är misstänkt för ett brott.', 'ja': '{警察|けいさつ}は、{犯罪|はんざい}の{疑|うたが}いがある{人|ひと}をボディチェックすることがあります。'}],
    explanation={'sv': 'På flygplatsen kan personalen kroppsvisitera en om maskinen i säkerhetskontrollen reagerar. Då känner de med händerna på kläderna, till exempel på armar, ben och rygg. Det är vanligt och betyder inte att man har gjort något fel. Man kan be om att det görs av någon av samma kön, eller i ett eget rum.',
                 'ja': '{空港|くうこう}では、{保安検査|ほあんけんさ}の{機械|きかい}が{反応|はんのう}すると、{係員|かかりいん}が「kroppsvisitera」することがあります。{腕|うで}・{脚|あし}・{背中|せなか}などを{服|ふく}の{上|うえ}から{手|て}で{触|さわ}って{調|しら}べます。よくあることで、{何|なに}か{悪|わる}いことをしたという{意味|いみ}ではありません。{同性|どうせい}の{係員|かかりいん}や{別室|べっしつ}での{検査|けんさ}を{頼|たの}むこともできます。'})
fix('s.motstridig.1', usageNote={
    'sv': 'Motstridig beskriver saker som går emot varandra, både känslor och information. Om en person har två olika känslor på samma gång säger man ofta att hon har blandade känslor.',
    'ja': '「motstridig」は、{気持|きも}ちでも{情報|じょうほう}でも、{互|たが}いに{食|く}い{違|ちが}うものを{表|あらわ}します。{一人|ひとり}の{人|ひと}が{同時|どうじ}に{二|ふた}つの{違|ちが}う{気持|きも}ちを{持|も}っているときは、「blandade känslor（{複雑|ふくざつ}な{気持|きも}ち）」とよく{言|い}います。'})
fix('s.kallelse.1', synonyms=[{'senseId': 's.sms-påminnelse.1', 'relation': 'related'}])
fix('s.kroppsvisitera.1', synonyms=[{'senseId': 's.larma.1', 'relation': 'related'}])
fix('s.motstridig.1', synonyms=[{'senseId': 's.ambivalent.1', 'relation': 'near'}])
reading = ('Från tips till samtal med polisen', [
 'När ett brott har skett behöver polisen ofta hjälp från allmänheten. Ett vittne eller brottsoffret kan ge ett signalement, alltså en beskrivning av hur gärningspersonen ser ut: ålder, längd, hår och kläder. Med signalementet kan polisen gå ut med en efterlysning på nätet, i tidningen eller på tv.',
 'Efter en efterlysning kommer ofta tips. Ett tips kan vara att någon har sett en bil eller en person på en viss plats. Alla tips stämmer inte, och ibland får polisen motstridiga uppgifter: ett vittne säger att mannen hade en grön jacka, ett annat att jackan var blå. Då måste polisen ta reda på vad som är sant.',
 'När uppgifterna pekar mot en viss person får polisen en misstanke. Lagen skiljer mellan olika grader av misstanke. Den som är skäligen misstänkt har konkreta fakta emot sig, till exempel ett vittne eller ett spår. Den som är misstänkt på sannolika skäl är ännu starkare misstänkt: det är troligare att personen har gjort det än att hen inte har gjort det. Först då kan en domstol besluta att personen ska sitta kvar i en cell medan polisen arbetar vidare.',
 'Ju starkare misstanken är, desto mer får polisen göra. Polisen kan till exempel kroppsvisitera en misstänkt person för att se om hen har ett vapen eller något annat som kan bli ett bevis.',
 'Den som polisen vill prata med får ofta en kallelse, med tid och plats. Även brottsoffret och vittnen kan få en kallelse. Ett brottsoffer får ta med sig en stödperson till samtalet med polisen, till exempel en vän eller någon från en förening som hjälper brottsoffer.'],
 [ch('q1', 'detail', 'Vad är ett signalement?', ['En beskrivning av hur gärningspersonen ser ut', 'Ett brev från polisen med tid och plats', 'En grad av misstanke i lagen', 'Ett tips från allmänheten'],
     'Ett vittne eller brottsoffret kan ge ett signalement, alltså en beskrivning av hur gärningspersonen ser ut: ålder, längd, hår och kläder.', '「signalement」は、{犯人|はんにん}の{年齢|ねんれい}、{身長|しんちょう}、{髪|かみ}、{服|ふく}など、{見|み}た{目|め}を{説明|せつめい}したものです。'),
  ch('q2', 'usage', 'Vilket ord passar? Två vittnen säger olika saker om samma jacka. Polisen har fått … uppgifter.', ['motstridiga', 'starka', 'samma', 'korta'],
     'Alla tips stämmer inte, och ibland får polisen motstridiga uppgifter: ett vittne säger att mannen hade en grön jacka, ett annat att jackan var blå.', '{目撃者|もくげきしゃ}の{話|はなし}が{食|く}い{違|ちが}うとき、「motstridiga uppgifter（{矛盾|むじゅん}した{情報|じょうほう}）」と{言|い}います。'),
  tf('q3', 'inference', 'Misstänkt på sannolika skäl är en svagare misstanke än skäligen misstänkt.', False,
     'Den som är misstänkt på sannolika skäl är ännu starkare misstänkt: det är troligare att personen har gjort det än att hen inte har gjort det.', '「på sannolika skäl」は「skäligen misstänkt」よりも{強|つよ}い{嫌疑|けんぎ}です。'),
  tf('q4', 'detail', 'Ett brottsoffer får ta med sig en stödperson till samtalet med polisen.', True,
     'Ett brottsoffer får ta med sig en stödperson till samtalet med polisen, till exempel en vän eller någon från en förening som hjälper brottsoffer.', '{被害者|ひがいしゃ}は、{友達|ともだち}などの{支|ささ}えになる{人|ひと}を{警察|けいさつ}との{面談|めんだん}に{連|つ}れて{行|い}けます。'),
  ch('q5', 'inference', 'Varför går polisen ut med en efterlysning?', ['För att få hjälp från allmänheten', 'För att kroppsvisitera någon', 'För att boka ett förhör', 'För att skydda vittnen'],
     'När ett brott har skett behöver polisen ofta hjälp från allmänheten.', '{警察|けいさつ}は{一般|いっぱん}の{人|ひと}の{協力|きょうりょく}を{得|え}るために、{捜索|そうさく}を{呼|よ}びかけます。')])
conv = ('Ni pratar om hur polisen samarbetar med allmänheten och om rättigheter för den som är misstänkt.',
 ['Har du sett en efterlysning på nätet eller på tv? Vad handlade den om?', 'Skulle du ringa polisen med ett tips? Varför eller varför inte?',
  'Varför tror du att lagen har olika grader av misstanke?', 'Hur hjälper man brottsoffer i Japan? Finns det något som liknar en stödperson?'])
fd(19, 'efterlysning-och-misstanke', 'Efterlysning och misstanke', '{捜索|そうさく}の{呼|よ}びかけと{嫌疑|けんぎ}',
   'Lär dig förklara hur polisen får hjälp från allmänheten, hur lagen skiljer mellan olika grader av misstanke och vilka rättigheter ett brottsoffer har vid ett förhör.',
   '{警察|けいさつ}が{一般|いっぱん}の{人|ひと}からどのように{協力|きょうりょく}を{得|え}るか、{法律|ほうりつ}が{嫌疑|けんぎ}の{強|つよ}さをどう{区別|くべつ}するか、そして{取|と}り{調|しら}べのときに{被害者|ひがいしゃ}にどんな{権利|けんり}があるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['juridik', 'polis'])
