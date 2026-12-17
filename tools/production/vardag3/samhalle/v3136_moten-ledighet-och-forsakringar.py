import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Måndagsmötet', [
 'Erik arbetar som lärare på högstadiet. Han ingår i ett arbetslag med fem andra lärare. Arbetslaget har veckomöte varje måndag i det lilla mötesrummet. I dag saknas en kollega. Hennes son har feber, så hon vabbar.',
 'Förra veckan var det arbetsplatsträff, och rektorn Karin kallade till möte. Hon skickade dagordningen några dagar innan. På mötet var Karin ordförande, och Erik var sekreterare. Han antecknade allt och skrev sedan protokollet.',
 'Karin började med att berätta att alla anställda har en livförsäkring och en olycksfallsförsäkring genom jobbet. Sedan tog hon upp en fråga om personalen: Anders ska snart vara hemma med sin dotter. Under hans föräldraledighet måste någon annan ta hans lektioner.',
 'Till sist fick Erik lägga fram ett förslag: lärarna i arbetslaget skulle samarbeta mer och planera lektioner tillsammans. De beslutade att prova förslaget under fyra veckor. – Vi följer upp det på nästa arbetsplatsträff, sa Karin. Fram till dess ska arbetslaget ha en kort avstämning varje fredag.',
 'Efter mötet skickade Erik protokollet till alla. Han tycker om möten när de är korta och när man fattar beslut. – Det värsta är möten där vi bara pratar och pratar, säger han och skrattar.'],
 [ch('q1', 'detail', 'Vem var sekreterare på arbetsplatsträffen?', ['Erik', 'Karin', 'Anders', 'Ingen'],
     'På mötet var Karin ordförande, och Erik var sekreterare.', 'エリックが{書記|しょき}でした。'),
  ch('q2', 'inference', 'Varför saknas en kollega på veckomötet?', ['Hon är hemma med sin sjuka son.', 'Hon är föräldraledig.', 'Hon har semester.', 'Hon är på ett annat möte.'],
     'Hennes son har feber, så hon vabbar.', '{息子|むすこ}が{熱|ねつ}を{出|だ}したので、{看病|かんびょう}のために{仕事|しごと}を{休|やす}んでいます。'),
  ch('q3', 'usage', 'Vad betyder det att de ska följa upp förslaget?', ['De ska senare kontrollera hur det har gått.', 'De ska glömma förslaget.', 'De ska skriva ett nytt förslag.', 'De ska fråga eleverna.'],
     '– Vi följer upp det på nästa arbetsplatsträff, sa Karin.', '{後|あと}でうまくいったかどうかを{確|たし}かめるという{意味|いみ}です。'),
  tf('q4', 'detail', 'Arbetslaget har veckomöte på fredagar.', False,
     'Arbetslaget har veckomöte varje måndag i det lilla mötesrummet.', '{週例会議|しゅうれいかいぎ}は{毎週月曜日|まいしゅうげつようび}です。'),
  tf('q5', 'inference', 'Anders ska vara borta från jobbet en tid.', True,
     'Under hans föräldraledighet måste någon annan ta hans lektioner.', 'アンデシュは{育休|いくきゅう}を{取|と}るので、ほかの{人|ひと}が{授業|じゅぎょう}を{代|か}わりにします。')])
conv = ('Ni pratar om möten och om att vara borta från jobbet.',
 ['Vad gör ett möte bra eller dåligt?', 'Har du varit ordförande eller sekreterare på ett möte?',
  'Hur fungerar föräldraledighet i ditt land?', 'Vad gör man i ditt land när ett barn är sjukt och föräldrarna jobbar?'])
v3(136, 'moten-ledighet-och-forsakringar', 'Möten, ledighet och försäkringar', '{会議|かいぎ}、{休暇|きゅうか}、{保険|ほけん}',
   'Här lär du dig att delta i möten på jobbet och prata om vad som gäller när någon är ledig med barn eller behöver försäkringar genom jobbet.',
   '{職場|しょくば}の{会議|かいぎ}に{参加|さんか}し、{子|こ}どものために{休|やす}むときのことや、{職場|しょくば}を{通|つう}じた{保険|ほけん}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'arbete', 'möten'])
