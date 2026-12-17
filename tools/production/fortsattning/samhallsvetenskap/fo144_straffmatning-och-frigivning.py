import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
reading = ('Från dom till anstalt', [
 'När domstolen har kommit fram till att någon är skyldig ska den välja en påföljd. Påföljd är ett större ord än straff. Böter och fängelse är straff, men det finns också andra påföljder.',
 'Först tittar domstolen på straffskalan, alltså det lägsta och det högsta straff som lagen säger att brottet kan ge. Domstolen måste hålla sig inom straffskalan.',
 'Sedan börjar straffmätningen. Domstolen bedömer straffvärdet, alltså hur allvarligt just det här brottet var. Om brottet var noga planerat, eller om det drabbade ett barn, är det en försvårande omständighet. Då blir straffvärdet högre och straffet hårdare.',
 'Den som döms till fängelse avtjänar straffet på en anstalt. Det är Kriminalvården, en statlig myndighet, som har hand om alla anstalter i Sverige. Ett viktigt mål är att fångarna inte ska begå nya brott när de kommer ut. Därför kan de arbeta eller studera under tiden på anstalten. En fånge kan också få permission, alltså lämna anstalten en kort tid för att träffa sin familj.',
 'Kriminalvården friger de flesta fångar innan hela straffet är slut. Det kallas villkorlig frigivning. Efter det finns en tid då man måste sköta sig. Den som begår nya brott under den tiden kan få gå tillbaka till fängelset.'],
 [ch('q1', 'detail', 'Vad måste domstolen hålla sig inom?', ['Straffskalan', 'Straffvärdet', 'Permissionen', 'Anstalten'],
     'Domstolen måste hålla sig inom straffskalan.', '{裁判所|さいばんしょ}は{法定刑|ほうていけい}の{範囲|はんい}の{中|なか}で{刑|けい}を{決|き}めなければなりません。'),
  tf('q2', 'usage', 'Alla påföljder är straff.', False,
     'Böter och fängelse är straff, men det finns också andra påföljder.', '{罰金|ばっきん}と{拘禁刑|こうきんけい}は{刑罰|けいばつ}ですが、それ{以外|いがい}の{刑事制裁|けいじせいさい}もあります。'),
  ch('q3', 'inference', 'Vad händer om brottet var noga planerat?', ['Straffet blir hårdare', 'Straffet blir mildare', 'Personen får permission', 'Personen friges direkt'],
     'Då blir straffvärdet högre och straffet hårdare.', '{計画的|けいかくてき}な{犯罪|はんざい}は{加重事由|かじゅうじゆう}なので、{刑|けい}が{重|おも}くなります。'),
  tf('q4', 'detail', 'Kriminalvården har hand om alla anstalter i Sverige.', True,
     'Det är Kriminalvården, en statlig myndighet, som har hand om alla anstalter i Sverige.', '{矯正局|きょうせいきょく}がスウェーデンのすべての{刑事施設|けいじしせつ}を{管理|かんり}しています。'),
  ch('q5', 'inference', 'Varför får fångarna arbeta eller studera på anstalten?', ['De ska inte begå nya brott när de kommer ut', 'De ska få permission', 'Straffvärdet ska bli lägre', 'De ska ge pengar till staten'],
     'Ett viktigt mål är att fångarna inte ska begå nya brott när de kommer ut.', '{出所後|しゅっしょご}に{新|あたら}しい{犯罪|はんざい}をしないことが{大切|たいせつ}な{目標|もくひょう}だからです。')])
conv = ('Ni diskuterar vad som är ett rättvist straff och vad som händer efter fängelset.',
 ['Vad tycker du ska räknas som en försvårande omständighet?', 'Är det rätt att de flesta fångar friges innan hela straffet är slut?',
  'Vad behöver en person som kommer ut från fängelset för att inte begå nya brott?', 'Hur ser fängelserna ut i ditt land?'])
fo(144, 'straffmatning-och-frigivning', 'Straffmätning och frigivning', '{量刑|りょうけい}と{釈放|しゃくほう}',
   'Lär dig förklara hur domstolen bestämmer ett straff och vad som händer under och efter tiden i fängelse.',
   '{裁判所|さいばんしょ}がどう{刑|けい}を{決|き}めるか、また{刑務所|けいむしょ}にいる{間|あいだ}と{出|で}た{後|あと}に{何|なに}が{起|お}きるかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['juridik', 'brott'])
