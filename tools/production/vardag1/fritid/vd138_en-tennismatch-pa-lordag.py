import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.slag.5', defSv='En stor strid i ett krig, mellan två länder eller grupper.',
    defJa='{戦争|せんそう}で、{二|ふた}つの{国|くに}やグループが{戦|たたか}う{大|おお}きな{戦|たたか}い。')
fix('s.serve.1', defSv='Det slag som startar spelet varje gång, till exempel i tennis och volleyboll.',
    defJa='テニスやバレーボールなどで、{毎回|まいかい}プレーを{始|はじ}める{最初|さいしょ}のショット。')
fix('s.dubbelfel.1', defSv='I tennis: fel på både första och andra serven, så att motspelaren vinner bollen.',
    defJa='テニスで、{一本目|いっぽんめ}と{二本目|にほんめ}のサーブを{両方|りょうほう}{失敗|しっぱい}して、{相手|あいて}にポイントが{入|はい}ること。')
fix('s.forehand.1', defSv='Ett slag där man slår bollen på samma sida som handen som håller racketen, med insidan av handen framåt.')
fix('s.volley.1', defSv='Ett slag där man träffar bollen i luften, innan den har nått marken.',
    defJa='ボールが{地面|じめん}に{落|お}ちる{前|まえ}に、{空中|くうちゅう}で{打|う}つショット。',
    examples=[{'sv': 'Hon gick fram till nätet och slog en volley.', 'ja': '{彼女|かのじょ}はネットに{出|で}て、ボレーを{打|う}ちました。'}])
reading = ('Tennis på lördag', [
 'Varje lördag spelar Johan tennis med sin kollega Per. De har bokat en tennisbana i en hall nära jobbet. Johan har köpt en ny racket och vill prova den.',
 'Per börjar med serven. Hans serve är snabb, och första bollen blir ett ess: Johan når den inte alls. – Bra slag! säger Johan.',
 'Sedan är det Johans tur att serva. Han är lite nervös med den nya racketen. Första serven går i nätet, och den andra går för långt. Det blir ett dubbelfel. – Det händer alla, säger Per.',
 'Johans bästa slag är hans forehand. Han slår hårt och långt, och Per måste springa mycket. Men Pers backhand är svag, så Johan försöker slå bollen till den sidan. Per håller racketen med två händer när han slår backhand.',
 'I slutet går Per fram till nätet och slår en volley innan bollen når marken. Johan hinner inte dit. Efter två timmar är de trötta men glada. – Samma tid nästa lördag? frågar Per.'],
 [ch('q1', 'detail', 'Vad hände när Per servade första gången?', ['Det blev ett ess', 'Bollen gick i nätet', 'Det blev ett dubbelfel', 'Johan slog en volley'],
     'Hans serve är snabb, och första bollen blir ett ess: Johan når den inte alls.', 'ペールのサーブは{速|はや}く、{最初|さいしょ}のボールはサービスエースになりました。ヨハンはまったく{届|とど}きませんでした。'),
  ch('q2', 'usage', 'Varför blir det ett dubbelfel för Johan?', ['Båda serverna blir fel', 'Han tappar racketen', 'Per slår en volley', 'Bollen går till Pers backhand'],
     'Första serven går i nätet, och den andra går för långt.', '{一本目|いっぽんめ}のサーブはネットにかかり、{二本目|にほんめ}は{長|なが}すぎました。{両方|りょうほう}{失敗|しっぱい}するとダブルフォルトです。'),
  ch('q3', 'inference', 'Varför slår Johan bollen till Pers backhand?', ['Pers backhand är svag', 'Per står vid nätet', 'Johan vill vara snäll', 'Pers forehand är svag'],
     'Men Pers backhand är svag, så Johan försöker slå bollen till den sidan.', 'ペールのバックハンドは{弱|よわ}いので、ヨハンはそちら{側|がわ}にボールを{打|う}とうとします。'),
  tf('q4', 'detail', 'Johan och Per spelar på en tennisbana nära jobbet.', True,
     'De har bokat en tennisbana i en hall nära jobbet.', '{二人|ふたり}は{職場|しょくば}の{近|ちか}くの{室内|しつない}テニスコートを{予約|よやく}しています。'),
  tf('q5', 'inference', 'Per vill spela tennis med Johan igen.', True,
     '– Samma tid nästa lördag? frågar Per.', 'ペールは「{来週|らいしゅう}の{土曜日|どようび}も{同|おな}じ{時間|じかん}に？」と{聞|き}いているので、また{一緒|いっしょ}にしたいと{思|おも}っています。')])
conv = ('Ni pratar om tennis och andra sporter med racket.',
 ['Har du spelat tennis? Var spelade du?', 'Vilket slag är svårast för dig: forehand, backhand eller volley?',
  'Hur känns det när man gör ett dubbelfel?', 'Vilka sporter med racket är populära i Japan och i Sverige?'])
vd(138, 'en-tennismatch-pa-lordag', 'En tennismatch på lördag', '{土曜日|どようび}のテニスの{試合|しあい}',
   'Lär dig att prata om en tennismatch: beskriva olika slag, säga hur serven gick och berätta vad någon är bra eller mindre bra på.',
   'テニスの{試合|しあい}について{話|はな}し、いろいろな{打|う}ち{方|かた}を{説明|せつめい}し、サーブがどうだったか、{人|ひと}の{得意|とくい}なことや{苦手|にがて}なことを{伝|つた}えられるようになります。',
   'B1', reading, conv, tags=['fritid', 'sport', 'tennis'])
