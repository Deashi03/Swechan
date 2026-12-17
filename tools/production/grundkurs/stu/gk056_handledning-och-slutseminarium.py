import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.disposition.3', examples=[
 {'sv': 'Hon har en disposition för att få ont i huvudet, precis som sin mamma.', 'ja': '{彼女|かのじょ}は{母親|ははおや}と{同|おな}じように、{頭痛|ずつう}になりやすい{体質|たいしつ}です。'},
 {'sv': 'Läkaren frågade om det fanns en disposition för sjukdomen i familjen.', 'ja': '{医師|いし}は、{家族|かぞく}にその{病気|びょうき}になりやすい{体質|たいしつ}があるかどうかを{尋|たず}ねました。'}])
reading = ('Från utkast till slutseminarium', [
 'Den som skriver ett examensarbete får en handledare. Det är ofta en lektor på institutionen. Handledaren handleder studenten, men gör inte arbetet åt studenten. En bra handledare ställer frågor och ger råd, så att studenten själv hittar svaren.',
 'Studenten har handledning några gånger under terminen. Först gör man en disposition, alltså en plan för vilka delar texten ska ha och i vilken ordning de kommer. Sedan skriver man ett utkast, som handledaren läser och säger något om.',
 'Det finns alltid en deadline, en sista dag när uppsatsen måste vara klar. Innan dess är det bra att korrekturläsa texten noga, eller att be en vän att göra det. Det är lättare att se små fel i någon annans text.',
 'I slutet av kursen har man ett slutseminarium. Där lägger studenterna fram sina uppsatser. Varje uppsats har en opponent, oftast en annan student på kursen. Opponenten har läst uppsatsen noga och ställer frågor om den.',
 'Att opponera är inte att vara elak. Man säger vad som är bra och vad som kan bli bättre, på ett vänligt sätt. Ofta är man själv opponent på någon annans uppsats samma dag.'],
 [ch('q1', 'detail', 'Vad är en disposition?', ['En plan för vilka delar texten ska ha', 'Den första formen av texten', 'Den sista dagen för uppsatsen', 'Ett möte med handledaren'],
     'Först gör man en disposition, alltså en plan för vilka delar texten ska ha och i vilken ordning de kommer.',
     '「disposition（{構成|こうせい}）」は、{文章|ぶんしょう}にどんな{部分|ぶぶん}があり、どんな{順番|じゅんばん}で{並|なら}ぶかの{計画|けいかく}です。'),
  tf('q2', 'detail', 'Handledaren skriver delar av uppsatsen åt studenten.', False,
     'Handledaren handleder studenten, men gör inte arbetet åt studenten.',
     '{指導教員|しどうきょういん}は{指導|しどう}しますが、{学生|がくせい}の{代|か}わりに{書|か}くことはしません。'),
  tf('q3', 'inference', 'Det kan vara klokt att be en vän korrekturläsa sin uppsats.', True,
     'Det är lättare att se små fel i någon annans text.',
     '{他人|たにん}の{文章|ぶんしょう}のほうが{小|ちい}さな{間違|まちが}いに{気|き}づきやすいので、{友達|ともだち}に{頼|たの}むとよいです。'),
  ch('q4', 'usage', 'Vem ställer frågor om en uppsats på slutseminariet?', ['Opponenten', 'Handledaren', 'Tentavakten', 'Prefekten'],
     'Opponenten har läst uppsatsen noga och ställer frågor om den.', '{論文|ろんぶん}について{質問|しつもん}するのは「opponent」です。'),
  ch('q5', 'usage', 'Vilket ord passar? ”Jag har skrivit ett … – texten är inte klar än.”', ['utkast', 'slutseminarium', 'deadline', 'handledning'],
     'Sedan skriver man ett utkast, som handledaren läser och säger något om.', 'まだできあがっていない{文章|ぶんしょう}は「utkast（{下書|したが}き）」です。')])
conv = ('Ni pratar om att skriva en längre text och få hjälp med den.',
 ['Vad gör en bra handledare, tycker du?', 'Brukar du göra en disposition innan du skriver? Varför eller varför inte?',
  'Hur känns det att få frågor om sin egen text inför andra?', 'Vad gör du när en deadline kommer närmare?'])
gk(56, 'handledning-och-slutseminarium', 'Handledning och slutseminarium', '{論文指導|ろんぶんしどう}と{最終|さいしゅう}ゼミ',
   'Lär dig hur arbetet med en uppsats går till, från plan och första text till det seminarium där en annan student ställer frågor om den.',
   '{論文|ろんぶん}がどのように{進|すす}められるかを、{構成|こうせい}や{下書|したが}きから、ほかの{学生|がくせい}が{質問|しつもん}をする{最終|さいしゅう}ゼミまで{学|まな}びます。',
   'B2', reading, conv, tags=['utbildning', 'universitet', 'skrivande'])
