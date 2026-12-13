import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.läsa-mellan-raderna.1',
 synonyms=[{'senseId': 's.tyda.1', 'relation': 'related'}, {'senseId': 's.antyda.1', 'relation': 'related'}],
 usageNote={
 'sv': 'Den som läser mellan raderna gör en egen tolkning av det som inte står där. Den som skriver säger kanske inte allt rakt ut, och läsaren försöker förstå det ändå.',
 'ja': 'läsa mellan raderna は、{書|か}かれていないことを{自分|じぶん}で{解釈|かいしゃく}（tolkning）することです。{書|か}く{人|ひと}は{全部|ぜんぶ}をはっきり{言|い}わないかもしれませんが、{読|よ}む{人|ひと}はそれでも{理解|りかい}しようとします。'})
fix('s.memorera.1', examples=[
 {'sv': 'Han memorerar sin kod till banken.', 'ja': '{彼|かれ}は{銀行|ぎんこう}の{暗証番号|あんしょうばんごう}を{暗記|あんき}します。'},
 {'sv': 'Har du memorerat koden till dörren?', 'ja': 'ドアの{暗証番号|あんしょうばんごう}は{暗記|あんき}しましたか。'}])
fix('s.korttidsminne.1', synonyms=[{'senseId': 's.långtidsminne.1', 'relation': 'related'}], usageNote={
 'sv': 'Korttidsminnet håller saker i några sekunder eller minuter. Andra minnen kan finnas kvar i många år eller hela livet.',
 'ja': '{短期記憶|たんききおく}は{数秒|すうびょう}から{数分|すうふん}だけ{覚|おぼ}えておく{記憶|きおく}です。ほかの{記憶|きおく}は{何年|なんねん}も、または{一生|いっしょう}{残|のこ}ることがあります。'})
reading = ('Att lära sig nya ord', [
 'Den som lär sig ett nytt språk måste komma ihåg många ord. Det som man läser hamnar först i korttidsminnet, och där stannar det bara en kort tid. Det som man vill lägga på minnet måste man arbeta med flera gånger.',
 'Sara läser en svensk text och brukar stryka under de ord som hon inte kan. Ofta kan hon gissa sig till vad ett ord betyder om hon läser meningen runt det. Om det inte går måste hon slå upp ordet i en ordbok. Många böcker har också en ordlista sist i boken.',
 'Sedan måste hon memorera de nya orden. Det går lättare med en minnesteknik. Ett sätt är att koppla ihop ett nytt ord med en bild i huvudet. Ett annat är att ta den första bokstaven i varje ord och göra en rolig mening av dem.',
 'Det är också bra att använda orden. Sara skriver egna meningar med dem och säger dem högt. Efter några dagar läser hon listan igen och ser vilka ord hon fortfarande kan.',
 'Men att förstå en text handlar inte bara om ord. Ibland måste man läsa mellan raderna, alltså förstå det som den som skriver inte säger rakt ut. Det blir lättare ju fler ord man kan.'],
 [ch('q1', 'detail', 'Vad gör Sara med de ord som hon inte kan?', ['Hon stryker under dem', 'Hon tar bort dem', 'Hon frågar en lärare', 'Hon hoppar över dem'],
     'Sara läser en svensk text och brukar stryka under de ord som hon inte kan.', 'サラは{知|し}らない{単語|たんご}に{下線|かせん}を{引|ひ}きます。'),
  ch('q2', 'usage', 'Var kan man ofta hitta förklaringar till svåra ord i en bok?', ['I ordlistan sist i boken', 'På första sidan', 'Under varje bild', 'I ett annat språk'],
     'Många böcker har också en ordlista sist i boken.', '{本|ほん}の{最後|さいご}には、よく{用語集|ようごしゅう}があります。'),
  tf('q3', 'inference', 'Sara slår upp alla nya ord i ordboken.', False,
     'Ofta kan hon gissa sig till vad ett ord betyder om hon läser meningen runt det.', 'サラはまず{前後|ぜんご}の{文|ぶん}から{意味|いみ}を{推測|すいそく}し、わからないときだけ{辞書|じしょ}を{引|ひ}きます。'),
  tf('q4', 'detail', 'Det som man läser stannar länge i korttidsminnet.', False,
     'Det som man läser hamnar först i korttidsminnet, och där stannar det bara en kort tid.', '{短期記憶|たんききおく}には、{短|みじか}い{間|あいだ}しか{残|のこ}りません。'),
  ch('q5', 'usage', 'Vad gör man när man läser mellan raderna?', ['Förstår det som inte står rakt ut i texten', 'Läser bara den första raden', 'Skriver mellan raderna i boken', 'Läser texten mycket snabbt'],
     'Ibland måste man läsa mellan raderna, alltså förstå det som den som skriver inte säger rakt ut.', '「läsa mellan raderna（{行間|ぎょうかん}を{読|よ}む）」は、はっきり{書|か}かれていないことを{理解|りかい}することです。')],
)
conv = ('Ni pratar om hur ni lär er och kommer ihåg nya ord.',
 ['Vilken minnesteknik använder du när du lär dig svenska ord?', 'Slår du upp alla nya ord, eller försöker du gissa dig till vad de betyder?',
  'Är det lätt eller svårt för dig att läsa mellan raderna på svenska?', 'Vad gör du för att lägga ett namn på minnet?'])
gk(124, 'minnestekniker', 'Minnestekniker', '{記憶術|きおくじゅつ}',
   'Lär dig hur man arbetar med nya ord i en text: förstå dem, hitta vad de betyder och få dem att stanna i minnet.',
   '{文章|ぶんしょう}の{中|なか}の{新|あたら}しい{言葉|ことば}をどう{扱|あつか}うかを{学|まな}びます。{意味|いみ}を{理解|りかい}し、{調|しら}べ、{記憶|きおく}に{残|のこ}す{方法|ほうほう}がわかります。',
   'B2', reading, conv, tags=['utbildning', 'studieteknik', 'minne'],
   factSources=[('Minnesforskningen skiljer mellan korttidsminnet, som bara rymmer lite under kort tid, och långtidsminnet.',
                 'Atkinson och Shiffrin (1968), ”Human memory: A proposed system and its control processes”', 'aldrig')])
