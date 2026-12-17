import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från ljus till frö', [
 'Växter behöver ljus för att leva. I bladen tar de hjälp av solens energi för att göra socker av vatten och koldioxid. Det kallas fotosyntes. Samtidigt avger växterna syre. Det syret är livsviktigt för oss och för nästan alla andra djur.',
 'Eftersom ljuset är så viktigt, brukar växter vända sig mot ljuset. En kruka i ett fönster lutar efter några dagar mot glaset. Det beror på att cellerna på den mörka sidan av stjälken växer snabbare än på den ljusa. Om en växt får ljusbrist, blir den blek och lång och får tunna stjälkar. Det händer ofta med plantor som man sår inomhus tidigt på våren.',
 'När växten har fått tillräckligt med energi, börjar den förbereda sig för att föröka sig. Först syns en blomknopp. Sedan öppnar den sig, och blomningen börjar. Varje art har sin blomningstid. I Stockholm brukar körsbärsträden i Kungsträdgården stå i blom i april eller maj. Då kommer många människor för att titta, ungefär som i Japan.',
 'Blommornas färger och dofter lockar insekter. När ett bi letar efter nektar, fastnar pollen på dess kropp. Pollenet följer med till nästa blomma. Om det hamnar på rätt ställe, kan det befrukta blomman.',
 'Vid befruktningen blir två celler en enda. Ur den cellen börjar ett frö växa, och runt fröet bildas ofta en frukt. Utan bin och andra insekter skulle många av våra frukter och bär inte finnas.'],
 [ch('q1', 'detail', 'Vad avger växterna vid fotosyntesen?', ['Syre', 'Koldioxid', 'Socker', 'Vatten'],
     'Samtidigt avger växterna syre.', '{同時|どうじ}に、{植物|しょくぶつ}は{酸素|さんそ}を{出|だ}します。'),
  ch('q2', 'usage', 'Varför lutar en växt i ett fönster mot glaset?', ['Cellerna på den mörka sidan växer snabbare', 'Den får för mycket vatten', 'Den är för tung', 'Den har ljusbrist på den ljusa sidan'],
     'Det beror på att cellerna på den mörka sidan av stjälken växer snabbare än på den ljusa.', '{茎|くき}の{暗|くら}い{側|がわ}の{細胞|さいぼう}が{明|あか}るい{側|がわ}より{速|はや}く{成長|せいちょう}するからです。'),
  tf('q3', 'inference', 'En planta med ljusbrist blir kort och mörkgrön.', False,
     'Om en växt får ljusbrist, blir den blek och lång och får tunna stjälkar.', '{光|ひかり}が{足|た}りない{植物|しょくぶつ}は、{色|いろ}が{薄|うす}く{長|なが}くなり、{茎|くき}が{細|ほそ}くなります。'),
  tf('q4', 'detail', 'Körsbärsträden i Kungsträdgården står i blom på hösten.', False,
     'I Stockholm brukar körsbärsträden i Kungsträdgården stå i blom i april eller maj.', 'ストックホルムのクングストレードゴーデンの{桜|さくら}は、4{月|がつ}か5{月|がつ}に{咲|さ}きます。'),
  ch('q5', 'inference', 'Varför är bin viktiga för frukterna?', ['De för pollen mellan blommorna', 'De äter skadliga insekter', 'De avger syre', 'De gör blommorna större'],
     'Pollenet följer med till nästa blomma.', 'ハチの{体|からだ}についた{花粉|かふん}は{次|つぎ}の{花|はな}へ{運|はこ}ばれ、{受粉|じゅふん}につながります。')])
conv = ('Ni pratar om växter, blommor och om att titta på blommor på våren.',
 ['Har du växter hemma? Var står de, och hur mycket ljus får de?', 'Vilken blomningstid ser du mest fram emot?',
  'Hur firar man hanami i Japan? Finns det något liknande i Sverige?', 'Vad skulle hända om bina försvann?'])
fd(530, 'ljus-och-blomning', 'Ljus och blomning', '{光|ひかり}と{開花|かいか}',
   'Lär dig förklara varför växter behöver ljus, hur de reagerar på det och hur blomning och befruktning leder till frön och frukter.',
   '{植物|しょくぶつ}がなぜ{光|ひかり}を{必要|ひつよう}とし、どう{反応|はんのう}するか、そして{開花|かいか}と{受精|じゅせい}がどのように{種|たね}や{果実|かじつ}につながるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'växter'])
