import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.dödsannons.1', defSv='En kort text i tidningen där familjen berättar att någon har dött.',
    defJa='{誰|だれ}かが{亡|な}くなったことを、{家族|かぞく}が{新聞|しんぶん}で{知|し}らせる{短|みじか}い{文|ぶん}。',
    examples=[{'sv': 'Jag läste i dödsannonsen att han hade gått bort.', 'ja': '{死亡広告|しぼうこうこく}で、{彼|かれ}が{亡|な}くなったことを{知|し}りました。'}],
    usageNote={'sv': 'En svensk dödsannons har ofta ett kors, namnen på de närmaste och några fina rader.',
               'ja': 'スウェーデンの{死亡広告|しぼうこうこく}には、よく{十字架|じゅうじか}と、{近|ちか}しい{人|ひと}たちの{名前|なまえ}と、{心|こころ}のこもった{数行|すうぎょう}の{言葉|ことば}が{載|の}っています。'})
fix('s.begravningsbyrå.1', defSv='Ett företag som hjälper familjen att planera allt när någon har dött.',
    defJa='{誰|だれ}かが{亡|な}くなったとき、{家族|かぞく}がすべての{準備|じゅんび}をするのを{手伝|てつだ}う{会社|かいしゃ}。')
fix('s.kremera.1', examples=[
    {'sv': 'Hon ville bli kremerad efter sin död.', 'ja': '{彼女|かのじょ}は{死後|しご}、{火葬|かそう}されることを{望|のぞ}んでいました。'},
    {'sv': 'Morfar kremerades en vecka efter att han hade gått bort.', 'ja': '{祖父|そふ}は{亡|な}くなってから1{週間後|しゅうかんご}に{火葬|かそう}されました。'}],
    explanation={'sv': 'I Sverige blir de flesta som dör kremerade, ungefär åtta av tio. Man bränner kroppen i kistan, och sedan tar man vara på askan. Andra väljer att ligga i en kista i jorden.',
                 'ja': 'スウェーデンでは、{亡|な}くなる{人|ひと}の{大半|たいはん}（およそ10{人|にん}に8{人|にん}）が{火葬|かそう}されます。{体|からだ}を{棺|ひつぎ}ごと{焼|や}き、{遺灰|いはい}を{大切|たいせつ}に{保管|ほかん}します。{棺|ひつぎ}のまま{土|つち}に{埋葬|まいそう}されることを{選|えら}ぶ{人|ひと}もいます。'})
fix('s.kyrkogård.1', defSv='Ett område, ofta runt en kyrka, där man lägger de döda i jorden.',
    defJa='たいてい{教会|きょうかい}の{周|まわ}りにある、{亡|な}くなった{人|ひと}を{土|つち}に{埋|う}める{場所|ばしょ}。')
reading = ('Farväl till farmor', [
 'Saras farmor Inga gick bort i oktober. Hon var nittiotvå år och somnade in lugnt en natt. Sara och hennes pappa är de närmaste efterlevande.',
 'Familjen satte in en dödsannons i tidningen. En begravningsbyrå hjälpte dem att planera allt. De valde en vit kista, eftersom farmor alltid hade tyckt om vitt.',
 'Alla tog farväl av farmor i den gamla kyrkan. Där var det mycket blommor och vacker musik. Efteråt blev farmor kremerad. Några veckor senare lade familjen hennes aska i jorden på kyrkogården, bredvid farfar.',
 'Efter mötet i kyrkan drack alla kaffe och åt smörgåsar. Saras pappa läste en text som han hade skrivit själv. Många kom fram till Sara och höll om henne.',
 'I början av november går många svenskar till kyrkogården. Då brukar Sara tända ett ljus för farmor och farfar. Hela kyrkogården lyser i mörkret.'],
 [ch('q1', 'detail', 'Hur gammal var farmor Inga?', ['Nittiotvå år', 'Åttio år', 'Sjuttio år', 'Hundra år'],
     'Hon var nittiotvå år och somnade in lugnt en natt.', '92{歳|さい}でした。'),
  ch('q2', 'usage', 'Vad betyder det att farmor ”somnade in”?', ['Hon dog lugnt', 'Hon sov länge på morgonen', 'Hon blev sjuk', 'Hon flyttade'],
     'Hon var nittiotvå år och somnade in lugnt en natt.', '「somna in」は、{眠|ねむ}るように{静|しず}かに{亡|な}くなるという{意味|いみ}です。'),
  tf('q3', 'detail', 'Familjen valde en svart kista.', False,
     'De valde en vit kista, eftersom farmor alltid hade tyckt om vitt.', '{祖母|そぼ}が{白|しろ}を{好|す}きだったので、{家族|かぞく}は{白|しろ}い{棺|ひつぎ}を{選|えら}びました。'),
  ch('q4', 'inference', 'Varför finns farmors aska på kyrkogården?', ['Hon blev kremerad', 'Det brann i kyrkan', 'Sara tände ett ljus', 'Farfar ville det'],
     'Efteråt blev farmor kremerad.', '{祖母|そぼ}は{火葬|かそう}されたので、{遺灰|いはい}が{墓地|ぼち}に{埋|う}められています。'),
  tf('q5', 'detail', 'Många svenskar går till kyrkogården i början av november.', True,
     'I början av november går många svenskar till kyrkogården.', '11{月|がつ}の{初|はじ}めに、{多|おお}くのスウェーデン{人|じん}が{墓地|ぼち}へ{行|い}きます。')])
conv = ('Ni pratar om hur man tar farväl när någon har gått bort, i Sverige och i Japan.',
 ['Hur tar man farväl av en död person i Japan?', 'Är det vanligt att kremera i Japan och i Sverige?', 'Vad säger man till en vän när någon i familjen har gått bort?', 'Brukar du tända ljus för någon som har dött?'])
vd(90, 'nar-nagon-gar-bort', 'När någon går bort', '{誰|だれ}かが{亡|な}くなったとき',
   'Lär dig prata om döden på ett lugnt och snällt sätt och berätta vad familjen gör när någon har dött.',
   '{死|し}についておだやかに、やさしく{話|はな}し、{誰|だれ}かが{亡|な}くなったときに{家族|かぞく}が{何|なに}をするかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['döden', 'familj'])
