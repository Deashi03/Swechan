import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.spanska-sjukan.1', explanation={'sv': 'Spanska sjukan var en influensa som spred sig över hela världen i slutet av första världskriget. Den kallades spanska eftersom tidningarna i Spanien, som var neutralt, kunde skriva fritt om den. I Sverige dog omkring 35 000 människor. Många av dem som dog var unga vuxna.',
 'ja': '「spanska sjukan（スペインかぜ）」は、{第一次世界大戦|だいいちじせかいたいせん}の{終|お}わりごろに{世界中|せかいじゅう}に{広|ひろ}がったインフルエンザです。{中立国|ちゅうりつこく}だったスペインの{新聞|しんぶん}が{自由|じゆう}に{報道|ほうどう}できたので、「スペインの」と{呼|よ}ばれるようになりました。スウェーデンでは{約|やく}3{万|まん}5{千人|せんにん}が{亡|な}くなりました。{亡|な}くなった{人|ひと}の{多|おお}くは{若|わか}い{大人|おとな}でした。'})
reading = ('Mellan två krig', [
 'Första världskriget hade lett till livsmedelsbrist i hela Europa. Våren 1917 blev det hungerkravaller även i flera svenska städer. När kriget tog slut kom spanska sjukan, en farlig influensa som dödade fler människor än kriget hade gjort.',
 'Åren mellan 1918 och 1939 kallas mellankrigstiden. Efter första världskriget ville många länder skapa en fred som skulle vara för alltid. År 1920 bildades Nationernas förbund, och Sverige blev medlem samma år.',
 'På 1920-talet förändrades livet i många länder. I Sverige infördes allmän rösträtt, och år 1921 fick kvinnorna rösta i riksdagsvalet för första gången. Unga människor dansade till jazz och lyssnade på radio.',
 'Men ekonomin var inte stabil. I Tyskland blev det hyperinflation år 1923, och pengarna var till slut nästan inte värda något. År 1929 kom börskraschen i New York. Den blev början på en lång depression, och krisen spred sig över hela världen.',
 'I början av 1930-talet var det massarbetslöshet i många länder. Familjer var fattiga och fick äta på soppkök. Många protesterade. I Ådalen sköt soldater mot en demonstration år 1931, och fem personer dödades.',
 'Krisen gjorde många människor arga och rädda, och i flera länder fick diktatorer makten. I Italien hade Mussolini tagit makten redan 1922. I Tyskland kom Hitler till makten 1933. Hans regering förföljde människor med rötter i judendomen. De förlorade sina jobb och sina rättigheter, och många flydde från landet.',
 ], [
  ch('q1', 'detail', 'Vad hände i Sverige år 1921?', ['Kvinnorna fick rösta i riksdagsvalet för första gången', 'Sverige blev medlem i Nationernas förbund', 'Börskraschen kom', 'Hitler kom till makten'],
     'I Sverige infördes allmän rösträtt, och år 1921 fick kvinnorna rösta i riksdagsvalet för första gången.', '{女性|じょせい}が{初|はじ}めて{国会|こっかい}{選挙|せんきょ}で{投票|とうひょう}しました。', correct=3),
  ch('q2', 'usage', 'Vad betyder det att det var hyperinflation i Tyskland?', ['Priserna steg extremt snabbt', 'Alla fick mer pengar', 'Priserna sjönk', 'Bröd var gratis'],
     'I Tyskland blev det hyperinflation år 1923, och pengarna var till slut nästan inte värda något.', '{物価|ぶっか}がものすごい{速|はや}さで{上|あ}がったという{意味|いみ}です。', correct=0),
  ch('q3', 'inference', 'Vad blev början på den långa depressionen?', ['Börskraschen i New York 1929', 'Jazzen på 1920-talet', 'Rösträtten i Sverige', 'Nationernas förbund'],
     'Den blev början på en lång depression, och krisen spred sig över hela världen.', '1929{年|ねん}のニューヨークの{株|かぶ}の{大暴落|だいぼうらく}です。', correct=3),
  tf('q4', 'detail', 'Mussolini kom till makten i Italien före Hitler i Tyskland.', True,
     'I Italien hade Mussolini kommit till makten redan 1922. I Tyskland kom Hitler till makten 1933.', 'ムッソリーニは1922{年|ねん}、ヒトラーは1933{年|ねん}でした。'),
  tf('q5', 'inference', 'Alla människor hade det bra under 1930-talet.', False,
     'I början av 1930-talet var det massarbetslöshet i många länder.', '{大量失業|たいりょうしつぎょう}があり、{多|おお}くの{家族|かぞく}が{貧|まず}しかったです。'),
 ])
conv = ('Ni pratar om mellankrigstiden och om varför demokratin var svag i många länder.',
 ['Varför tror du att massarbetslöshet kan göra människor arga?', 'Vad kan en vanlig människa göra om priserna stiger mycket snabbt?', 'Varför tror du att många röstade på partier som inte ville ha demokrati?', 'Vilken musik tycker du förändrade din tid, som jazzen gjorde på 1920-talet?'])
fd(84, 'mellankrigstiden', 'Mellankrigstiden', '{戦間期|せんかんき}',
   'Lär dig berätta om mellankrigstiden, från fredshoppet och rösträtten på 1920-talet till den ekonomiska krisen och diktaturerna på 1930-talet.',
   '1920{年代|ねんだい}の{平和|へいわ}への{希望|きぼう}と{選挙権|せんきょけん}から、1930{年代|ねんだい}の{経済危機|けいざいきき}と{独裁|どくさい}までの{戦間期|せんかんき}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', '1900-talet', 'politik'])
