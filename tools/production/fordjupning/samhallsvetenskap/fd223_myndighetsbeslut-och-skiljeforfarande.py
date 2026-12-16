import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.rättshjälp.1', examples=[
 {'sv': 'Han fick rättshjälp i tvisten om barnen.', 'ja': '{彼|かれ}は{子|こ}どもをめぐる{争|あらそ}いで{法律扶助|ほうりつふじょ}を{受|う}けました。'},
 {'sv': 'Hon ansökte om rättshjälp eftersom hon inte hade någon försäkring.', 'ja': '{彼女|かのじょ}は{保険|ほけん}に{入|はい}っていなかったので、{法律扶助|ほうりつふじょ}を{申請|しんせい}しました。'}])
reading = ('Vem bestämmer?', [
 'Det är inte bara domstolar som fattar beslut som är viktiga för människor. Ofta är det en förvaltningsmyndighet, till exempel en kommun, Försäkringskassan eller Skatteverket. När en myndighet med stöd av lag bestämmer något som en person måste följa, kallas det myndighetsutövning. Exempel är när kommunen ger bygglov eller när Skatteverket bestämmer hur mycket skatt man ska betala.',
 'Hur myndigheterna ska arbeta står i förvaltningslagen. Där står till exempel att myndigheterna ska hjälpa människor, svara snabbt och använda ett enkelt språk. När en ansökan kommer in får en handläggare ansvar för ärendet. Hon eller han ska handlägga det från början till slut: läsa ansökan, ta reda på det som behövs och förbereda ett beslut.',
 'Under handläggningen samlar myndigheten ett beslutsunderlag, till exempel läkarintyg och andra papper. Innan myndigheten fattar ett beslut som går en person emot, ska personen oftast få se underlaget och säga vad hen tycker. Svaret kan bli bifall, alltså ja, eller avslag. Ett beslut ska vara motiverat, och det ska stå hur man kan överklaga.',
 'Tvister mellan privatpersoner eller företag prövas däremot i allmän domstol. Den som har låg inkomst och ingen försäkring som betalar kan få rättshjälp. Då betalar staten en del av kostnaden för ett ombud.',
 'Men alla tvister går inte till domstol. Mellan företag, särskilt i internationella avtal, står det ofta att tvister ska lösas genom skiljeförfarande. Då väljer parterna själva en eller flera personer som får bestämma. Det är inte öppet för allmänheten och går ofta snabbare, men det kan bli dyrt. Beslutet kallas skiljedom, och den gäller lika mycket som en dom från en domstol.'],
 [ch('q1', 'detail', 'Vad står det i förvaltningslagen, enligt texten?', ['Att myndigheterna ska svara snabbt och använda ett enkelt språk', 'Att alla tvister ska lösas genom skiljeförfarande', 'Att man alltid får rättshjälp', 'Att domstolar är förvaltningsmyndigheter'],
     'Där står till exempel att myndigheterna ska hjälpa människor, svara snabbt och använda ett enkelt språk.', '{役所|やくしょ}は{人|ひと}を{助|たす}け、{早|はや}く{答|こた}え、わかりやすい{言葉|ことば}を{使|つか}わなければならないと{書|か}かれています。'),
  tf('q2', 'detail', 'Ett skiljeförfarande är öppet för allmänheten.', False,
     'Det är inte öppet för allmänheten och går ofta snabbare, men det kan bli dyrt.', '{仲裁|ちゅうさい}は{一般|いっぱん}に{公開|こうかい}されません。'),
  ch('q3', 'usage', 'Kommunen säger ja till Omars ansökan. Vad får han?', ['Bifall', 'Avslag', 'En skiljedom', 'Rättshjälp'],
     'Svaret kan bli bifall, alltså ja, eller avslag.', '{申請|しんせい}が{認|みと}められることを「bifall」と{言|い}います。'),
  tf('q4', 'inference', 'En person kan ofta få kommentera beslutsunderlaget innan myndigheten säger nej.', True,
     'Innan myndigheten fattar ett beslut som går en person emot, ska personen oftast få se underlaget och säga vad hen tycker.', '{不利|ふり}な{決定|けってい}の{前|まえ}に、ふつうは{資料|しりょう}を{見|み}て{意見|いけん}を{言|い}うことができます。'),
  ch('q5', 'inference', 'Vem kan troligen få rättshjälp?', ['En person med låg lön och utan försäkring', 'Ett stort företag', 'En handläggare på kommunen', 'Den som har en rättsskyddsförsäkring som betalar'],
     'Den som har låg inkomst och ingen försäkring som betalar kan få rättshjälp.', '{収入|しゅうにゅう}が{少|すく}なく、{払|はら}ってくれる{保険|ほけん}がない{人|ひと}は、{法律扶助|ほうりつふじょ}を{受|う}けられます。')])
conv = ('Ni pratar om kontakter med myndigheter.',
 ['Har du ansökt om något hos en myndighet? Hur lång var handläggningen?', 'Är det viktigt att myndigheter förklarar sina beslut? Varför?',
  'Varför tror du att företag ofta väljer skiljeförfarande i stället för domstol?', 'Hur upplever du kontakten med myndigheter i Japan och i Sverige?'])
fd(223, 'myndighetsbeslut-och-skiljeforfarande', 'Myndighetsbeslut och skiljeförfarande', '{行政|ぎょうせい}の{決定|けってい}と{仲裁|ちゅうさい}',
   'Lär dig förstå hur en svensk myndighet arbetar med ett ärende fram till beslutet och vilka andra vägar det finns för att lösa en tvist.',
   'スウェーデンの{役所|やくしょ}が{決定|けってい}までどのように{案件|あんけん}を{扱|あつか}うか、そして{紛争|ふんそう}を{解決|かいけつ}するほかの{方法|ほうほう}にどんなものがあるかを{理解|りかい}できるようになります。',
   'C1', reading, conv, tags=['samhälle', 'juridik'])
