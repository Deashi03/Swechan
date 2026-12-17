import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Etapp 6: "munk", "nunna", "helig", "gud", "starta", "lärdom" och "generation" lärs inte ut före modulen.
# Orden om högtider (månkalender, firande, fasta …) kommer i tiomodul 237; lästexten handlar om hur en religion förs vidare.
fix('s.kallelse.2', explanation={'sv': 'Många präster säger att de har fått en kallelse. Ordet används också utan religion om ett arbete som man känner att man är född till: Att vara lärare är hennes kallelse.',
    'ja': '{多|おお}くの{聖職者|せいしょくしゃ}が「{召命|しょうめい}を{受|う}けた」と{言|い}います。{宗教|しゅうきょう}に{関係|かんけい}なく、{自分|じぶん}はそのために{生|う}まれてきたと{感|かん}じる{仕事|しごと}についても{使|つか}います：Att vara lärare är hennes kallelse.（{教師|きょうし}は{彼女|かのじょ}の{天職|てんしょく}だ）'})
fix('s.grundare.1', defSv='En person som har börjat något nytt, till exempel en religion, ett företag eller en skola.',
    defJa='{宗教|しゅうきょう}、{会社|かいしゃ}、{学校|がっこう}など、{何|なに}か{新|あたら}しいものを{始|はじ}めた{人|ひと}。',
    explanation={'sv': 'Verbet är grunda: Hon grundade en skola. Alla religioner har inte en grundare. Vissa har vuxit fram långsamt under lång tid, utan att någon enskild person började dem.',
                 'ja': '{動詞|どうし}は「grunda（{創立|そうりつ}する）」です：Hon grundade en skola.（{彼女|かのじょ}は{学校|がっこう}を{創立|そうりつ}した）。すべての{宗教|しゅうきょう}に{創始者|そうししゃ}がいるわけではありません。{特定|とくてい}の{一人|ひとり}が{始|はじ}めたのではなく、{長|なが}い{時間|じかん}をかけて{少|すこ}しずつできてきた{宗教|しゅうきょう}もあります。'})
fix('s.visdom.1', usageNote={'sv': 'Visdom är förmågan. Livsklok är ett adjektiv om en person som har den. Föra vidare betyder att man ger sin kunskap till yngre.',
    'ja': '「visdom」は{能力|のうりょく}そのものです。「livsklok」はそれを{持|も}っている{人|ひと}を{表|あらわ}す{形容詞|けいようし}です。「föra vidare」は{知識|ちしき}を{若|わか}い{人|ひと}に{伝|つた}えることです。'})
fix('s.vördnad.1', defSv='Stor respekt, ofta blandad med lite rädsla, för något som är viktigt i en religion eller för en viktig person.',
    defJa='{宗教|しゅうきょう}で{大切|たいせつ}なものや{偉|えら}い{人|ひと}に{対|たい}する、{少|すこ}し{恐|おそ}れの{混|ま}じった{深|ふか}い{敬意|けいい}。',
    examples=[{'sv': 'Människorna böjde sig med vördnad för den gamla prästen.', 'ja': '{人々|ひとびと}は{畏敬|いけい}の{念|ねん}をもって、{年老|としお}いた{司祭|しさい}にお{辞儀|じぎ}をしました。'},
              {'sv': 'Barnen såg med vördnad på den gamla kyrkan.', 'ja': '{子|こ}どもたちは{畏敬|いけい}の{念|ねん}を{持|も}って{古|ふる}い{教会|きょうかい}を{見|み}つめました。'}],
    explanation={'sv': 'Vördnad är ett högtidligt ord. Man känner vördnad för en gudom, för platser som är viktiga i en religion eller för gamla och kloka människor. Adjektivet är vördnadsfull.',
                 'ja': '「vördnad」は{改|あらた}まった{言葉|ことば}です。{神|かみ}や{宗教|しゅうきょう}で{大切|たいせつ}な{場所|ばしょ}、{年長|ねんちょう}の{賢|かしこ}い{人|ひと}などに{対|たい}して{感|かん}じます。{形容詞|けいようし}は「vördnadsfull（うやうやしい）」です。'})
fix('s.tradition.1', defSv='Något som människor har gjort på samma sätt länge, och som går vidare från föräldrar till barn.',
    defJa='{人々|ひとびと}が{長|なが}い{間|あいだ}{同|おな}じように{行|おこな}ってきて、{親|おや}から{子|こ}へと{受|う}け{継|つ}がれていくもの。')

fix('s.lärjunge.1', examples=[
 {'sv': 'Läraren och hans lärjungar gick från by till by.', 'ja': '{師|し}と{弟子|でし}たちは、{村|むら}から{村|むら}へと{歩|ある}いて{旅|たび}をしました。'},
 {'sv': 'Lärjungarna skrev ner vad läraren sade.', 'ja': '{弟子|でし}たちは{師|し}の{言葉|ことば}を{書|か}き{留|と}めました。'}])
reading = ('Hur en religion förs vidare', [
 'Många religioner har en grundare. Grundaren hade ofta en kallelse, alltså en stark känsla av att han skulle lära människor något nytt. Han samlade lärjungar omkring sig, och de följde honom och lärde sig av honom. Buddha och Jesus hade båda lärjungar.',
 'Efter grundarens död spred efterföljarna läran vidare. De berättade om hans liv och om hans visdom, och med tiden skrev de ner det. Många troende känner fortfarande stor vördnad för grundaren.',
 'Alla religioner har inte en grundare. Vissa har vuxit fram långsamt under lång tid, till exempel den japanska folkreligionen. Där är det i stället traditionen som är viktigast, alltså det som människor har gjort på samma sätt i hundratals år.',
 'I dag samlas de troende ofta i en församling. Där håller en präst eller en annan ledare en predikan, ett tal om tro och om hur man ska leva.',
 'Varje religion har också sina seder, till exempel hur man firar en högtid eller hur man tar hand om de döda. Sådana seder lär sig barnen av sina föräldrar, och på så sätt lever religionen vidare.'],
 [ch('q1', 'detail', 'Vad gjorde grundarens lärjungar?', ['De följde honom och lärde sig av honom', 'De byggde tempel', 'De höll predikningar för kungen', 'De skrev lagar'],
     'Han samlade lärjungar omkring sig, och de följde honom och lärde sig av honom.', '{弟子|でし}たちは{創始者|そうししゃ}に{従|したが}い、{彼|かれ}から{学|まな}びました。'),
  tf('q2', 'detail', 'Alla religioner har en grundare.', False,
     'Alla religioner har inte en grundare.', 'すべての{宗教|しゅうきょう}に{創始者|そうししゃ}がいるわけではありません。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Prästen höll en lång … om att hjälpa andra.”', ['predikan', 'församling', 'sed', 'kallelse'],
     'Där håller en präst eller en annan ledare en predikan, ett tal om tro och om hur man ska leva.', '{信仰|しんこう}や{生|い}き{方|かた}についての{聖職者|せいしょくしゃ}の{話|はなし}は「predikan（{説教|せっきょう}）」です。「hålla en predikan（{説教|せっきょう}をする）」と{言|い}います。'),
  ch('q4', 'inference', 'Hur spreds läran efter grundarens död?', ['Efterföljarna berättade om den och skrev ner den', 'Grundaren skrev en bok', 'Kungen bestämde det', 'Den glömdes bort'],
     'Efter grundarens död spred efterföljarna läran vidare.', '{創始者|そうししゃ}の{死後|しご}、{信奉者|しんぽうしゃ}たちがその{生涯|しょうがい}と{知恵|ちえ}を{語|かた}り{伝|つた}え、やがて{書|か}き{留|と}めました。'),
  tf('q5', 'inference', 'Barnen lär sig sederna av sina föräldrar.', True,
     'Sådana seder lär sig barnen av sina föräldrar, och på så sätt lever religionen vidare.', '{子|こ}どもたちは{親|おや}から{風習|ふうしゅう}を{学|まな}び、そうして{宗教|しゅうきょう}は{受|う}け{継|つ}がれていきます。')])
conv = ('Ni pratar om hur religioner och traditioner lever vidare.',
 ['Vilka seder har du lärt dig av dina föräldrar?', 'Vad är skillnaden mellan kunskap och visdom, tycker du?',
  'Har du känt en kallelse till ett visst arbete?', 'Varför tror du att människor känner vördnad för en religions grundare?'])
gk(231, 'hur-en-religion-fors-vidare', 'Hur en religion förs vidare', '{宗教|しゅうきょう}はどのように{受|う}け{継|つ}がれるか',
   'Lär dig berätta hur en religion kan börja med en enda person, hur läran sprids efter hans död och hur religionen lever vidare genom det som de troende gör tillsammans och lär sina barn.',
   '{宗教|しゅうきょう}が{一人|ひとり}の{人物|じんぶつ}からどのように{始|はじ}まることがあるか、その{人|ひと}の{死後|しご}に{教|おし}えがどう{広|ひろ}まるか、そして{信者|しんじゃ}が{共|とも}に{行|おこな}い{子|こ}どもに{教|おし}えることを{通|とお}して{宗教|しゅうきょう}がどう{受|う}け{継|つ}がれていくかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['religion', 'traditioner'])
