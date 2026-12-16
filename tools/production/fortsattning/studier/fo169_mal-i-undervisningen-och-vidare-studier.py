import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.certifikat.1', examples=[{'sv': 'För att få arbeta med gas behöver man ett certifikat.', 'ja': 'ガスを{扱|あつか}う{仕事|しごと}をするには、{資格証明書|しかくしょうめいしょ}が{必要|ひつよう}です。'},
    {'sv': 'Hans certifikat gäller i fem år, och sedan behöver han ett nytt.', 'ja': '{彼|かれ}の{資格証|しかくしょう}は5{年間|ねんかん}{有効|ゆうこう}で、その{後|あと}は{新|あたら}しいものが{必要|ひつよう}です。'}],
    explanation={'sv': 'Ett certifikat visar att man har klarat en utbildning eller ett prov, ofta inom bygg och teknik. Till exempel behöver den som arbetar med gas eller med vissa maskiner ett certifikat. Ofta gäller certifikatet bara några år, och sedan behöver man ett nytt.',
    'ja': '「certifikat」は、{研修|けんしゅう}や{試験|しけん}に{合格|ごうかく}したことを{示|しめ}すもので、{建設|けんせつ}や{技術|ぎじゅつ}の{分野|ぶんや}によくあります。たとえば、ガスや{特定|とくてい}の{機械|きかい}を{扱|あつか}う{人|ひと}には{資格証明書|しかくしょうめいしょ}が{必要|ひつよう}です。{有効期間|ゆうこうきかん}は{数年|すうねん}だけのことが{多|おお}く、その{後|あと}は{新|あたら}しいものが{必要|ひつよう}です。'})
fix('s.studiemedel.1', explanation={'sv': 'Studiemedel är pengar som hjälper en att leva medan man studerar. Den mindre delen får man behålla, och den större delen betalar man tillbaka under många år. Man kan få studiemedel när man läser på vuxenutbildningen, folkhögskola eller högskola, även som vuxen upp till ungefär 60 år.',
    'ja': '「studiemedel」は、{勉強|べんきょう}している{間|あいだ}の{生活|せいかつ}を{助|たす}けるお{金|かね}です。{少|すく}ないほうの{部分|ぶぶん}はもらえますが、{多|おお}いほうの{部分|ぶぶん}は{何年|なんねん}もかけて{返|かえ}します。{成人教育|せいじんきょういく}、{国民高等学校|こくみんこうとうがっこう}、{大学|だいがく}で{学|まな}ぶときに、{大人|おとな}でも60{歳|さい}ぐらいまで{受|う}けられます。'})

reading = ('Mål som alla förstår', [
 'Vad ska eleverna kunna när kursen är slut? Det är den första frågan en lärare ställer när hon planerar. Svaret är kursens kunskapsmål. Ett bra mål är tydligt, och ofta är det också mätbart. ”Du ska kunna 200 nya ord” är lättare att följa upp än ”Du ska bli bättre på engelska”.',
 'Målen ska inte bara stå i ett dokument. Läraren måste tydliggöra dem för eleverna, till exempel genom att skriva dem på tavlan i början av lektionen. Då vet alla vad de ska arbeta mot.',
 'En kurs behöver också en progression. Först lär sig eleverna grunderna, och sedan blir uppgifterna svårare i steg. Faktakunskaper, som namn, år och begrepp, kommer ofta först. Men eleverna ska också förstå sammanhang och kunna använda det de vet.',
 'För att förmedla svåra saker använder många lärare ett vardagsexempel. Den som ska förklara bråk kan dela en pizza i fyra delar, och den som ska förklara procent kan prata om rea i en affär. Eleverna känner igen situationen och förstår lättare.',
 'Samma tankar finns i utbildningar för vuxna. På en yrkesutbildning är målet ofta att deltagarna ska klara ett prov och få ett certifikat som visar att de får göra arbetet. Till många sådana utbildningar finns det fler sökande än platser. Den som studerar kan ofta få studiemedel från CSN. En del av pengarna får man behålla, och resten betalar man tillbaka.',
 ], [
 ch('q1', 'detail', 'Vilket mål är mätbart, enligt texten?', ['Du ska kunna 200 nya ord', 'Du ska bli bättre på engelska', 'Du ska tycka om ämnet', 'Du ska förstå sammanhang'],
    '”Du ska kunna 200 nya ord” är lättare att följa upp än ”Du ska bli bättre på engelska”.',
    '「200{語|ご}の{新|あたら}しい{単語|たんご}を{覚|おぼ}える」は{数|かず}で{確|たし}かめられるので、{測定|そくてい}できる{目標|もくひょう}です。'),
 ch('q2', 'usage', 'Vad gör en lärare som tydliggör målen?', ['Hon visar dem så att alla förstår', 'Hon gör målen svårare', 'Hon tar bort några mål', 'Hon skriver ett prov'],
    'Läraren måste tydliggöra dem för eleverna, till exempel genom att skriva dem på tavlan i början av lektionen.',
    '{目標|もくひょう}を{黒板|こくばん}に{書|か}くなどして、みんなにはっきり{示|しめ}します。'),
 tf('q3', 'detail', 'Enligt texten räcker det att eleverna har faktakunskaper.', False,
    'Men eleverna ska också förstå sammanhang och kunna använda det de vet.',
    '{事実|じじつ}の{知識|ちしき}だけでなく、つながりを{理解|りかい}し、{知|し}っていることを{使|つか}えることも{必要|ひつよう}です。'),
 ch('q4', 'inference', 'Varför kan en lärare dela en pizza i fyra delar?', ['För att förmedla vad bråk är', 'För att eleverna är hungriga', 'För att förklara procent', 'För att visa en progression'],
    'Den som ska förklara bråk kan dela en pizza i fyra delar, och den som ska förklara procent kan prata om rea i en affär.',
    'ピザは{分数|ぶんすう}を{伝|つた}えるための{身近|みぢか}な{例|れい}です。'),
 tf('q5', 'inference', 'Studiemedel är pengar som man aldrig behöver betala tillbaka.', False,
    'En del av pengarna får man behålla, och resten betalar man tillbaka.',
    '{一部|いちぶ}はもらえますが、{残|のこ}りは{返|かえ}さなければなりません。'),
 ])
conv = ('Ni pratar om mål när man lär sig något.', ['Har du ett mätbart mål för din svenska just nu?', 'Vilket vardagsexempel har hjälpt dig att förstå något svårt?', 'Vad är viktigast i skolan: faktakunskaper eller att förstå sammanhang?', 'Vilken utbildning skulle du vilja gå om du fick studiemedel?'])
fo(169, 'mal-i-undervisningen-och-vidare-studier', 'Mål i undervisningen och vidare studier', '{授業|じゅぎょう}の{目標|もくひょう}とその{先|さき}の{学|まな}び',
   'Du lär dig förklara hur en lärare sätter upp och visar mål för en kurs, hur undervisningen kan bli lättare att förstå och vad som gäller när vuxna söker en utbildning och studerar med stöd från staten.',
   '{先生|せんせい}がコースの{目標|もくひょう}をどう{立|た}てて{示|しめ}すか、{授業|じゅぎょう}をどうすれば{分|わ}かりやすくできるか、そして{大人|おとな}が{教育|きょういく}に{応募|おうぼ}し、{国|くに}の{支援|しえん}を{受|う}けて{学|まな}ぶときのしくみを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['utbildning', 'pedagogik', 'mål'], factSources=[
   ('Studiemedel består av ett bidrag och ett lån, söks hos CSN och kan i regel fås upp till det år man fyller 60.', 'CSN (csn.se)', 'årligen')])
