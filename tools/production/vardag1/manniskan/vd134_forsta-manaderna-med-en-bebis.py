import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.amma.1', defSv='Ge ett litet barn mjölk från sin egen kropp.')
fix('s.sömnbrist.1', explanation={
    'sv': 'Sömnbrist betyder att man inte har sovit tillräckligt, till exempel efter flera korta nätter. Man blir trött, får svårt att tänka och blir lättare arg eller ledsen. Sömnbrist under lång tid är dåligt för hälsan. Vuxna behöver oftast sova mellan sju och nio timmar per natt.',
    'ja': '「sömnbrist」は、{短|みじか}い{夜|よる}が{何日|なんにち}も{続|つづ}いたあとなど、{十分|じゅうぶん}に{眠|ねむ}れていないことです。{疲|つか}れて、{考|かんが}えるのが{難|むずか}しくなり、{怒|おこ}りやすく{悲|かな}しくなりやすくなります。{長|なが}く{続|つづ}く{睡眠不足|すいみんぶそく}は{健康|けんこう}に{悪|わる}いです。{大人|おとな}はたいてい{一晩|ひとばん}に7〜9{時間|じかん}{眠|ねむ}る{必要|ひつよう}があります。'})
reading = ('Livet med Elin', [
 'Sara och Jonas har fått sitt första barn, en liten flicka som heter Elin. Elin är två månader, så hon är fortfarande ett spädbarn. Hon äter, sover och gråter, och föräldrarna gör nästan inget annat än att ta hand om henne.',
 'Sara ammar Elin många gånger om dagen. I början var amningen svår, men nu går det bra. Ibland får Jonas ge Elin mjölk i nappflaska, så att Sara kan sova några timmar. Efter maten håller han Elin mot axeln tills hon rapar.',
 'Sedan måste de byta blöja. Hemma har de ett skötbord i badrummet. Där ligger rena blöjor, kläder och en handduk. Elin tycker om att ligga på skötbordet och titta på lampan.',
 'Nätterna är svårast. Elin vaknar varannan timme, och både Sara och Jonas har sömnbrist. – Jag har glömt hur det känns att sova en hel natt, säger Jonas och skrattar trött.',
 'En dag kommer Saras mamma på besök med ett stort paket blöjor. – När Elin blir större kan hon få välling på kvällen, säger hon. Då sover hon kanske längre. Sara hoppas att mamma har rätt.'],
 [ch('q1', 'detail', 'Hur gammal är Elin?', ['Två månader', 'Ett år', 'Sex månader', 'Två veckor'],
     'Elin är två månader, så hon är fortfarande ett spädbarn.', 'エリンは{生後|せいご}2か{月|げつ}で、まだ{乳児|にゅうじ}です。'),
  tf('q2', 'detail', 'Jonas ger ibland Elin mjölk i nappflaska.', True,
     'Ibland får Jonas ge Elin mjölk i nappflaska, så att Sara kan sova några timmar.', 'サラが{何時間|なんじかん}か{眠|ねむ}れるように、ヨナスがときどき{哺乳瓶|ほにゅうびん}でミルクをあげます。'),
  ch('q3', 'usage', 'Var byter de blöja på Elin?', ['På skötbordet i badrummet', 'I sängen', 'I köket', 'På golvet i vardagsrummet'],
     'Hemma har de ett skötbord i badrummet.', 'バスルームのおむつ{交換台|こうかんだい}でおむつを{替|か}えます。'),
  ch('q4', 'inference', 'Varför har Sara och Jonas sömnbrist?', ['Elin vaknar ofta på natten', 'De arbetar sent', 'De har många gäster', 'Elin dricker välling'],
     'Elin vaknar varannan timme, och både Sara och Jonas har sömnbrist.', 'エリンが2{時間|じかん}おきに{目|め}を{覚|さ}ますので、{二人|ふたり}とも{睡眠不足|すいみんぶそく}です。'),
  tf('q5', 'inference', 'Elin dricker redan välling.', False,
     'När Elin blir större kan hon få välling på kvällen, säger hon.', 'ヴェリングは、エリンがもっと{大|おお}きくなってから{飲|の}むものです。')])
conv = ('Ni pratar om livet med ett litet barn.',
 ['Vad är det svåraste med de första månaderna med en bebis, tror du?', 'Hur kan föräldrar dela på arbetet när barnet är litet?',
  'Vad gör man i Japan när ett spädbarn inte vill sova?', 'Vad kan man ta med sig när man hälsar på en familj som har fått barn?'])
vd(134, 'forsta-manaderna-med-en-bebis', 'Första månaderna med en bebis', '{赤|あか}ちゃんとの{最初|さいしょ}の{数|すう}か{月|げつ}',
   'Lär dig berätta om vardagen med ett litet barn: hur barnet äter, hur man tar hand om det och hur det är att sova för lite.',
   '{小|ちい}さな{赤|あか}ちゃんとの{毎日|まいにち}について、{食事|しょくじ}やお{世話|せわ}のしかた、{睡眠不足|すいみんぶそく}のつらさを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['barn', 'familj', 'spädbarn'])
