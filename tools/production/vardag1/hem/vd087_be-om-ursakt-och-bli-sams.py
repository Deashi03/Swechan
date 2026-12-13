import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.be-om-ursäkt.1', examples=[{'sv': 'Han bad om ursäkt för att han kom sent.', 'ja': '{彼|かれ}は{遅|おく}れて{来|き}たことを{謝|あやま}りました。'}])
fix('s.beklaga.1', examples=[{'sv': 'Vi beklagar att ni har fått vänta.', 'ja': 'お{待|ま}たせして{申|もう}し{訳|わけ}ございません。'},
                             {'sv': 'Vi beklagar att tåget är sent.', 'ja': '{電車|でんしゃ}が{遅|おく}れていることをお{詫|わ}びします。'}],
    explanation={'sv': 'Att beklaga betyder att man säger att man tycker att något är synd, ofta som en artig ursäkt från ett företag: ”Vi beklagar att ni har fått vänta.” Man kan också beklaga sig, alltså klaga.',
                 'ja': '「beklaga」は、{何|なに}かを{残念|ざんねん}に{思|おも}うと{言|い}うことで、{会社|かいしゃ}のていねいなお{詫|わ}びとしてよく「お{待|ま}たせして{申|もう}し{訳|わけ}ありません」のように{使|つか}います。「beklaga sig」は{不満|ふまん}を{言|い}うという{意味|いみ}です。'})
fix('s.sams.1', defSv='Som inte är arga på varandra längre.', defJa='もうお{互|たが}いに{怒|おこ}っていない。')
fix('s.turligt-nog.1', examples=[{'sv': 'Turligt nog låg nyckeln kvar.', 'ja': '{幸|さいわ}いカギは{残|のこ}っていました。'}])
reading = ('Jackan på bussen', [
 'Ida lånade sin syster Emmas nya jacka, men hon tappade bort den på bussen. Emma blev mycket arg. – Du är så slarvig med andras saker! sa hon.',
 'Ida försökte först hitta en ursäkt. – Det var så mycket folk på bussen, sa hon. Men hon förstod att det inte var en bra ursäkt. Hon bad om ursäkt, men Emma ville inte prata med henne.',
 'Ida ringde till företaget som kör bussarna. En kvinna svarade: – Vi beklagar, men ingen har lämnat in en jacka än. Då satte Ida upp en lapp i trappan: ”Har du hittat en jacka på buss 4? Du får en belöning!”',
 'Två dagar senare ringde en man. Turligt nog hade han hittat jackan under en stol längst bak i bussen. Ida gav honom en stor bit choklad som belöning.',
 'Sedan gick hon till Emma med jackan. – Jag vill be om förlåtelse. Jag menar det på allvar. Emma log. – Jag förlåter dig. Nu är de sams igen, men Ida lånar nog inte jackan fler gånger.'],
 [ch('q1', 'detail', 'Varför blev Emma arg?', ['Ida tappade bort hennes jacka.', 'Ida kom för sent hem.', 'Ida tog hennes plats på bussen.', 'Ida glömde ringa henne.'],
     'Ida lånade sin syster Emmas nya jacka, men hon tappade bort den på bussen.', 'イーダは{姉|あね}のエマの{新|あたら}しいジャケットを{借|か}りて、バスでなくしてしまいました。'),
  tf('q2', 'inference', 'Ida tyckte själv att hennes första ursäkt var bra.', False,
     'Men hon förstod att det inte var en bra ursäkt.', 'イーダ{自身|じしん}も、それはいい{言|い}い{訳|わけ}ではないとわかっていました。'),
  ch('q3', 'usage', 'Kvinnan på företaget säger ”Vi beklagar”. Hur låter det?', ['Artigt och lite formellt', 'Argt', 'Som ett skämt', 'Mycket glatt'],
     '– Vi beklagar, men ingen har lämnat in en jacka än.', '「Vi beklagar」は{会社|かいしゃ}などが{使|つか}う、ていねいで{改|あらた}まったお{詫|わ}びの{言|い}い{方|かた}です。'),
  ch('q4', 'detail', 'Vad fick mannen som hittade jackan?', ['Choklad', 'Pengar', 'En ny jacka', 'Ingenting'],
     'Ida gav honom en stor bit choklad som belöning.', 'イーダはお{礼|れい}として{大|おお}きなチョコレートをあげました。'),
  tf('q5', 'detail', 'Emma förlåter Ida till sist.', True,
     '– Jag förlåter dig.', 'エマは「{許|ゆる}してあげる」と{言|い}い、{二人|ふたり}は{仲直|なかなお}りします。')])
conv = ('Ni pratar om att göra fel, be om ursäkt och bli sams igen.',
 ['Hur ber man om ursäkt i Japan? Är det annorlunda än i Sverige?', 'Har du tappat bort något som du har lånat? Vad hände?',
  'Är det lätt för dig att förlåta någon?', 'Vad säger ett företag när något har gått fel för en kund?'])
vd(87, 'be-om-ursakt-och-bli-sams', 'Be om ursäkt och bli sams', '{謝|あやま}って{仲直|なかなお}りする',
   'Lär dig be om ursäkt på olika sätt, svara när någon ber dig om förlåtelse och berätta hur ni blev sams igen.',
   'いろいろな{言|い}い{方|かた}で{謝|あやま}り、{許|ゆる}しを{求|もと}められたときに{答|こた}え、どうやって{仲直|なかなお}りしたかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'problem', 'artighet'])
