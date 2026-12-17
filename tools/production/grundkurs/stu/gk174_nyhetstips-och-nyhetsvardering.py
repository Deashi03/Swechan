import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.frilansare.1', examples=[
 {'sv': 'Hon arbetar som frilansare och skriver för flera tidningar.', 'ja': '{彼女|かのじょ}はフリーランスとして{働|はたら}き、いくつもの{新聞|しんぶん}に{記事|きじ}を{書|か}いています。'},
 {'sv': 'När någon är sjuk ber tidningen ofta en frilansare om hjälp.', 'ja': '{誰|だれ}かが{病気|びょうき}のとき、{新聞|しんぶん}はよくフリーランスの{記者|きしゃ}に{手伝|てつだ}いを{頼|たの}みます。'}])
fix('s.bevaka.1', explanation={
 'sv': 'När en journalist bevakar något, följer hen det noga och berättar om det. Man kan bevaka ett val, en match eller ett helt ämne som sport eller skola. Bevaka kan också betyda att se till att ingen kommer in, till exempel att polisen bevakar ett hus.',
 'ja': '{記者|きしゃ}が「bevaka」すると{言|い}うのは、ある{出来事|できごと}をよく{追|お}いかけて{伝|つた}えることです。{選挙|せんきょ}、サッカーの{試合|しあい}や、スポーツ、{学校|がっこう}などの{分野|ぶんや}{全体|ぜんたい}を{担当|たんとう}することもあります。「bevaka」には、{誰|だれ}も{入|はい}らないように「{見張|みは}る」という{意味|いみ}もあり、たとえば「{警察|けいさつ}が{家|いえ}を{見張|みは}る」ときにも{使|つか}います。'})
fix('s.research.1', defSv='Arbetet med att ta reda på fakta innan man skriver en text, till exempel en artikel.',
    defJa='{記事|きじ}などの{文章|ぶんしょう}を{書|か}く{前|まえ}に、{事実|じじつ}を{調|しら}べる{仕事|しごと}。',
    examples=[{'sv': 'Reportern gjorde en veckas research innan hon skrev artikeln.', 'ja': 'レポーターは{記事|きじ}を{書|か}く{前|まえ}に{一週間|いっしゅうかん}リサーチをしました。'},
              {'sv': 'Efter mycket research hittade hon den gamla rapporten.', 'ja': 'たくさん{下調|したしら}べをしたあと、{彼女|かのじょ}は{古|ふる}い{報告書|ほうこくしょ}を{見|み}つけました。'}])
fix('s.reportage.1', defSv='En längre text där en journalist berättar om en plats eller om människor, ofta efter att ha varit där själv. Det finns reportage i radio och tv också.',
    defJa='{記者|きしゃ}が{自分|じぶん}で{現地|げんち}に{行|い}き、その{場所|ばしょ}や{人々|ひとびと}について{伝|つた}える{長|なが}めの{記事|きじ}。ラジオやテレビのルポもある。')
fix('s.nyhetsvärdering.1', explanation={
 'sv': 'Varje dag händer det mycket mer än vad som kan stå i en tidning. Nyhetsvärdering är när redaktionen väljer: vad ska med, vad ska stå först och vad blir bara en notis? Man tänker till exempel på om det är nytt, om det har hänt nära läsarna, om det gäller många människor och om det är ovanligt.',
 'ja': '{毎日|まいにち}、{新聞|しんぶん}に{載|の}せられるよりずっと{多|おお}くのことが{起|お}きています。「nyhetsvärdering」は、{編集部|へんしゅうぶ}が{何|なに}を{載|の}せるか、{何|なに}を{最初|さいしょ}にするか、{何|なに}を{小|ちい}さな{記事|きじ}にするかを{選|えら}ぶことです。たとえば、{新|あたら}しいか、{読者|どくしゃ}の{近|ちか}くで{起|お}きたか、{多|おお}くの{人|ひと}に{関係|かんけい}があるか、めずらしいか、などを{考|かんが}えます。'})
reading = ('Från tips till nyhet', [
 'Varje morgon har redaktionen på en lokaltidning redaktionsmöte. Där bestämmer man vad tidningen ska skriva om. Det kallas nyhetsvärdering. Man frågar sig: Är det nytt? Har det hänt nära läsarna? Gäller det många människor? Ju fler ja, desto högre nyhetsvärde.',
 'I dag är Ida med på mötet för första gången. Hon är praktikant och går andra året på en utbildning för journalister. Hon får följa med Nils, som bevakar skolor och barn i kommunen.',
 'Nils har fått ett nyhetstips från en förälder. En skola ska kanske stängas, men ingen har berättat det för föräldrarna. Innan Nils skriver något gör han research. Han läser papper från kommunen och ringer till skolans rektor.',
 'Tipset visar sig vara sant. Men det finns mer att ta reda på: Varför vill kommunen stänga skolan? Vem bestämde det? Det blir grävande journalistik, och arbetet tar flera veckor.',
 'Samtidigt vill tidningen ha ett reportage om livet på skolan. Det skriver Sara, en frilansare som ofta säljer texter till tidningen. Hon är på skolan en hel dag och pratar med elever och lärare.'],
 [ch('q1', 'usage', 'Vad kallas det när redaktionen bestämmer vad tidningen ska skriva om?', ['Nyhetsvärdering', 'Research', 'Reportage', 'Nyhetstips'],
     'Det kallas nyhetsvärdering.', '{新聞|しんぶん}が{何|なに}について{書|か}くかを{決|き}めることを、ニュース{価値|かち}の{判断|はんだん}と{言|い}います。'),
  tf('q2', 'detail', 'Ida arbetar som frilansare på tidningen.', False,
     'Hon är praktikant och går andra året på en utbildning för journalister.', 'イダはフリーランスではなく、ジャーナリスト{養成|ようせい}コースの{二年生|にねんせい}で、{実習生|じっしゅうせい}です。'),
  ch('q3', 'detail', 'Vad gör Nils innan han skriver något?', ['Han gör research', 'Han skriver rubriken', 'Han går hem', 'Han ringer till polisen'],
     'Innan Nils skriver något gör han research.', 'ニルスは{記事|きじ}を{書|か}く{前|まえ}に{下調|したしら}べをします。'),
  tf('q4', 'inference', 'Grävande journalistik går snabbt.', False,
     'Det blir grävande journalistik, och arbetet tar flera veckor.', '{調査報道|ちょうさほうどう}になり、{仕事|しごと}には{何週間|なんしゅうかん}もかかります。'),
  ch('q5', 'usage', 'Vad gör Sara för att skriva sitt reportage?', ['Hon är på skolan en hel dag', 'Hon läser papper från kommunen', 'Hon ringer till rektorn', 'Hon skriver texten hemma'],
     'Hon är på skolan en hel dag och pratar med elever och lärare.', 'サラは{一日中|いちにちじゅう}{学校|がっこう}にいて、{生徒|せいと}や{先生|せんせい}と{話|はな}します。')])
conv = ('Ni pratar om hur en redaktion väljer och tar fram nyheter.',
 ['Vilka nyheter tycker du har högt nyhetsvärde? Ge ett exempel.', 'Skulle du vilja arbeta som frilansare? Varför eller varför inte?',
  'Varför är grävande journalistik viktig för ett samhälle?', 'Har du läst ett reportage som du kommer ihåg? Vad handlade det om?'])
gk(174, 'nyhetstips-och-nyhetsvardering', 'Nyhetstips och nyhetsvärdering', 'ニュースのたれこみとニュース{価値|かち}の{判断|はんだん}',
   'Lär dig hur en redaktion väljer vad som blir en nyhet, och hur journalister arbetar från ett tips till en färdig text.',
   '{編集部|へんしゅうぶ}が{何|なに}をニュースにするかをどう{選|えら}ぶのか、そして{記者|きしゃ}が{情報提供|じょうほうていきょう}から{完成|かんせい}した{記事|きじ}までどう{働|はたら}くのかを{学|まな}びます。',
   'B2', reading, conv, tags=['medier', 'nyheter', 'journalistik'])
