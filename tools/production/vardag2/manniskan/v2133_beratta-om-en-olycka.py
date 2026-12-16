import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.inblandad.1', usageNote={'sv': 'Inblandad säger vem som var med, medan trafikolycka säger vad som hände.',
    'ja': '「inblandad」は{誰|だれ}が{関|かか}わったかを{表|あらわ}し、「trafikolycka（{交通事故|こうつうじこ}）」は{何|なに}が{起|お}きたかを{表|あらわ}します。'},
    synonyms=[{'senseId': 's.olycksplats.1', 'relation': 'near'}])
fix('s.allvarligt-skadad.1', explanation={'sv': 'Allvarligt skadad betyder att skadan är stor och kan vara farlig, till exempel ett ben som har gått av eller en svår blödning. Polisen och nyheterna använder ofta uttrycket. Motsatsen är lindrigt skadad.',
    'ja': '「allvarligt skadad」は、{骨折|こっせつ}やひどい{出血|しゅっけつ}など、けがが{大|おお}きく{危険|きけん}かもしれないという{意味|いみ}です。{警察|けいさつ}やニュースがよく{使|つか}う{表現|ひょうげん}です。{反対|はんたい}は「lindrigt skadad（{軽傷|けいしょう}の）」です。'})

reading = ('Ett samtal till 112', [
 'Det är en mörk kväll i november. Oskar kör hem från jobbet när han ser en bil som har kört av vägen. Det har varit en trafikolycka. Ingen annan bil verkar vara med, så det är nog en singelolycka.',
 'Oskar stannar och ringer 112. Han försöker vara lugn. – Hur många är inblandade? frågar kvinnan i telefonen. – En bil och en förare, säger Oskar.',
 'Han går fram till bilen. Föraren, en äldre man, sitter fastklämd, för dörren går inte att öppna. Mannen har ont i benet och kan ha en klämskada. Men han kan prata och svarar på frågor.',
 'En cyklist som har stannat säger att hon såg en man bli påkörd här förra vintern. – Då var han allvarligt skadad, säger hon. Kvinnan i telefonen säger att ambulansen kommer om tio minuter.',
 'Ambulansen och räddningstjänsten kommer snabbt. De får ut mannen ur bilen. Dagen efter läser Oskar i tidningen att föraren bara är lindrigt skadad och att skadorna inte är livshotande. Samma dag hör han att hans egen mamma har haft en fallolycka i trappan, men hon mår bra.',
 ], [
  ch('q1', 'detail', 'Vad ser Oskar på vägen hem?', ['En bil som har kört av vägen', 'En brand', 'En katt på vägen', 'Ett tåg som har stannat'],
     'Oskar kör hem från jobbet när han ser en bil som har kört av vägen.', 'オスカルは{帰|かえ}り{道|みち}で、{道|みち}から{外|はず}れた{車|くるま}を{見|み}ます。'),
  ch('q2', 'usage', 'Varför tror Oskar att det är en singelolycka?', ['Ingen annan bil verkar vara med.', 'Föraren säger det.', 'Det är mörkt.', 'Bilen är ny.'],
     'Ingen annan bil verkar vara med, så det är nog en singelolycka.', 'ほかの{車|くるま}が{関|かか}わっていないようなので、{単独事故|たんどくじこ}だと{思|おも}います。'),
  tf('q3', 'detail', 'Föraren kan ta sig ut ur bilen själv.', False,
     'Föraren, en äldre man, sitter fastklämd, för dörren går inte att öppna.', 'ドアが{開|あ}かないので、{運転手|うんてんしゅ}は{挟|はさ}まれて{出|で}られません。'),
  ch('q4', 'detail', 'När kommer ambulansen, enligt kvinnan i telefonen?', ['Om tio minuter', 'Om en timme', 'Nästa dag', 'Om två minuter'],
     'Kvinnan i telefonen säger att ambulansen kommer om tio minuter.', '{救急車|きゅうきゅうしゃ}は10{分|ぷん}で{来|き}ます。'),
  tf('q5', 'inference', 'Föraren kommer troligen att bli frisk igen.', True,
     'Dagen efter läser Oskar i tidningen att föraren bara är lindrigt skadad och att skadorna inte är livshotande.', '{運転手|うんてんしゅ}のけがは{軽|かる}く、{命|いのち}にかかわるものではありません。'),
 ])
conv = ('Ni pratar om olyckor och om vad man gör om man ser en.',
 ['Vad gör du först om du ser en olycka?', 'Vilket nummer ringer man i Sverige och i Japan när det har hänt en olycka?', 'Vad är viktigt att berätta när man ringer?', 'Hur kan man undvika fallolyckor hemma?'])
v2(133, 'beratta-om-en-olycka', 'Berätta om en olycka', '{事故|じこ}について{説明|せつめい}する',
   'Lär dig beskriva en olycka när du ringer efter hjälp: vad som har hänt, vilka som är med och hur svåra skadorna är.',
   '{助|たす}けを{呼|よ}ぶ{電話|でんわ}で、{何|なに}が{起|お}きたか、{誰|だれ}が{関|かか}わっているか、けががどのくらいひどいかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['vardag', 'olyckor', 'hälsa'])
