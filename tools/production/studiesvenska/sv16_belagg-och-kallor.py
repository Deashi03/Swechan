import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import add_sense, set_label, set_sense
TAGS[:]=['universitet','argumentation','källor']

E=[
v('framgå','4 framgår framgick framgått framgå','B2',
  s('（〜から）{明|あき}らかになる、わかる','Bli tydligt för den som läser eller lyssnar, utan att det sägs rakt ut.','はっきり{言|い}われていなくても、{読|よ}んだり{聞|き}いたりする{人|ひと}にわかる。',
    'Av tabellen framgår det att fler kvinnor än män läser vid universitetet.','{表|ひょう}から、{大学|だいがく}で{学|まな}ぶ{人|ひと}は{男性|だんせい}より{女性|じょせい}のほうが{多|おお}いことがわかります。',
    coll=['det framgår av … att …','framgå tydligt','som framgår av texten'],
    ex2=('Som framgick av hennes mejl var hon inte nöjd.','{彼女|かのじょ}のメールからわかったように、{彼女|かのじょ}は{満足|まんぞく}していませんでした。'),
    expl=('Det som framgår av en text, en tabell eller ett samtal kan man förstå när man läser eller lyssnar, även om ingen säger det rakt ut. Man säger nästan alltid det framgår av … att … eller som framgår av …. Ordet är vanligt i rapporter och i akademiska texter; i vardagen säger man oftare att man ser eller förstår något.',
          '{文章|ぶんしょう}や{表|ひょう}、{会話|かいわ}から「framgå」することは、だれもはっきり{言|い}っていなくても、{読|よ}んだり{聞|き}いたりすればわかることです。ほとんどいつも「det framgår av … att …（〜から…ということがわかる）」や「som framgår av …（〜からわかるように）」の{形|かたち}で{使|つか}います。レポートや{学術的|がくじゅつてき}な{文章|ぶんしょう}によく{出|で}てきます。ふだんは「se（{見|み}る）」や「förstå（わかる）」と{言|い}うことが{多|おお}いです。'),
    note=('Subjektet är det man förstår, inte personen: det framgår av texten, inte jag framgår.','{主語|しゅご}はわかる{内容|ないよう}で、{人|ひと}ではありません。「det framgår av texten」とは{言|い}いますが、「jag framgår」とは{言|い}いません。')),
  inv='SO'),
]
order=['s.källa.1','s.författare.1','s.tillförlitlig.1','s.belägg.1','s.referens.2','s.hänvisa.2','s.citat.1','s.citera.1','s.ange.1','framgå']
passive=set()
words=[(k if k.startswith('s.') else 's.'+k.replace(' ','-')+'.1')+('*' if k in passive else '') for k in order]
reading=('Var kommer siffran ifrån?',[
 'Kenji lämnar in sin text om sömn och mobiler. Två dagar senare får han ett mejl från Karin. Hon tycker att texten är intressant, men hon har en viktig fråga: ”Du skriver att unga sover sju timmar per natt. Vilken källa har du för det?”',
 'Kenji har hittat siffran på en sida på nätet. Han vet inte vem författaren är. ”En sida utan namn är ingen tillförlitlig källa”, skriver Karin. ”Du måste ha belägg för det du skriver. Använd hellre en rapport från en myndighet eller en artikel av en forskare.”',
 'Sara hjälper Kenji i biblioteket. De hittar en rapport från en svensk myndighet. Av en tabell på sidan 12 framgår det hur länge barn och unga sover. – Nu måste du hänvisa till rapporten i din text, säger Sara.',
 'Kenji skriver om texten. Han citerar en mening ur rapporten och sätter citatet inom citattecken. Efter citatet anger han myndigheten, året och sidan. Sist i texten skriver han en lista med alla referenser.',
 '”Mycket bättre”, skriver Karin i nästa mejl. ”Nu kan läsaren själv kontrollera det du skriver.” Kenji förstår att en bra text inte bara säger vad man vet. Den visar också hur man vet det.'],
 [ch('q1','detail','Vad frågar Karin i sitt första mejl?',['Vilken källa Kenji har för siffran','Varför texten är så kort','När Kenji ska lämna in texten','Vem som har hjälpt Kenji'],'Vilken källa har du för det?','{数字|すうじ}の{情報源|じょうほうげん}は{何|なに}かと{聞|き}いています。'),
  ch('q2','cause','Varför är sidan på nätet ingen bra källa?',['Man vet inte vem som har skrivit den','Den är för gammal','Den är skriven på japanska','Den har för många siffror'],'Han vet inte vem författaren är. ”En sida utan namn är ingen tillförlitlig källa”, skriver Karin.','{著者|ちょしゃ}がだれかわからないので、{信頼|しんらい}できる{情報源|じょうほうげん}ではありません。'),
  ch('q3','detail','Vad framgår av tabellen på sidan 12?',['Hur länge barn och unga sover','Hur många unga som har en mobil','Vem som har skrivit rapporten','Hur man skriver en referens'],'Av en tabell på sidan 12 framgår det hur länge barn och unga sover.','{表|ひょう}から、{子|こ}どもや{若者|わかもの}の{睡眠時間|すいみんじかん}がわかります。'),
  tf('q4','detail','Kenji skriver citatet med egna ord.',False,'Han citerar en mening ur rapporten och sätter citatet inom citattecken.','{引用|いんよう}はレポートの{文|ぶん}をそのまま{使|つか}い、かぎかっこに{入|い}れます。'),
  tf('q5','inference','Med referenserna kan läsaren själv kontrollera det Kenji skriver.',True,'Nu kan läsaren själv kontrollera det du skriver.','{出典|しゅってん}があるので、{読者|どくしゃ}は{自分|じぶん}で{確|たし}かめることができます。')])
conv=('Ni pratar om hur man vet om en källa går att lita på.',
 ['Vilka källor använder du när du vill veta något nytt?','Hur kan man se om en källa är tillförlitlig?','Varför ska man hänvisa till sina källor i en text?','När är det bra att citera, och när är det bättre att skriva med egna ord?'])
module('belagg-och-kallor','SWC-KUL-07-03-02','{根拠|こんきょ}と{情報源|じょうほうげん}',
 'Hur man visar var en uppgift kommer ifrån: att välja källor som går att lita på, att stödja det man skriver med belägg och att citera och hänvisa till andra texter på rätt sätt.',
 '{情報|じょうほう}の{出所|でどころ}の{示|しめ}し{方|かた}を{学|まな}びます。{信頼|しんらい}できる{情報源|じょうほうげん}を{選|えら}ぶこと、{書|か}くことを{根拠|こんきょ}で{裏付|うらづ}けること、そしてほかの{文章|ぶんしょう}を{正|ただ}しく{引用|いんよう}し、{参照|さんしょう}することがわかります。',
 'B1',[prev('m.pasta-och-havda')],words,reading,conv,E,4867+16)
