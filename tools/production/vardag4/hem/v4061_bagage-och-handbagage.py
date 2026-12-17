import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.matkupong.1', explanation={
    'sv': 'Om ett tåg är kraftigt försenat kan företaget som kör tågen ge resenärerna matkuponger. Det är lappar eller koder som man kan använda för att köpa mat och dryck, till exempel i tågets kafé eller på stationen. Ordet kupong betyder en lapp som är värd pengar.',
    'ja': '{列車|れっしゃ}が{大幅|おおはば}に{遅|おく}れると、{鉄道|てつどう}{会社|がいしゃ}が{乗客|じょうきゃく}に「matkupong」を{配|くば}ることがあります。{列車|れっしゃ}のカフェや{駅|えき}などで{食|た}べ{物|もの}や{飲|の}み{物|もの}を{買|か}うのに{使|つか}える{券|けん}やコードです。「kupong」はお{金|かね}の{価値|かち}がある{券|けん}という{意味|いみ}です。'})
reading = ('Var är väskan?', [
 'Takeshi ska flyga från Göteborg till Tokyo via Helsingfors för att hälsa på sina föräldrar. Kvällen innan skriver han en packlista. Han packar en stor resväska och en liten kabinväska som han ska ha med sig i kabinen.',
 'Tandkrämen och schampot lägger han i en vätskepåse, så att det går snabbt i säkerhetskontrollen. På flygplatsen lämnar han in den stora väskan och får ett bagagekvitto. – Spara det tills du har fått din väska, säger kvinnan vid disken.',
 'Flyget till Helsingfors är försenat i tre timmar. Alla passagerare får en matkupong, och Takeshi köper en smörgås och en kaffe. Till sist hinner han med det andra planet.',
 'I Tokyo går han till bagageutlämningen och tar en bagagevagn. Han står länge vid bagagebandet. Väska efter väska kommer, men inte hans. Till sist är bandet tomt.',
 'Takeshi går till disken för försvunnet bagage. Han visar sitt bagagekvitto, och personalen hittar väskan i datorn. Den ligger kvar i Helsingfors. – Den kommer med nästa flyg, och vi kör den hem till dig i morgon, säger mannen.'],
 [ch('q1', 'detail', 'Vad gör Takeshi kvällen innan resan?', ['Han skriver en packlista.', 'Han köper en ny väska.', 'Han lämnar in väskan.', 'Han ringer flygbolaget.'],
     'Kvällen innan skriver han en packlista.', '{出発|しゅっぱつ}の{前|まえ}の{晩|ばん}に、{持|も}ち{物|もの}リストを{書|か}きます。'),
  ch('q2', 'usage', 'Varför lägger Takeshi tandkrämen i en vätskepåse?', ['Så att det går snabbt i säkerhetskontrollen', 'Så att den inte blir kall', 'Så att den får plats i den stora väskan', 'Så att han kan köpa mer'],
     'Tandkrämen och schampot lägger han i en vätskepåse, så att det går snabbt i säkerhetskontrollen.', '{液体|えきたい}を{透明|とうめい}な{袋|ふくろ}に{入|い}れておくと、{保安検査|ほあんけんさ}が{早|はや}く{済|す}みます。'),
  tf('q3', 'inference', 'Passagerarna får matkuponger eftersom flyget är försenat.', True,
     'Flyget till Helsingfors är försenat i tre timmar.', '{飛行機|ひこうき}が3{時間|じかん}{遅|おく}れたので、{食事|しょくじ}{券|けん}がもらえました。'),
  tf('q4', 'detail', 'Takeshis väska kommer på bagagebandet i Tokyo.', False,
     'Väska efter väska kommer, men inte hans.', 'スーツケースはターンテーブルに{出|で}てきませんでした。'),
  ch('q5', 'detail', 'Var är Takeshis väska?', ['I Helsingfors', 'I Göteborg', 'I kabinen', 'Hemma hos hans föräldrar'],
     'Den ligger kvar i Helsingfors.', 'スーツケースはヘルシンキに{残|のこ}っています。')])
conv = ('Ni pratar om att packa och om bagage på resor.',
 ['Skriver du en packlista innan du reser?', 'Reser du helst med bara en kabinväska eller med stor väska?',
  'Har ditt bagage någon gång försvunnit? Vad hände?', 'Vad har du alltid med dig i handbagaget?'])
v4(61, 'bagage-och-handbagage', 'Bagage och handbagage', '{手荷物|てにもつ}と{機内|きない}{持|も}ち{込|こ}み{手荷物|てにもつ}',
   'Lär dig packa inför en flygresa och klara dig på flygplatsen om bagaget inte kommer fram.',
   '{飛行機|ひこうき}の{旅|たび}の{準備|じゅんび}をし、{荷物|にもつ}が{届|とど}かないときに{空港|くうこう}で{対応|たいおう}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'resa', 'flyg'])
