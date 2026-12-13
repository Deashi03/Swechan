import sys, os, json, glob; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
def syn(sid, *others):
    for f in glob.glob(os.path.join(D, 'dictionary', '*.json')):
        for e in json.load(open(f))['entries']:
            for s in e['senses']:
                if s['id'] == sid:
                    have = list(s.get('synonyms', []))
                    ids = {x['senseId'] for x in have}
                    return have + [{'senseId': o, 'relation': 'related'} for o in others if o not in ids]
fix('s.tankeväckande.1', synonyms=syn('s.tankeväckande.1', 's.tankeställare.1', 's.inse.1', 's.insikt.1'), usageNote={
    'sv': 'Något tankeväckande får en att börja tänka. En insikt är det man förstår efteråt, när man har tänkt färdigt.',
    'ja': 'tankeväckande なものは、{考|かんが}え{始|はじ}めるきっかけになります。insikt は、{考|かんが}え{終|お}えたあとでわかったことです。'})
fix('s.lättsam.1', synonyms=syn('s.lättsam.1', 's.lat.1'), usageNote={
    'sv': 'Lättsam handlar om hur det är att vara med en person, inte om hur mycket hon arbetar. Ordet är oftast positivt.',
    'ja': 'lättsam は、その{人|ひと}と{一緒|いっしょ}にいるのがどんな{感|かん}じかを{表|あらわ}す{言葉|ことば}で、どれだけ{働|はたら}くかとは{関係|かんけい}ありません。たいていいい{意味|いみ}です。'})
fix('s.slutkläm.1', explanation={
    'sv': 'Slutklämmen är krönikans sista mening eller sista stycke, och den ska sitta. Ofta går den tillbaka till anekdoten från början, eller säger något som läsaren inte väntade sig. En slutsats sammanfattar vad man har kommit fram till, men en slutkläm ska framför allt kännas.',
    'ja': '「slutkläm」はコラムの{最後|さいご}の{一文|いちぶん}や{段落|だんらく}で、ぴたりと{決|き}まらなければなりません。{始|はじ}めの{逸話|いつわ}に{戻|もど}ったり、{読者|どくしゃ}が{予想|よそう}していなかったことを{言|い}ったりすることがよくあります。「slutsats（{結論|けつろん}）」は{考|かんが}えて{出|だ}した{答|こた}えをまとめるものですが、「slutkläm」は{何|なに}よりも{心|こころ}に{残|のこ}るものです。'})
fix('s.manual.1', defSv='En bok eller en text som förklarar hur en maskin, en apparat eller en app fungerar och ska användas.',
    defJa='{機械|きかい}や{器具|きぐ}、アプリのしくみと{使|つか}い{方|かた}を{説明|せつめい}する{本|ほん}や{文章|ぶんしょう}。')
fix('s.illustration.1', explanation={
    'sv': 'En illustration är en bild som visar eller förklarar något i en text. Den kan vara ritad för hand eller gjord med en dator.',
    'ja': '「illustration」は、{文章|ぶんしょう}の{内容|ないよう}を{見|み}せたり{説明|せつめい}したりする{絵|え}です。{手|て}で{描|か}いたものも、コンピューターで{作|つく}ったものもあります。'})
fix('s.följa.5', examples=[{'sv': 'Jag följer dig till bussen.', 'ja': 'バスまで{送|おく}っていくよ。'}])
fix('s.följa.6', examples=[{'sv': 'Vi följer stigen ner till sjön.', 'ja': '{私|わたし}たちは{小道|こみち}に{沿|そ}って{湖|みずうみ}まで{下|お}ります。'}])
reading = ('Från krönika till manual', [
 'I skolan läser eleverna många slags texter. Litteratur är berättelser och andra texter som författare skriver för att berätta något, inte för att ge fakta. Litterära texter kan vara roliga, sorgliga eller tankeväckande, så att läsaren börjar tänka på något på ett nytt sätt.',
 'En krönika ligger mellan litteratur och sakprosa. Den har ofta en lättsam ton, även när ämnet är allvarligt. Många krönikörer använder självironi: de skrattar åt sina egna misstag, och det gör att läsaren tycker om dem. Krönikan slutar ofta med en slutkläm, en sista mening som ska få läsaren att skratta eller tänka.',
 'Helt annorlunda är texter som ska hjälpa oss att göra något. En manual förklarar hur en maskin eller en app fungerar. När man köper en möbel får man en monteringsanvisning, som steg för steg visar hur man sätter ihop den.',
 'Sådana texter har ett annat språk. Meningarna är korta och börjar ofta med ett verb: Skruva! Tryck! Kontrollera! Stegen har siffror, och till varje steg finns ofta en illustration. Många monteringsanvisningar har nästan ingen text alls, bara bilder.',
 'Den som läser en instruktion vill inte njuta av språket. Hon vill följa stegen och bli klar. Den som läser en krönika vill däremot ha roligt eller få något att tänka på. Därför skriver man så olika.'],
 [ch('q1', 'detail', 'Vad visar en monteringsanvisning?', ['Hur man sätter ihop något, steg för steg', 'Hur en krönika slutar', 'Vad en författare tycker', 'Hur man skrattar åt sig själv'],
     'När man köper en möbel får man en monteringsanvisning, som steg för steg visar hur man sätter ihop den.', '{家具|かぐ}を{買|か}うと、{組|く}み{立|た}て{方|かた}を{一歩|いっぽ}ずつ{示|しめ}す{組|く}み{立|た}て{説明書|せつめいしょ}がついてきます。'),
  tf('q2', 'detail', 'Många krönikörer skrattar åt sina egna misstag.', True,
     'Många krönikörer använder självironi: de skrattar åt sina egna misstag, och det gör att läsaren tycker om dem.', '{多|おお}くのコラムニストは{自分|じぶん}の{失敗|しっぱい}を{笑|わら}い、それで{読者|どくしゃ}に{好|す}かれます。'),
  ch('q3', 'usage', 'Vilket ord passar? Den sista meningen i en krönika, som ska få läsaren att skratta eller tänka, är en …', ['slutkläm', 'manual', 'illustration', 'monteringsanvisning'],
     'Krönikan slutar ofta med en slutkläm, en sista mening som ska få läsaren att skratta eller tänka.', 'コラムの{最後|さいご}の、{読者|どくしゃ}を{笑|わら}わせたり{考|かんが}えさせたりする{一文|いちぶん}は「slutkläm（オチ）」です。'),
  tf('q4', 'inference', 'Den som läser en instruktion vill framför allt njuta av språket.', False,
     'Den som läser en instruktion vill inte njuta av språket.', '{説明書|せつめいしょ}を{読|よ}む{人|ひと}は{言葉|ことば}を{楽|たの}しみたいのではなく、{手順|てじゅん}どおりにして{終|お}わらせたいのです。'),
  ch('q5', 'inference', 'Varför är meningarna i en instruktion korta och börjar med ett verb?', ['Läsaren vill följa stegen och bli klar', 'Texten ska vara litterär', 'Författaren vill vara lättsam', 'Det finns inga bilder'],
     'Hon vill följa stegen och bli klar.', '{読|よ}む{人|ひと}は{手順|てじゅん}に{従|したが}って、{早|はや}く{終|お}わらせたいからです。')])
conv = ('Ni jämför olika sorters texter som ni läser i vardagen.',
 ['Läser du hellre en krönika eller en roman? Varför?', 'Har du någon gång haft svårt att följa en monteringsanvisning?',
  'Vilken bok har du läst som var verkligt tankeväckande?', 'Är självironi vanligt i Japan? Ge ett exempel.'])
fo(108, 'fran-kronika-till-manual', 'Från krönika till manual', 'コラムからマニュアルまで',
   'Lär dig jämföra texter som vill underhålla eller få läsaren att tänka med texter som ska hjälpa läsaren att göra något.',
   '{読者|どくしゃ}を{楽|たの}しませたり{考|かんが}えさせたりする{文章|ぶんしょう}と、{読者|どくしゃ}が{何|なに}かをするのを{助|たす}ける{文章|ぶんしょう}を{比|くら}べられるようになります。',
   'B2', reading, conv, tags=['litteratur', 'texttyper'])
