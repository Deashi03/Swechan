import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Indien efter Indusdalen', [
 'För nästan 4 000 år sedan blev städerna i Indusdalen övergivna. Ingen vet säkert varför. Några hundra år senare kom nya folk till norra Indien. De talade ett språk som senare blev sanskrit, ett av världens äldsta kända språk. Det hör till samma språkfamilj som svenska och engelska.',
 'De äldsta texterna på sanskrit kallas Veda. Den mest kända är Rigveda, en samling med mer än tusen hymner till gudarna. Texterna skrevs inte ner på mycket länge. I stället lärde sig präster, som kallades brahmaner, dem utantill. Brahmanerna hörde till den högsta gruppen i samhället, och bara de fick ge de stora offren.',
 'För omkring 2 500 år sedan växte nya religioner fram i Indien, till exempel buddhismen och jainismen. Jainismen lär att man aldrig får skada något levande, varken människor, djur eller små insekter. Samtidigt berättades två stora epos, Mahabharata och Ramayana, om hjältar, krig och gudar. De är fortfarande mycket kända i hela Sydasien.',
 'På 200-talet före vår tideräkning styrde kejsaren Ashoka nästan hela Indien. Efter ett blodigt krig ångrade han sig och blev buddhist. Han lät hugga in sina edikt i sten och i höga pelare, så att alla skulle känna till hans regler om fred och respekt för livet.',
 'Under Guptariket, från omkring år 300, blomstrade konsten, vetenskapen och handeln. Matematiker i Indien utvecklade då decimalsystemet med nollan, som senare kom till Europa genom arabiska länder. Långt senare, från 1206, styrdes stora delar av norra Indien av ett muslimskt sultanat med huvudstad i Delhi.',
 ], [
  ch('q1', 'detail', 'Vilken språkfamilj hör sanskrit till enligt texten?', ['Samma som svenska och engelska', 'Samma som japanska', 'Samma som arabiska', 'Ingen känd språkfamilj'],
     'Det hör till samma språkfamilj som svenska och engelska.', 'サンスクリット{語|ご}は、スウェーデン{語|ご}や{英語|えいご}と{同|おな}じ{語族|ごぞく}に{属|ぞく}します。'),
  ch('q2', 'usage', 'Vad är Rigveda?', ['En samling med mer än tusen hymner', 'Ett långt epos om krig', 'Ett edikt från Ashoka', 'En bok om matematik'],
     'Den mest kända är Rigveda, en samling med mer än tusen hymner till gudarna.', '『リグ・ヴェーダ』は、{神々|かみがみ}への1000{以上|いじょう}の{賛歌|さんか}を{集|あつ}めたものです。'),
  tf('q3', 'detail', 'Veda skrevs ner på papper redan från början.', False,
     'Texterna skrevs inte ner på mycket länge.', 'ヴェーダは{長|なが}い{間|あいだ}、{書|か}き{留|と}められませんでした。'),
  ch('q4', 'inference', 'Varför lät Ashoka hugga in sina edikt i sten?', ['Så att alla skulle känna till hans regler', 'För att sten var billigare än papper', 'För att han inte kunde skriva', 'För att gudarna skulle läsa dem'],
     'Han lät hugga in sina edikt i sten och i höga pelare, så att alla skulle känna till hans regler om fred och respekt för livet.', 'アショーカ{王|おう}は、{誰|だれ}もが{平和|へいわ}と{命|いのち}の{尊重|そんちょう}についての{決|き}まりを{知|し}ることができるように、{勅令|ちょくれい}を{石|いし}や{柱|はしら}に{刻|きざ}ませました。'),
  tf('q5', 'detail', 'Decimalsystemet med nollan utvecklades i Indien.', True,
     'Matematiker i Indien utvecklade då decimalsystemet med nollan, som senare kom till Europa genom arabiska länder.', 'ゼロを{使|つか}う{十進法|じっしんほう}は、インドの{数学者|すうがくしゃ}によって{発達|はったつ}しました。'),
 ])
conv = ('Ni pratar om Indiens gamla historia och dess betydelse i dag.',
 ['Vilka ord eller tankar från Indien har kommit till Japan genom buddhismen?', 'Vad tycker du om jainismens tanke att man aldrig får skada något levande?', 'Varför tror du att Ashoka ändrade sig efter kriget?', 'Hur skulle matematiken se ut utan nollan?'])
fd(326, 'antikens-indiska-riken', 'Antikens indiska riken', '{古代|こだい}インドの{王国|おうこく}',
   'Lär dig berätta om Indiens historia från tiden efter Indusdalen till Guptariket, och om de religioner och texter som växte fram där. Du kan också förklara på svenska vad Indien har gett resten av världen.',
   'インダス{文明|ぶんめい}の{後|あと}からグプタ{朝|ちょう}までのインドの{歴史|れきし}と、そこで{生|う}まれた{宗教|しゅうきょう}や{文書|ぶんしょ}について{説明|せつめい}できるようになります。また、インドが{世界|せかい}にもたらしたものを、スウェーデン{語|ご}で{話|はな}せるようになります。',
   'C1', reading, conv, tags=['historia', 'Indien', 'religion'])
