import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.genterapi.1', defSv='En behandling där man ändrar eller lägger till gener i en patients celler, så att patienten blir frisk eller mår bättre.',
 defJa='{患者|かんじゃ}の{病気|びょうき}が{治|なお}ったり{軽|かる}くなったりするように、{細胞|さいぼう}の{遺伝子|いでんし}を{変|か}えたり{加|くわ}えたりする{治療|ちりょう}。')
fix('s.släktforskning.1', examples=[
 {'sv': 'Släktforskning är ett populärt intresse i Sverige.', 'ja': '{家系|かけい}の{調査|ちょうさ}はスウェーデンで{人気|にんき}の{趣味|しゅみ}です。'},
 {'sv': 'Hon har hållit på med släktforskning i tjugo år.', 'ja': '{彼女|かのじょ}は20{年|ねん}{前|まえ}から{家系|かけい}を{調|しら}べています。'}],
 explanation={'sv': 'Släktforskning betyder att man letar efter information om sina förfäder, till exempel i gamla kyrkböcker, arkiv och på nätet. Det är ett mycket populärt intresse i Sverige, eftersom kyrkan har skrivit ner födslar, giftermål och dödsfall i flera hundra år. Många gör också dna-test för att hitta släktingar.',
  'ja': '「släktforskning」は、{古|ふる}い{教会記録|きょうかいきろく}・{公文書館|こうぶんしょかん}・インターネットなどで、{自分|じぶん}の{祖先|そせん}について{調|しら}べることです。{教会|きょうかい}が{何百年|なんびゃくねん}も{出生|しゅっしょう}・{結婚|けっこん}・{死亡|しぼう}を{記録|きろく}してきたので、スウェーデンではとても{人気|にんき}のある{趣味|しゅみ}です。{親戚|しんせき}を{見|み}つけるためにDNA{検査|けんさ}をする{人|ひと}も{多|おお}くいます。'})
reading = ('Vad DNA kan berätta', [
 'DNA finns i nästan alla celler i kroppen, och det är olika för varje människa, utom för enäggstvillingar. I dag kan forskare kartlägga en människas hela DNA på några dagar. Det har gett nya möjligheter i vården, hos polisen och för vanliga människor.',
 'Många skickar i dag ett DNA-test med posten. Man lämnar lite saliv i ett rör, och några veckor senare får man veta om man har släktingar i andra länder. Släktforskning har länge varit populär i Sverige, eftersom kyrkan har skrivit ner födslar och dödsfall i flera hundra år. Nu kan DNA hjälpa till där de gamla böckerna tar slut.',
 'Ett faderskapstest är ett DNA-test som visar om en man är pappa till ett barn. Barnet har fått hälften av sitt DNA från sin pappa, så många delar måste stämma. Polisen använder samma teknik. Ett dna-spår, till exempel ett hårstrå eller lite blod på en brottsplats, kan jämföras med DNA från en misstänkt person.',
 'I vården används DNA på nya sätt. Vid genterapi får en patient en fungerande kopia av en gen som inte fungerar. Behandlingarna är nya och dyra, men de har hjälpt till exempel barn med vissa ärftliga sjukdomar.',
 'Forskare kan också klona djur, alltså göra en kopia med exakt samma gener. År 1996 klonade forskare ett får, Dolly, från en vuxen cell. Genom att jämföra DNA kan man dessutom följa evolutionen bakåt i tiden. Det visar till exempel att majs kommer från ett vilt gräs i Mexiko, som människor odlade och förändrade under tusentals år.'],
 [ch('q1', 'detail', 'Hur gör man ett DNA-test hemma, enligt texten?', ['Man lämnar lite saliv i ett rör', 'Man tar ett blodprov på sjukhuset', 'Man skickar ett hårstrå till polisen', 'Man skriver till kyrkan'],
     'Man lämnar lite saliv i ett rör, och några veckor senare får man veta om man har släktingar i andra länder.', '{少|すこ}しの{唾液|だえき}を{管|くだ}に{入|い}れて{送|おく}ります。'),
  ch('q2', 'usage', 'Vad kan ett dna-spår vara?', ['Ett hårstrå eller lite blod', 'En gammal kyrkbok', 'Ett foto av en person', 'En karta över en plats'],
     'Ett dna-spår, till exempel ett hårstrå eller lite blod på en brottsplats, kan jämföras med DNA från en misstänkt person.', '{髪|かみ}の{毛|け}や{少|すこ}しの{血|ち}などが、DNAの{痕跡|こんせき}になります。'),
  tf('q3', 'inference', 'Ett barn och dess pappa har mycket DNA som är likadant.', True,
     'Barnet har fått hälften av sitt DNA från sin pappa, så många delar måste stämma.', '{子|こ}どもはDNAの{半分|はんぶん}を{父親|ちちおや}から{受|う}け{継|つ}いでいます。'),
  tf('q4', 'detail', 'Genterapi är en gammal och billig behandling.', False,
     'Behandlingarna är nya och dyra, men de har hjälpt till exempel barn med vissa ärftliga sjukdomar.', '{遺伝子治療|いでんしちりょう}は{新|あたら}しく、{費用|ひよう}も{高|たか}い{治療|ちりょう}です。'),
  ch('q5', 'detail', 'Var kommer majs ifrån, enligt texten?', ['Från ett vilt gräs i Mexiko', 'Från ett träd i Afrika', 'Från en blomma i Sverige', 'Från ett gräs i Japan'],
     'Det visar till exempel att majs kommer från ett vilt gräs i Mexiko, som människor odlade och förändrade under tusentals år.', 'とうもろこしは、メキシコの{野生|やせい}の{草|くさ}から{来|き}ています。')])
conv = ('Ni pratar om DNA, släkt och vad tekniken får användas till.',
 ['Skulle du vilja göra ett DNA-test för att hitta släktingar? Varför?', 'Är släktforskning populärt i Japan?',
  'Vad tycker du om att polisen sparar DNA från brottsplatser?', 'Ska man få klona djur, tycker du?'])
fo(244, 'vad-dna-kan-beratta', 'Vad DNA kan berätta', 'DNAからわかること',
   'Lär dig förklara hur DNA används i vården, av polisen och i släktforskning, och vad man kan lära sig om evolutionen.',
   'DNAが{医療|いりょう}、{警察|けいさつ}、{家系|かけい}の{調査|ちょうさ}でどのように{使|つか}われるか、そして{進化|しんか}について{何|なに}がわかるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'biologi', 'genetik'],
   factSources=[('År 1996 klonade forskare ett får, Dolly, från en vuxen cell.', 'Roslin Institute, University of Edinburgh', 'aldrig')])
