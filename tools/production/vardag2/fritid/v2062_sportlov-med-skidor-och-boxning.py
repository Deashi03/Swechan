import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.regelbrott.1',
    examples=[{'sv': 'Att slå med huvudet är ett regelbrott i boxning.', 'ja': 'ボクシングで{頭|あたま}を{使|つか}って{打|う}つのは{反則|はんそく}です。'},
              {'sv': 'Domaren såg inte regelbrottet.', 'ja': '{審判|しんぱん}はその{反則|はんそく}を{見|み}ていませんでした。'}],
    explanation={'sv': 'Ett regelbrott är när någon bryter mot reglerna i en sport eller ett spel. Ett litet regelbrott ger en varning, och ett allvarligt kan göra att man inte får vara med längre. Ordet används också utanför sporten, till exempel om regler på en arbetsplats.',
                 'ja': '「regelbrott」は、スポーツやゲームでルールを{破|やぶ}ることです。{小|ちい}さな{反則|はんそく}なら{警告|けいこく}を{受|う}け、{重|おも}い{反則|はんそく}なら{試合|しあい}に{出|で}られなくなることもあります。スポーツ{以外|いがい}でも、{職場|しょくば}の{規則|きそく}などについて{使|つか}います。'})
fix('s.diskvalificera.1', examples=[
    {'sv': 'Domaren diskvalificerade boxaren efter flera regelbrott.', 'ja': '{審判|しんぱん}は{何度|なんど}も{反則|はんそく}をしたボクサーを{失格|しっかく}にしました。'},
    {'sv': 'Hon blev diskvalificerad för att hon kom för sent till starten.', 'ja': '{彼女|かのじょ}はスタートに{遅|おく}れたので{失格|しっかく}になりました。'}])

reading = ('Sportlov i Åre', [
 'På sportlovet åker Aiko, Erik, Mia och Leo till Åre. Åre är en stor skidort i Jämtland, och där har man haft VM i alpin skidåkning tre gånger.',
 'Första morgonen hyr de skidor. Aiko köper också nya skidglasögon, för det blåser kallt på toppen. Leo går i skidskola varje förmiddag. Där lär han sig ploga, så att han kan åka långsamt och stanna.',
 'Mia vill hellre prova något nytt. På hotellet finns det boxning för unga varje eftermiddag. Tränaren börjar med fotarbete: små steg, och alltid ena foten framför den andra. Sedan får Mia öva att parera med armen och att ducka när tränaren slår mot henne med en mjuk handske.',
 'En kväll tittar familjen på en tävling i slalom på tv. En åkare missar en port och blir diskvalificerad. – Varför? frågar Leo. – Man måste åka runt alla portar, annars är det ett regelbrott, säger Erik.',
 'Segraren blir en ung svensk åkare, och Leo hoppar i soffan. – Nästa år ska jag också åka slalom, säger han. – Först måste du kunna ploga utan att ramla, skrattar Mia.',
 ], [
  ch('q1', 'detail', 'Vad lär sig Leo i skidskolan?', ['Att ploga', 'Att åka slalom', 'Att boxas', 'Att åka i de svåraste backarna'],
     'Där lär han sig ploga, så att han kan åka långsamt och stanna.', 'レオはスキースクールで、ゆっくり{滑|すべ}って{止|と}まれるようにボーゲンを{習|なら}います。'),
  ch('q2', 'usage', 'Varför köper Aiko skidglasögon?', ['För att det blåser kallt på toppen', 'För att hon ska gå i skidskola', 'För att hon har tappat sina glasögon', 'För att Leo vill ha dem'],
     'Aiko köper också nya skidglasögon, för det blåser kallt på toppen.', '{頂上|ちょうじょう}は{冷|つめ}たい{風|かぜ}が{吹|ふ}くので、アイコは{新|あたら}しいゴーグルを{買|か}います。'),
  ch('q3', 'detail', 'Vad börjar boxningen med?', ['Fotarbete', 'Att slå hårt', 'Att ducka', 'En match'],
     'Tränaren börjar med fotarbete: små steg, och alltid ena foten framför den andra.', 'コーチはまずフットワークから{始|はじ}めます。'),
  tf('q4', 'inference', 'Åkaren som missar en port får inte vara med i tävlingen längre.', True,
     'En åkare missar en port och blir diskvalificerad.', '{旗門|きもん}を{通|とお}らなかった{選手|せんしゅ}は{失格|しっかく}になります。'),
  tf('q5', 'detail', 'Segraren i slalom kommer från Japan.', False,
     'Segraren blir en ung svensk åkare, och Leo hoppar i soffan.', '{勝者|しょうしゃ}はスウェーデンの{若|わか}い{選手|せんしゅ}です。'),
 ])
conv = ('Ni pratar om sport på lovet och om regler i tävlingar.',
 ['Har du åkt skidor? Var och hur gick det?', 'Vilken sport skulle du vilja prova på ett lov?', 'Vad tycker du om att diskvalificera någon för ett litet regelbrott?', 'Vilka vintersporter är populära i Japan?'])
v2(62, 'sportlov-med-skidor-och-boxning', 'Sportlov med skidor och boxning', 'スキーとボクシングの{冬休|ふゆやす}み',
   'Lär dig berätta om att lära sig åka skidor och boxas, och förstå varför någon kan bli diskvalificerad i en tävling.',
   'スキーやボクシングを{習|なら}うことについて{話|はな}し、{試合|しあい}で{失格|しっかく}になる{理由|りゆう}がわかるようになります。',
   'B1', reading, conv, tags=['fritid', 'sport', 'skidor'])
