import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Etapp 6: den gamla modulen m.vallokaler-och-rostning (16 ord) ligger på Grundkursens väg efter tiomodul 235.
# Orden rättas med fix(); lästexten och frågorna skrivs om. Orden, ID:t och allt annat i modulen behålls.
fix('s.rösta-blankt.1', explanation={
    'sv': 'Den som röstar blankt går till vallokalen men väljer inget parti. Det finns särskilda valsedlar utan namn för det. En blank röst räknas och syns i statistiken, men den hjälper inget parti. En del röstar blankt för att visa att de inte tycker om något av partierna.',
    'ja': '「rösta blankt」は、{投票所|とうひょうじょ}には{行|い}くものの、どの{党|とう}も{選|えら}ばないことです。そのための{名前|なまえ}のない{用紙|ようし}があります。{白票|はくひょう}は{数|かぞ}えられて{統計|とうけい}に{出|で}ますが、どの{党|とう}の{得|とく}にもなりません。どの{党|とう}にも{満足|まんぞく}していないことを{示|しめ}すために{白票|はくひょう}を{投|とう}じる{人|ひと}もいます。'})
fix('s.förtidsrösta.1', defSv='Rösta före valdagen, på ett särskilt ställe för det.',
    defJa='{投票日|とうひょうび}より{前|まえ}に、そのための{特別|とくべつ}な{場所|ばしょ}で{投票|とうひょう}する。',
    examples=[{'sv': 'Vi förtidsröstade i köpcentrumet i lördags.', 'ja': '{私|わたし}たちは{先週|せんしゅう}の{土曜日|どようび}にショッピングセンターで{期日前投票|きじつぜんとうひょう}をしました。'},
              {'sv': 'Hon ska förtidsrösta, eftersom hon reser bort på valdagen.', 'ja': '{彼女|かのじょ}は{投票日|とうひょうび}に{旅行|りょこう}に{出|で}かけるので、{期日前投票|きじつぜんとうひょう}をするつもりです。'}],
    explanation={
    'sv': 'I Sverige kan alla förtidsrösta under några veckor före valdagen. Det finns särskilda platser för det, till exempel i köpcentrum och i stadshuset. Många förtidsröstar för att de ska resa eller arbeta på valdagen, men man behöver inte ha något skäl.',
    'ja': 'スウェーデンでは、{投票日|とうひょうび}の{数週間前|すうしゅうかんまえ}から{誰|だれ}でも{期日前投票|きじつぜんとうひょう}ができます。ショッピングセンターや{市役所|しやくしょ}などに{専用|せんよう}の{場所|ばしょ}があります。{投票日|とうひょうび}に{旅行|りょこう}や{仕事|しごと}があるので{利用|りよう}する{人|ひと}が{多|おお}いですが、{理由|りゆう}は{必要|ひつよう}ありません。'})
fix('s.budröst.1', examples=[
    {'sv': 'Morfar är sjuk, så mamma lämnar hans budröst.', 'ja': '{祖父|そふ}は{病気|びょうき}なので、{母|はは}が{代|か}わりに{祖父|そふ}の{票|ひょう}を{届|とど}けます。'},
    {'sv': 'Den som är sjuk kan rösta med en budröst.', 'ja': '{病気|びょうき}の{人|ひと}は、{代|か}わりに{票|ひょう}を{届|とど}けてもらう{方法|ほうほう}で{投票|とうひょう}できます。'}],
    explanation={
    'sv': 'En budröst är till för den som inte kan ta sig till en vallokal, till exempel för att man är sjuk, gammal eller har en funktionsnedsättning. Man gör sitt val hemma och ger kuvertet till någon annan, till exempel en släkting, som lämnar det i vallokalen.',
    'ja': '「budröst」は、{病気|びょうき}や{高齢|こうれい}、{障害|しょうがい}などで{投票所|とうひょうじょ}に{行|い}けない{人|ひと}のための{制度|せいど}です。{家|いえ}で{投票|とうひょう}を{済|す}ませて{封筒|ふうとう}を{親族|しんぞく}などほかの{人|ひと}に{渡|わた}し、その{人|ひと}が{投票所|とうひょうじょ}に{届|とど}けます。'})

paras = [
 'Kenji studerar i Uppsala, och på valdagen arbetar han som röstmottagare i en vallokal. Han börjar klockan sju på morgonen. Valurnan är tom och stängd, och ingen får öppna den förrän vallokalen har stängt på kvällen.',
 'Den första väljaren kommer med sitt röstkort. Hon tar några valsedlar och går bakom valskärmen. Där väljer hon en valsedel, kryssar kanske en person på den och lägger den i ett valkuvert. Ingen ser vilket parti hon väljer. Det kallas valhemligheten, och den gör att alla kan rösta som de själva vill.',
 'Sedan visar hon sin legitimation för Kenji. Han letar upp hennes namn i röstlängden och markerar att hon har röstat. På så sätt kan ingen rösta två gånger. Till sist lägger Kenji hennes kuvert i valurnan.',
 'Under dagen kommer en man med en budröst från sin mamma, som är sjuk och inte kan gå ut. En ung kvinna berättar att hon röstar blankt, eftersom hon inte tycker om något av partierna. Hennes röst räknas, men den hjälper inget parti.',
 'Många har redan röstat. Under några veckor före valdagen kunde alla förtidsrösta, till exempel i köpcentrum och i stadshuset. När vallokalen stänger klockan åtta öppnar Kenji och de andra röstmottagarna valurnan och börjar räkna rösterna.']
qs = [
 ch('q1', 'detail', 'När får valurnan öppnas?', ['När vallokalen har stängt på kvällen', 'Klockan sju på morgonen', 'När den första väljaren har röstat', 'När någon vill se hur det går'],
    'Valurnan är tom och stängd, och ingen får öppna den förrän vallokalen har stängt på kvällen.', '{投票箱|とうひょうばこ}は、{夜|よる}に{投票所|とうひょうじょ}が{閉|し}まるまで{誰|だれ}も{開|あ}けてはいけません。'),
 ch('q2', 'usage', 'Varför letar Kenji upp väljarnas namn i röstlängden?', ['Så att ingen kan rösta två gånger', 'Så att han vet vilket parti de väljer', 'Så att de får ett röstkort', 'Så att de kan rösta blankt'],
    'På så sätt kan ingen rösta två gånger.', '{名簿|めいぼ}に{投票済|とうひょうず}みの{印|しるし}をつけることで、{二回|にかい}{投票|とうひょう}できないようにします。'),
 tf('q3', 'inference', 'En röstmottagare får se vilket parti en väljare väljer.', False,
    'Ingen ser vilket parti hon väljer.', '{誰|だれ}にも、その{人|ひと}がどの{党|とう}を{選|えら}んだかは{見|み}えません（{投票|とうひょう}の{秘密|ひみつ}）。'),
 tf('q4', 'detail', 'En blank röst räknas, men den hjälper inget parti.', True,
    'Hennes röst räknas, men den hjälper inget parti.', '{白票|はくひょう}は{数|かぞ}えられますが、どの{党|とう}の{得|とく}にもなりません。'),
 ch('q5', 'detail', 'Varför kommer mannen med en budröst?', ['Hans mamma är sjuk och kan inte gå ut', 'Han har glömt sin legitimation', 'Han arbetar som röstmottagare', 'Han vill rösta två gånger'],
    'Under dagen kommer en man med en budröst från sin mamma, som är sjuk och inte kan gå ut.', '{病気|びょうき}で{外|そと}に{出|で}られないお{母|かあ}さんの{票|ひょう}を、{代|か}わりに{届|とど}けに{来|き}ました。')]

path = os.path.join(D, 'modules', 'vallokaler-och-rostning.json')
m = json.load(open(path))
m['reading'] = {"titleSv": "En dag som röstmottagare", "paragraphs": paras, "questions": qs,
                "factSources": [{"text": t, "source": s, "checked": TODAY, "recheck": "årligen"} for t, s in [
                    ('Röstmottagarna kontrollerar väljarens identitet, markerar i röstlängden och lägger valkuvertet i valurnan; urnan öppnas först när vallokalen har stängt.', 'Vallagen (2005:837) 7 och 11 kap.; Valmyndigheten (val.se)'),
                    ('Vallokalerna stänger klockan 20 på valdagen.', 'Vallagen (2005:837) (riksdagen.se)'),
                    ('Den som inte kan ta sig till en vallokal, till exempel på grund av sjukdom, kan rösta med bud.', 'Vallagen (2005:837) 7 kap. (riksdagen.se)'),
                    ('Alla röstberättigade kan förtidsrösta i röstningslokaler under några veckor före valdagen.', 'Valmyndigheten: Förtidsröstning (val.se)')]]}
with open(path, 'w') as f: json.dump(m, f, ensure_ascii=False, indent=1); f.write('\n')
print(m['id'], 'lästext omskriven')
