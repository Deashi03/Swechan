import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Omar har ont i magen', [
 'En söndag vaknar Omar med magknip. Först tror han att det är maten från i går. Men under dagen blir det värre. Smärtan flyttar sig längst ner till höger i magen, och han mår illa.',
 'Hans sambo kör honom till sjukhuset. Läkaren känner på magen och tar prover. – Du har blindtarmsinflammation, säger hon. Vi måste operera bort blindtarmen i kväll.',
 'Efter operationen frågar Omar vad blindtarmen egentligen är. Läkaren ritar en bild. – Maten går först ner genom matstrupen till magsäcken. Där blandas den med syra. Sedan går den vidare till tarmen.',
 '– Först kommer tunntarmen. Den är ungefär sex meter lång, och där tar kroppen upp det mesta av näringen. Sedan kommer tjocktarmen, där kroppen tar upp vatten. Blindtarmen är en liten bit av tarmen som inte leder vidare. Det sista är ändtarmen.',
 '– Min pappa hade ont i magen i många år, säger Omar. Han hade magsår. – Det går att behandla med medicin i dag, svarar läkaren. Men din mage är frisk nu. Du kan åka hem om två dagar.',
 ], [
  ch('q1', 'detail', 'Var gör det mest ont för Omar under dagen?', ['Längst ner till höger i magen', 'Högt upp i magen', 'I halsen', 'I ryggen'],
     'Smärtan flyttar sig längst ner till höger i magen, och han mår illa.', 'お{腹|なか}の{右下|みぎした}が{痛|いた}くなります。'),
  tf('q2', 'detail', 'Läkaren väntar några dagar med operationen.', False,
     'Vi måste operera bort blindtarmen i kväll.', 'その{日|ひ}の{夜|よる}に{手術|しゅじゅつ}をします。'),
  ch('q3', 'usage', 'Var tar kroppen upp det mesta av näringen?', ['I tunntarmen', 'I tjocktarmen', 'I matstrupen', 'I ändtarmen'],
     'Den är ungefär sex meter lång, och där tar kroppen upp det mesta av näringen.', '{栄養|えいよう}のほとんどは{小腸|しょうちょう}で{吸収|きゅうしゅう}されます。'),
  ch('q4', 'detail', 'Vad händer med maten i magsäcken?', ['Den blandas med syra.', 'Kroppen tar upp vatten.', 'Den går ut ur kroppen.', 'Den stannar i många dagar.'],
     'Där blandas den med syra.', '{胃|い}では{食|た}べ{物|もの}が{酸|さん}と{混|ま}ざります。'),
  tf('q5', 'inference', 'Omar behöver inte stanna länge på sjukhuset.', True,
     'Du kan åka hem om två dagar.', '2{日後|ふつかご}には{家|いえ}に{帰|かえ}れるので、{長|なが}く{入院|にゅういん}する{必要|ひつよう}はありません。'),
 ])
conv = ('Ni pratar om magen och om att vara sjuk.',
 ['Vad gör du när du har ont i magen?', 'Har du eller någon du känner opererat bort blindtarmen?', 'Vilken mat är bra för magen, tycker du?', 'Vad äter man i Japan när man har ont i magen?'])
v3(171, 'mage-och-tarmar', 'Mage och tarmar', '{胃|い}と{腸|ちょう}',
   'Lär dig namnen på magens och tarmarnas delar, förstå hur maten går genom kroppen och berätta för en läkare var det gör ont.',
   '{胃|い}や{腸|ちょう}の{各部|かくぶ}の{名前|なまえ}を{覚|おぼ}え、{食|た}べ{物|もの}が{体|からだ}の{中|なか}をどう{通|とお}るかを{理解|りかい}し、{医者|いしゃ}にどこが{痛|いた}いかを{伝|つた}えられるようになります。',
   'B1', reading, conv, tags=['hälsa', 'kroppen', 'vård'])
