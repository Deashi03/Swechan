import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.intensivvård.1', examples=[
    {'sv': 'Efter olyckan låg hon två dagar på intensivvården.', 'ja': '{事故|じこ}の{後|あと}、{彼女|かのじょ}は{二日間|ふつかかん}{集中治療室|しゅうちゅうちりょうしつ}にいました。'},
    {'sv': 'Efter den svåra operationen behövde han intensivvård i en vecka.', 'ja': '{難|むずか}しい{手術|しゅじゅつ}の{後|あと}、{彼|かれ}は1{週間|しゅうかん}{集中治療|しゅうちゅうちりょう}が{必要|ひつよう}でした。'}],
    explanation={'sv': 'Intensivvård är den vård på ett sjukhus som har mest personal och flest maskiner. Patienterna får ofta hjälp av maskiner, och personalen kontrollerar dem hela tiden, både dag och natt. Man kan bara få intensivvård på de större sjukhusen.',
    'ja': '「intensivvård」は、{病院|びょういん}の{中|なか}でいちばん{職員|しょくいん}と{機械|きかい}が{多|おお}い{治療|ちりょう}です。{患者|かんじゃ}はよく{機械|きかい}の{助|たす}けを{受|う}けていて、{職員|しょくいん}が{昼|ひる}も{夜|よる}もずっと{様子|ようす}を{見|み}ています。{集中治療|しゅうちゅうちりょう}を{受|う}けられるのは、{大|おお}きな{病院|びょういん}だけです。（{病棟|びょうとう}は{話|はな}し{言葉|ことば}で「intensiven」や「IVA」とも{呼|よ}ばれます。）'})
reading = ('Två besök på samma sjukhus', [
 'Johans pappa Anders har blivit opererad på universitetssjukhuset. Han låg fyra timmar i operationssalen. Efter operationen fick han ligga en natt på intensivvården, där personalen kontrollerade honom hela tiden.',
 'Nu ligger Anders på en vårdavdelning på femte våningen. Besökstiden är på eftermiddagen, så Johan kommer klockan tre. Han går genom en lång korridor och hittar pappa i en sjukhussäng vid fönstret.',
 '– Hur mår du? frågar Johan. – Bättre, svarar Anders. Men jag vill hem. Maten här är inte som hemma. En sjuksköterska kommer in. – Det går bra för din pappa, säger hon. Vi har för få vårdplatser, så om allt ser bra ut får han åka hem på fredag.',
 'Johan har ett besök till på sjukhuset. I natt fick hans syster Ida en liten dotter. Han tar hissen en våning upp till förlossningsavdelningen. Där sitter Ida i sängen med barnet i famnen.',
 '– Hon är så liten! säger Johan. – Hur mår morfar? frågar Ida. – Han mår bra och vill åka hem, svarar Johan. Han tar en bild på Ida och barnet och visar den för pappa på vägen ut.'],
 [ch('q1', 'detail', 'Hur länge låg Anders i operationssalen?', ['Fyra timmar', 'En natt', 'Två dagar', 'En vecka'],
     'Han låg fyra timmar i operationssalen.', 'アンデシュは4{時間|じかん}{手術室|しゅじゅつしつ}にいました。'),
  ch('q2', 'detail', 'Var ligger Anders nu?', ['På en vårdavdelning på femte våningen', 'På intensivvården', 'På förlossningsavdelningen', 'Hemma'],
     'Nu ligger Anders på en vårdavdelning på femte våningen.', '{今|いま}は5{階|かい}の{病棟|びょうとう}にいます。'),
  tf('q3', 'usage', 'Johan kommer till sjukhuset när man får hälsa på patienterna.', True,
     'Besökstiden är på eftermiddagen, så Johan kommer klockan tre.', '{面会時間|めんかいじかん}は{午後|ごご}なので、ヨハンは3{時|じ}に{来|き}ます。'),
  ch('q4', 'inference', 'Varför får Anders kanske åka hem redan på fredag?', ['Sjukhuset har för få vårdplatser', 'Han tycker inte om maten', 'Ida vill träffa honom', 'Operationen gick dåligt'],
     'Vi har för få vårdplatser, så om allt ser bra ut får han åka hem på fredag.', '{病床|びょうしょう}が{足|た}りないので、{問題|もんだい}がなければ{金曜日|きんようび}に{退院|たいいん}できます。'),
  tf('q5', 'inference', 'Anders har blivit morfar.', True,
     'I natt fick hans syster Ida en liten dotter.', 'アンデシュの{娘|むすめ}イーダに{女|おんな}の{子|こ}が{生|う}まれたので、アンデシュはおじいさんになりました。')])
conv = ('Ni pratar om sjukhus i Sverige och i Japan.',
 ['Har du någon gång legat på sjukhus eller hälsat på någon där?', 'Hur ser en vårdavdelning ut? Vad finns i rummet?',
  'Vilka besökstider är vanliga på sjukhus i Japan?', 'Vad tycker du att man ska ta med när man hälsar på någon på sjukhuset?'])
vd(133, 'sjukhus-och-vardcentraler', 'Sjukhusets avdelningar', '{病院|びょういん}の{病棟|びょうとう}',
   'Lär dig hitta och berätta om olika delar av ett stort sjukhus och vad som händer där, och fråga om besökstider när du hälsar på någon.',
   '{大|おお}きな{病院|びょういん}のいろいろな{場所|ばしょ}とそこで{何|なに}をするかを{話|はな}せるようになり、お{見舞|みま}いに{行|い}くときに{面会時間|めんかいじかん}をたずねられるようになります。',
   'B1', reading, conv, tags=['samhälle', 'vård', 'sjukhus'])
