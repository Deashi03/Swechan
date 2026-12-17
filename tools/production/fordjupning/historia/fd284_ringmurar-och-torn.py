import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Hur en borgmur försvarades', [
 'De äldsta borgarna i Sverige hade inga murar av sten. Man grävde en vallgrav och lade jorden i en hög bredvid, så att det blev en jordvall. Ovanpå jordvallen byggde man ofta en vägg av trä. Om vallgraven var vattenfylld blev det ännu svårare för fienden att komma fram.',
 'Senare byggde man ringmurar av sten, som gick runt hela borgen. Där två murar möttes stod ofta ett hörntorn. Hörnen var annars de svagaste delarna, eftersom fienden kunde komma nära där utan att bli sedd. Från hörntornet kunde försvararna se längs båda murarna.',
 'De första tornen var ofta fyrkantiga. Men ett fyrkantigt torn har hörn som fienden kan slå sönder, och därför byggde man senare rundtorn. Från ett rundtorn kan man dessutom se åt alla håll. Vid ingången stod ofta ett porttorn, eftersom porten var den svagaste delen av muren.',
 'Uppe på murkrönet gick en skyttegång, där soldaterna snabbt kunde gå från torn till torn. Den skyddades av ett bröstvärn, en låg mur som var ungefär så hög som bröstet. På bröstvärnet stod tinnar, höga bitar av sten med luckor emellan. Soldaterna kunde stå skyddade bakom en tinne och skjuta genom luckan bredvid.',
 'I tornen och murarna fanns också skottgluggar, höga och smala öppningar. Utifrån var de så smala att det var svårt att träffa dem med en pil, men på insidan var de bredare, så att den som sköt kunde se mycket.',
 ], [
  ch('q1', 'detail', 'Hur blev en jordvall till?', ['Man lade jorden från vallgraven i en hög bredvid', 'Man byggde den av sten', 'Man fyllde den med vatten', 'Man tog jord från åkrarna'],
     'Man grävde en vallgrav och lade jorden i en hög bredvid, så att det blev en jordvall.', '{堀|ほり}を{掘|ほ}り、その{土|つち}を{横|よこ}に{積|つ}み{上|あ}げると{土塁|どるい}ができました。'),
  ch('q2', 'detail', 'Varför byggde man rundtorn i stället för fyrkantiga torn?', ['Ett rundtorn har inga hörn som fienden kan slå sönder', 'Rundtorn var billigare', 'Rundtorn var högre', 'Rundtorn var lättare att bygga'],
     'Men ett fyrkantigt torn har hörn som fienden kan slå sönder, och därför byggde man senare rundtorn.', '{四角|しかく}い{塔|とう}には{敵|てき}が{壊|こわ}せる{角|かど}があるので、のちに{丸|まる}い{塔|とう}が{造|つく}られました。'),
  ch('q3', 'usage', 'Vad är ett bröstvärn?', ['En låg mur som skyddar den som står bakom', 'En smal öppning i muren', 'Ett torn vid porten', 'En gång uppe på muren'],
     'Den skyddades av ett bröstvärn, en låg mur som var ungefär så hög som bröstet.', '{胸壁|きょうへき}は、{胸|むね}ぐらいの{高|たか}さの{低|ひく}い{壁|かべ}です。'),
  tf('q4', 'detail', 'Skyttegången låg nere vid vallgraven.', False,
     'Uppe på murkrönet gick en skyttegång, där soldaterna snabbt kunde gå från torn till torn.', '{歩廊|ほろう}は{城壁|じょうへき}の{上|うえ}にあり、{兵士|へいし}はそこを{通|とお}って{塔|とう}から{塔|とう}へすばやく{移動|いどう}できました。'),
  tf('q5', 'inference', 'En skottglugg skyddade den som sköt inifrån.', True,
     'Utifrån var de så smala att det var svårt att träffa dem med en pil, men på insidan var de bredare, så att den som sköt kunde se mycket.', '{外|そと}からは{細|ほそ}くて{矢|や}が{当|あ}たりにくく、{内側|うちがわ}は{広|ひろ}いので、{射手|いて}はよく{見|み}ることができました。'),
 ])
conv = ('Ni pratar om hur man försvarade borgar och slott.',
 ['Vilka delar av en borg tycker du verkar mest effektiva för försvar?', 'Hur skiljer sig murar och torn på ett japanskt slott från en europeisk borg?', 'Har du sett tinnar eller skottgluggar på ett gammalt hus eller en kyrka?', 'Varför tror du att man slutade bygga borgar med höga murar?'])
fd(284, 'ringmurar-och-torn', 'Ringmurar och torn', '{城壁|じょうへき}と{塔|とう}',
   'Lär dig beskriva hur en medeltida borgmur och dess torn var byggda och hur de användes i försvaret. Du kan också förklara på svenska varför man byggde runda torn och smala öppningar.',
   '{中世|ちゅうせい}の{城壁|じょうへき}と{塔|とう}がどのように{造|つく}られ、{防御|ぼうぎょ}にどう{使|つか}われたかを{説明|せつめい}できるようになります。また、{丸|まる}い{塔|とう}や{細|ほそ}い{開口部|かいこうぶ}が{造|つく}られた{理由|りゆう}を、スウェーデン{語|ご}で{話|はな}せるようになります。',
   'C1', reading, conv, tags=['historia', 'medeltid', 'borgar'])
