import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.kontakt.2', explanation={
 'sv': 'Kontakt betyder här att man hörs eller träffas, till exempel i telefon eller på mejl. Man säger ha kontakt med någon.',
 'ja': 'ここでの「kontakt」は、{電話|でんわ}やメールなどで{連絡|れんらく}を{取|と}り{合|あ}ったり{会|あ}ったりすることです。「ha kontakt med ...（〜と{連絡|れんらく}がある）」と{言|い}います。'})
fix('s.kontakt.1', defSv='Den del som man sätter i väggen när till exempel en lampa ska få el.',
    defJa='たとえば{電気|でんき}スタンドに{電気|でんき}を{通|とお}すときに、{壁|かべ}に{差|さ}し{込|こ}む{部分|ぶぶん}。')
fix('s.familjechatt.1', defSv='En grupp i mobilen där alla i familjen kan skriva till varandra.',
    defJa='{家族|かぞく}みんながお{互|たが}いにメッセージを{送|おく}り{合|あ}える、{携帯電話|けいたいでんわ}のグループ。')
reading = ('Från Umeå till Osaka', [
 'Kenji har bott i Umeå i två år. Han vill hålla kontakten med sin familj i Japan, så han ringer hem till Osaka varje söndag. Familjen har också en familjechatt, där alla uppdaterar varandra om vad som händer.',
 'Med vännen Hiroshi har det varit svårare. Först hördes de varje dag, men sedan blev det mindre och mindre. Nu har de bara kontakt några gånger om året. Kenji är rädd att de ska sluta höras helt.',
 'En kväll bestämmer han sig för att slå en signal. – Hej Hiroshi, det var länge sedan! säger han. De pratar i två timmar och lovar att höras med jämna mellanrum.',
 'Kenjis mormor har ingen mobil, så han skriver brev till henne. Ibland ringer han mamma för att kolla läget och höra hur mormor mår.',
 'Nästa sommar ska Kenji resa till familjen i Osaka. Hiroshi vill gärna ta kontakt med Kenjis vänner i Sverige, och kanske kommer han hit en gång. – Det tar lite tid att hålla kontakten, men det är värt det, säger Kenji.'],
 [ch('q1', 'detail', 'Hur ofta ringer Kenji hem?', ['Varje söndag', 'Varje dag', 'En gång i månaden', 'Bara på födelsedagar'],
     'Han vill hålla kontakten med sin familj i Japan, så han ringer hem till Osaka varje söndag.', '{毎週日曜日|まいしゅうにちようび}に{大阪|おおさか}の{実家|じっか}に{電話|でんわ}します。'),
  ch('q2', 'usage', 'Vad betyder det att Kenji och Hiroshi ”hördes” varje dag?', ['De pratade eller skrev till varandra', 'De bodde i samma hus', 'De lyssnade på musik', 'De gick i samma klass'],
     'Först hördes de varje dag, men sedan blev det mindre och mindre.', 'ここでの「höras」は、{電話|でんわ}で{話|はな}したりメッセージを{送|おく}り{合|あ}ったりすることです。'),
  ch('q3', 'detail', 'Varför skriver Kenji brev till sin mormor?', ['Hon har ingen mobil', 'Hon tycker inte om att prata i telefon', 'Hon bor i Umeå', 'Hon har bett om det'],
     'Kenjis mormor har ingen mobil, så han skriver brev till henne.', 'おばあさんが{携帯電話|けいたいでんわ}を{持|も}っていないからです。'),
  tf('q4', 'detail', 'Kenji och Hiroshi pratade i två timmar.', True,
     'De pratar i två timmar och lovar att höras med jämna mellanrum.', 'ふたりは2{時間|じかん}{話|はな}して、{定期的|ていきてき}に{連絡|れんらく}を{取|と}り{合|あ}うと{約束|やくそく}します。'),
  tf('q5', 'inference', 'Kenji tycker att det är för jobbigt att hålla kontakten.', False,
     '– Det tar lite tid att hålla kontakten, men det är värt det, säger Kenji.', '{時間|じかん}は{少|すこ}しかかるけれど、その{価値|かち}があると{思|おも}っています。')])
conv = ('Ni pratar om hur man håller kontakten med familj och vänner som bor långt bort.',
 ['Hur ofta ringer du hem eller hör av dig till din familj?', 'Har du någon vän som du inte hörs med längre?', 'Vad tycker du om familjechattar?', 'Är det lätt eller svårt för dig att ta kontakt med nya människor?'])
vd(19, 'horas-och-halla-kontakten', 'Höras och hålla kontakten', '{連絡|れんらく}を{取|と}り{合|あ}う',
   'Lär dig prata om hur du håller kontakten med familj och vänner, och säga att ni ska höras igen.',
   '{家族|かぞく}や{友達|ともだち}とどのように{連絡|れんらく}を{取|と}り{合|あ}っているかを{話|はな}し、また{連絡|れんらく}しようと{言|い}えるようになります。',
   'B1', reading, conv, tags=['vänner', 'familj', 'kontakt'])
