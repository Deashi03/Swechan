import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.ersättning.1', explanation={
 'sv': 'Ersättning är pengar eller något annat som man får när något har gått fel eller för att man har förlorat något, till exempel om en väska har kommit bort på en resa. Ordet kan också betyda betalning för ett arbete.',
 'ja': '「ersättning」は、{旅行|りょこう}でかばんがなくなったときなど、{何|なに}かがうまくいかなかったり{何|なに}かを{失|うしな}ったりしたときにもらうお{金|かね}などです。{仕事|しごと}の{報酬|ほうしゅう}という{意味|いみ}もあります。'})
fix('s.konsumentvägledare.1', defSv='En person på kommunen som ger gratis råd till människor som har köpt något.',
    defJa='{買|か}い{物|もの}をした{人|ひと}に{無料|むりょう}でアドバイスをする{市|し}の{職員|しょくいん}。',
    explanation={
 'sv': 'En konsumentvägledare är en person som arbetar på kommunen och ger gratis råd till vanliga människor om köp, fel på varor och avtal. Man kan ringa eller mejla dit när man inte vet vad man ska göra.',
 'ja': '「konsumentvägledare」は、{市|し}で{働|はたら}き、{買|か}い{物|もの}・{商品|しょうひん}の{不具合|ふぐあい}・{契約|けいやく}について{一般|いっぱん}の{人|ひと}に{無料|むりょう}でアドバイスする{人|ひと}です。どうすればいいかわからないとき、{電話|でんわ}やメールで{相談|そうだん}できます。'})
fix('s.ARN.1', defSv='En myndighet i Sverige som kan hjälpa till när en kund och ett företag inte är överens.',
    defJa='お{客|きゃく}と{会社|かいしゃ}の{意見|いけん}が{合|あ}わないときに{助|たす}けてくれるスウェーデンの{公的|こうてき}{機関|きかん}。',
    examples=[{'sv': 'Hon gick vidare till ARN.', 'ja': '{彼女|かのじょ}は{苦情|くじょう}{処理|しょり}{委員会|いいんかい}に{申|もう}し{立|た}てました。'},
              {'sv': 'Det tar ofta ungefär sex månader att få svar från ARN.', 'ja': 'ARN から{返事|へんじ}をもらうまで、よく{約|やく}6か{月|げつ}かかります。'}],
    explanation={
 'sv': 'ARN är en svensk myndighet som hjälper till när en kund och ett företag inte är överens om en vara eller tjänst. ARN säger vem som har rätt, och de flesta företag följer det ARN säger. Det kostar ingenting att vända sig dit.',
 'ja': '「ARN」は、お{客|きゃく}と{会社|かいしゃ}が{商品|しょうひん}やサービスについて{意見|いけん}が{合|あ}わないときに{助|たす}けてくれるスウェーデンの{公的|こうてき}{機関|きかん}です。どちらが{正|ただ}しいかを{判断|はんだん}し、ほとんどの{会社|かいしゃ}はその{判断|はんだん}に{従|したが}います。{申|もう}し{立|た}ては{無料|むりょう}です。'})
fix('s.handläggare.1', defSv='En person på ett företag eller en myndighet som arbetar med en viss sak.',
    defJa='{会社|かいしゃ}や{役所|やくしょ}で、ある{件|けん}を{担当|たんとう}する{人|ひと}。',
    usageNote={'sv': 'Kundtjänst är den del av företaget som svarar på frågor. En handläggare är en person som arbetar med just din sak. Verbet heter handlägga.',
               'ja': 'kundtjänst は{会社|かいしゃ}の{中|なか}で{質問|しつもん}に{答|こた}える{部分|ぶぶん}です。handläggare は、あなたの{件|けん}を{担当|たんとう}する{一人|ひとり}の{人|ひと}です。{動詞|どうし}は handlägga です。'},
    explanation={'sv': 'En handläggare är en person på ett företag eller en myndighet som arbetar med ens sak och tar beslut om den. Om man har en egen handläggare kan man fråga just den personen.',
                 'ja': '「handläggare」は、{会社|かいしゃ}や{役所|やくしょ}で{自分|じぶん}の{件|けん}を{担当|たんとう}し、それについて{決|き}める{人|ひと}です。{担当者|たんとうしゃ}が{決|き}まっていれば、その{人|ひと}に{直接|ちょくせつ}{聞|き}けます。'})
fix('s.målare.1', defSv='En person som har som jobb att måla väggar och hus.',
    defJa='{壁|かべ}や{家|いえ}を{塗|ぬ}ることを{仕事|しごと}にしている{人|ひと}。')
reading = ('Fel färg i köket', [
 'Sofia har betalat en målare för att måla om hennes kök. När hon kommer hem är väggarna gula, inte vita. Det finns också färg på golvet.',
 'Sofia ringer firman. – Jag vill begära ersättning, säger hon. Målaren har gjort fel. Firman erbjuder henne en rabatt på 500 kronor.',
 '– Det accepterar jag inte, säger Sofia. Det är inte en skälig ersättning. Jag kräver att ni målar om köket och gör golvet rent. Men firman säger nej.',
 'Då ringer Sofia kommunens konsumentvägledare. Han ger henne gratis råd och säger att hon kan gå vidare till ARN. Hon skickar in bilder på köket och papperen från firman.',
 'Hos ARN får hon en handläggare som arbetar med hennes sak. Efter några månader kommer svaret: Sofia har rätt. Firman måste kompensera henne och betala för en ny målare.'],
 [ch('q1', 'detail', 'Vad är fel när Sofia kommer hem?', ['Väggarna har fel färg.', 'Väggarna är inte målade.', 'Köket är trasigt.', 'Målaren är kvar.'],
     'När hon kommer hem är väggarna gula, inte vita.', '{家|いえ}に{帰|かえ}ると、{壁|かべ}が{白|しろ}ではなく{黄色|きいろ}になっていました。'),
  ch('q2', 'usage', 'Sofia säger att 500 kronor inte är en skälig ersättning. Vad menar hon?', ['Det är för lite.', 'Det är för mycket.', 'Det är lagom.', 'Hon vill inte ha något alls.'],
     'Det är inte en skälig ersättning.', '500クローナでは{妥当|だとう}な{補償|ほしょう}ではない、つまり{少|すく}なすぎると{言|い}っています。'),
  tf('q3', 'detail', 'Konsumentvägledaren tar betalt för sina råd.', False,
     'Han ger henne gratis råd och säger att hon kan gå vidare till ARN.', '{消費生活|しょうひせいかつ}{相談員|そうだんいん}のアドバイスは{無料|むりょう}です。'),
  ch('q4', 'detail', 'Vem arbetar med Sofias sak hos ARN?', ['En handläggare', 'Målaren', 'Konsumentvägledaren', 'Firmans chef'],
     'Hos ARN får hon en handläggare som arbetar med hennes sak.', 'ARNでは{担当者|たんとうしゃ}がソフィアの{件|けん}を{扱|あつか}います。'),
  tf('q5', 'inference', 'Sofia ger upp när firman säger nej.', False,
     'Då ringer Sofia kommunens konsumentvägledare.', '{会社|かいしゃ}に{断|ことわ}られても、ソフィアはあきらめずに{相談員|そうだんいん}に{電話|でんわ}します。')])
conv = ('Ni pratar om vad man kan göra när en vara eller ett arbete inte blir som man har betalat för.',
 ['Har du någon gång klagat på en vara eller en tjänst? Vad hände?', 'Vad är en skälig ersättning om en målare gör fel?',
  'Var får man hjälp i Japan när man inte är överens med ett företag?', 'Är det lätt eller svårt för dig att kräva något av ett företag?'])
FS = [
 {'text': 'Många kommuner har kostnadsfri konsumentvägledning för dem som bor i kommunen.', 'source': 'Konsumentverket, Få hjälp från kommunal konsumentvägledning', 'checked': '2026-12-02', 'recheck': 'årligen'},
 {'text': 'ARN prövar tvister mellan konsumenter och företag, och de flesta företag följer ARN:s rekommendationer.', 'source': 'Konsumentverket, Reklamationsrätt; Allmänna reklamationsnämnden (arn.se)', 'checked': '2026-12-02', 'recheck': 'årligen'}]
vd(64, 'nar-malaren-gjorde-fel', 'När målaren gjorde fel', 'ペンキ{屋|や}が{失敗|しっぱい}したとき',
   'Lär dig klaga när ett arbete har blivit fel, säga vad du kräver och berätta var man kan få hjälp om företaget säger nej.',
   '{仕事|しごと}に{不備|ふび}があったときに{苦情|くじょう}を{言|い}い、{何|なに}を{求|もと}めるかを{伝|つた}え、{会社|かいしゃ}に{断|ことわ}られたときにどこで{助|たす}けを{得|え}られるかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['konsument', 'klaga'], factSources=FS)
