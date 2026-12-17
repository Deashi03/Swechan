import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Samma kung, olika bilder', [
 'Historien är inte bara det som hände. Den är också det som historiker skriver om det som hände. Deras historieskrivning bygger på källor, men också på frågor, val och tolkningar. Därför kan samma händelse beskrivas på olika sätt i olika tider.',
 'Ta Karl XII som exempel. Han var kung i början av 1700-talet och förde krig i nästan hela sin regeringstid. På 1800-talet skrev många om honom som en modig hjälte. Den tidens historiesyn handlade mycket om stora män och om nationen. Senare har historiker reviderat den bilden. De har frågat vad krigen kostade för vanliga människor, och vilka andra val kungen hade kunnat göra. En sådan omtolkning betyder inte att de gamla källorna var fel, utan att man ställer nya frågor till dem.',
 'När man läser en källa måste man pröva dess källvärde, alltså hur mycket den kan berätta om hur det verkligen var. En viktig fråga är tidsavståndet. En text som skrevs samma år som en händelse är oftast mer att lita på än en som skrevs hundra år senare. När en berättelse går från person till person kan man förvanska den, så att den inte längre stämmer med det som hände.',
 'Man måste också fråga om källan är tendentiös, alltså om den vill få läsaren att tycka på ett visst sätt. En text som kungens egna officerare skrev efter ett nederlag kan vilja visa att det inte var deras fel.',
 'Ibland ställer historiker kontrafaktiska frågor: vad hade hänt om Karl XII hade gjort fred tidigare? Svaret kan aldrig bli säkert. Men frågan hjälper oss att se vilka beslut som var viktiga, och att det som hände inte var det enda som kunde ha hänt.'],
 [ch('q1', 'detail', 'Vad bygger historieskrivning på, enligt texten?', ['Källor, men också frågor, val och tolkningar', 'Bara på källor', 'Bara på vad kungar har sagt', 'På vad läsarna vill höra'],
     'Deras historieskrivning bygger på källor, men också på frågor, val och tolkningar.', '{歴史叙述|れきしじょじゅつ}は{史料|しりょう}だけでなく、{問|と}い、{選択|せんたく}、{解釈|かいしゃく}にも{基|もと}づいています。'),
  tf('q2', 'inference', 'En omtolkning betyder att de gamla källorna var fel.', False,
     'En sådan omtolkning betyder inte att de gamla källorna var fel, utan att man ställer nya frågor till dem.', '{再解釈|さいかいしゃく}とは{古|ふる}い{史料|しりょう}が{間違|まちが}っていたということではなく、それに{新|あたら}しい{問|と}いを{向|む}けるということです。'),
  ch('q3', 'usage', 'Vad handlar tidsavstånd om när man läser en källa?', ['Hur lång tid det gick mellan händelsen och texten', 'Hur lång texten är', 'Hur gammal läsaren är', 'Hur länge kungen regerade'],
     'En text som skrevs samma år som en händelse är oftast mer att lita på än en som skrevs hundra år senare.', '{出来事|できごと}と{同|おな}じ{年|とし}に{書|か}かれた{文章|ぶんしょう}は、100{年後|ねんご}に{書|か}かれたものより{信頼|しんらい}できることが{多|おお}いです。'),
  ch('q4', 'inference', 'Varför kan en text från kungens officerare vara tendentiös?', ['De kan vilja visa att nederlaget inte var deras fel', 'De kunde inte skriva', 'De skrev den hundra år senare', 'De var inte med i kriget'],
     'En text som kungens egna officerare skrev efter ett nederlag kan vilja visa att det inte var deras fel.', '{王|おう}の{士官|しかん}たちが{敗北|はいぼく}の{後|あと}に{書|か}いた{文章|ぶんしょう}は、{自分|じぶん}たちのせいではなかったと{示|しめ}そうとしているかもしれません。'),
  tf('q5', 'detail', 'Man kan få ett säkert svar på en kontrafaktisk fråga.', False,
     'Svaret kan aldrig bli säkert.', 'その{答|こた}えが{確|たし}かになることは{決|けっ}してありません。')])
conv = ('Ni pratar om hur bilden av historien kan förändras.',
 ['Känner du till en person i historien som man har sett på olika sätt i olika tider?', 'Varför tror du att historiesynen på 1800-talet handlade så mycket om stora män?',
  'Vilken kontrafaktisk fråga om historien skulle du vilja ställa?', 'Hur skriver man om krigen i historieböckerna i Japan?'])
fd(472, 'historiska-tolkningar', 'Historiska tolkningar', '{歴史|れきし}の{解釈|かいしゃく}',
   'Lär dig förklara varför samma händelse kan beskrivas på olika sätt i olika tider. Du kan också använda några viktiga frågor när du prövar hur mycket man kan lita på en källa.',
   '{同|おな}じ{出来事|できごと}が{時代|じだい}によって{違|ちが}う{書|か}き{方|かた}をされる{理由|りゆう}を{説明|せつめい}できるようになります。また、{史料|しりょう}がどれだけ{信頼|しんらい}できるかを{確|たし}かめるための{大切|たいせつ}な{問|と}いを{使|つか}えるようになります。',
   'C1', reading, conv, tags=['historia', 'metod', 'källkritik'])
