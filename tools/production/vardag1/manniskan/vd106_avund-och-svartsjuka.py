import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.grön-av-avund.1', synonyms=[{'senseId': 's.avundas.1', 'relation': 'near'}], usageNote={
    'sv': 'Grön av avund är ett vardagligt och ofta skämtsamt uttryck. Missunnsam är den som inte vill att andra ska ha det bra.',
    'ja': '「grön av avund」はくだけた、よく{冗談|じょうだん}まじりに{使|つか}う{表現|ひょうげん}です。「missunnsam」はほかの{人|ひと}の{幸|しあわ}せを{喜|よろこ}べない{人|ひと}のことです。'})
fix('s.missunnsam.1', synonyms=[{'senseId': 's.avundas.1', 'relation': 'near'}], usageNote={
    'sv': 'Missunnsam är starkare än avundsjuk. Grön av avund är ett vardagligt uttryck för stark avund.',
    'ja': '「missunnsam」は「avundsjuk」より{強|つよ}い{言葉|ことば}です。「grön av avund」は{強|つよ}いねたみを{表|あらわ}すくだけた{言|い}い{方|かた}です。'})
reading = ('Avund och svartsjuka', [
 'Jonas kollega Johan har fått en ny bil och ett större hus, och nu har han också fått ett bättre jobb. Johan brukar skryta om allt han har. Jonas känner avund. Han är avundsjuk på Johan, fast han inte vill vara det.',
 'Han berättar för sin vän Aiko. – Jag är grön av avund, säger han. Jonas vet att det inte är bra att jämföra sig med andra, men det är svårt att låta bli.',
 '– Du ska inte vara missunnsam, säger Aiko. Försök att unna honom det. Du har också mycket som han inte har. Jonas vet att hon har rätt.',
 'Samma vecka berättar Sara om sin svartsjuka pojkvän. Hans svartsjuka gör henne trött. När hon pratar med andra män tror han att hon tycker mer om dem än om honom.',
 '– Jag är kär i honom, säger Sara. Jag vill inte ha någon annan. Aiko tycker att Sara ska prata med honom. Det är lätt att vara avundsjuk på andra eller rädd att förlora någon, tänker Aiko, men ingen blir lycklig av det.'],
 [ch('q1', 'detail', 'Vad brukar Johan göra?', ['Skryta om allt han har', 'Hjälpa Jonas', 'Komma sent', 'Prata om sin familj'],
     'Johan brukar skryta om allt han har.', 'ヨハンはいつも{持|も}っているものを{自慢|じまん}します。'),
  tf('q2', 'detail', 'Jonas vill gärna vara avundsjuk på Johan.', False,
     'Han är avundsjuk på Johan, fast han inte vill vara det.', 'ヨナスはうらやましく{思|おも}いたくないのに、そう{感|かん}じてしまいます。'),
  ch('q3', 'usage', 'Aiko säger: ”Försök att unna honom det.” Vad menar hon?', ['Var glad för att Johan har det bra', 'Ta det som Johan har', 'Prata inte med Johan', 'Köp samma sak som Johan'],
     'Försök att unna honom det.', '「unna」は、{人|ひと}がよいものを{得|え}たことを{一緒|いっしょ}に{喜|よろこ}ぶという{意味|いみ}です。'),
  ch('q4', 'detail', 'Vad tror Saras pojkvän när hon pratar med andra män?', ['Att hon tycker mer om dem än om honom', 'Att hon är trött', 'Att hon är sjuk', 'Att hon är arg'],
     'När hon pratar med andra män tror han att hon tycker mer om dem än om honom.', 'サラがほかの{男性|だんせい}と{話|はな}すと、{彼|かれ}は{彼女|かのじょ}が{自分|じぶん}よりその{人|ひと}たちを{好|す}きなのだと{思|おも}います。'),
  tf('q5', 'inference', 'Saras pojkvän har ett bra skäl att vara svartsjuk.', False,
     'Jag vill inte ha någon annan.', 'サラはほかの{人|ひと}を{求|もと}めていないので、{彼|かれ}がやきもちを{焼|や}く{理由|りゆう}はありません。')])
conv = ('Ni pratar om avund och svartsjuka.',
 ['Vad blir du avundsjuk på?', 'Är det vanligt att skryta i Japan?', 'Hur kan man sluta jämföra sig med andra?', 'Vad unnar du dig när du har haft en jobbig vecka?'])
vd(106, 'avund-och-svartsjuka', 'Avund och svartsjuka', 'ねたみと{嫉妬|しっと}',
   'Lär dig prata om avund och svartsjuka, säga att du unnar någon något och beskriva känslor i ett förhållande.',
   'ねたみややきもちについて{話|はな}し、{人|ひと}の{幸運|こううん}を{喜|よろこ}ぶ{気持|きも}ちを{伝|つた}え、{恋愛|れんあい}の{気持|きも}ちを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['känslor', 'avund'])
