import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.tolerans.2', examples=[{'sv': 'Man kan få tolerans mot vissa mediciner, så att de inte hjälper lika bra.',
 'ja': 'ある{種|しゅ}の{薬|くすり}には{耐性|たいせい}がつき、{効|き}きにくくなることがあります。'}])
fix('s.tolerans.3', defSv='Hur mycket ett mått får skilja sig från det mått som står på ritningen.')
fix('s.salong.2', defSv='Den del av en teater eller biograf där de som tittar sitter.')
fix('s.salong.4', defSv='En lokal där man får hjälp med håret eller utseendet.',
 defJa='{髪|かみ}や{見|み}た{目|め}の{手入|てい}れをしてもらう{店|みせ}。')
fix('s.självständighet.2', explanation={
 'sv': 'Självständighet betyder här att ett land är fritt och styr sig självt. Ett land kan bli fritt från ett annat land, till exempel när Norge blev fritt från Sverige 1905.',
 'ja': 'ここでの「självständighet」は、{国|くに}が{自由|じゆう}で、{自分|じぶん}たちで{治|おさ}めていることです。1905{年|ねん}にノルウェーがスウェーデンから{独立|どくりつ}したように、ある{国|くに}がほかの{国|くに}から{独立|どくりつ}することがあります。'})

reading = ('Våga tänka själv!', [
 'På 1700-talet började många människor i Europa tänka på ett nytt sätt. Den tiden kallas upplysningen. Filosofer och andra tänkare menade att människan ska använda sitt förnuft. Man ska inte bara tro på det som kyrkan och kungen säger.',
 'Tänkarna ville att vidskepelse och fördomar skulle ersättas med kunskap. Filosofen Kant skrev: ”Våga använda ditt eget förnuft!” En upplyst människa tänker själv och tror inte på allt hon hör.',
 'I Frankrike skrev Voltaire om tolerans och yttrandefrihet. Han kritiserade kyrkan, och flera av hans böcker stoppades av censuren. Montesquieu skrev om att makten ska vara delad, så att ingen kan bestämma allt. Rousseau skrev om samhällskontraktet och menade att makten kommer från folket.',
 'Diderot och hans vänner gav ut ett stort uppslagsverk med kunskap om allt från vetenskap till hantverk. Idéerna spreds också i salonger i Paris, där kvinnor tog emot filosofer och författare. I kaffehusen i städerna läste man tidningar och diskuterade politik.',
 'Kungar och präster blev inte glada över de nya idéerna. Men tanken på ett upplyst samhälle levde vidare. I Nordamerika ville nybyggarna inte längre lyda sitt moderland Storbritannien, och år 1776 förklarade de sin självständighet. År 1789 började stora förändringar också i Frankrike. I Sverige fick vi en lag om tryckfrihet redan 1766.',
 ], [
 ch('q1', 'detail', 'Vad menade upplysningens tänkare att människan ska använda?', ['Sitt förnuft', 'Sin tro på kungen', 'Gamla sanningar', 'Vidskepelse'],
    'Filosofer och andra tänkare menade att människan ska använda sitt förnuft.',
    '{啓蒙|けいもう}{思想家|しそうか}たちは、{人間|にんげん}は{理性|りせい}を{使|つか}うべきだと{考|かんが}えました。'),
 ch('q2', 'inference', 'Varför stoppades flera av Voltaires böcker?', ['Han kritiserade kyrkan', 'De var för långa', 'Han skrev om kaffehus', 'Han bodde i Sverige'],
    'Han kritiserade kyrkan, och flera av hans böcker stoppades av censuren.',
    'ヴォルテールは{教会|きょうかい}を{批判|ひはん}したので、{本|ほん}が{検閲|けんえつ}で{止|と}められました。'),
 ch('q3', 'detail', 'Var spreds upplysningens idéer, enligt texten?', ['I salonger och kaffehus', 'Bara i kyrkan', 'Hos kungen', 'I skolor för barn'],
    'Idéerna spreds också i salonger i Paris, där kvinnor tog emot filosofer och författare.',
    '{考|かんが}えはパリのサロンやコーヒーハウスで{広|ひろ}まりました。'),
 tf('q4', 'usage', 'En upplyst människa tror på allt hon hör.', False,
    'En upplyst människa tänker själv och tror inte på allt hon hör.',
    '{啓蒙|けいもう}された{人|ひと}は{自分|じぶん}で{考|かんが}え、{聞|き}いたことを{何|なん}でも{信|しん}じたりしません。'),
 tf('q5', 'detail', 'Nybyggarna i Nordamerika förklarade sin självständighet år 1776.', True,
    'I Nordamerika ville nybyggarna inte längre lyda sitt moderland Storbritannien, och år 1776 förklarade de sin självständighet.',
    '{北|きた}アメリカの{入植者|にゅうしょくしゃ}たちは、1776{年|ねん}に{独立|どくりつ}を{宣言|せんげん}しました。'),
 ])
conv = ('Ni pratar om upplysningens idéer och om att tänka själv.',
 ['Vilka idéer från upplysningen är viktiga i dag?', 'Finns det någon vidskepelse i ditt land?',
  'Är det alltid bra att ifrågasätta det man får höra?', 'Var diskuterar man politik och nya idéer i dag?'])
fo(274, 'upplysningen', 'Upplysningen', '{啓蒙|けいもう}{時代|じだい}',
   'Lär dig berätta om upplysningens tänkare och hur deras idéer spreds.',
   '{啓蒙|けいもう}{思想家|しそうか}たちと、その{考|かんが}えがどのように{広|ひろ}まったかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'upplysningen'],
   factSources=[
    ('Upplysningen var en idéströmning i Europa under 1700-talet som betonade förnuftet, kritik av auktoriteter och tolerans.', 'Nationalencyklopedin, uppslagsordet upplysningen', 'aldrig'),
    ('Kant skrev 1784 att människan ska ha mod att använda sitt eget förstånd (Sapere aude!).', 'Immanuel Kant, Beantwortung der Frage: Was ist Aufklärung?, Berlinische Monatsschrift 1784', 'aldrig'),
    ('Voltaires Lettres philosophiques förbjöds och brändes i Paris 1734. Montesquieu skrev om maktdelning i De l’esprit des lois (1748), och Rousseau gav ut Du contrat social (1762). Encyclopédie gavs ut 1751–1772 under ledning av Diderot och d’Alembert.', 'Nationalencyklopedin, uppslagsorden Voltaire, Montesquieu, Rousseau och Encyclopédie', 'aldrig'),
    ('De tretton kolonierna i Nordamerika förklarade sig självständiga från Storbritannien den 4 juli 1776. Franska revolutionen började 1789. Sveriges första tryckfrihetsförordning antogs 1766.', 'Nationalencyklopedin, uppslagsorden amerikanska frihetskriget, franska revolutionen och tryckfrihetsförordning', 'aldrig')])
