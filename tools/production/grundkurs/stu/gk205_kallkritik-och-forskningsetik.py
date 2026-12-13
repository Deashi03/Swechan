import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.forskningsöversikt.1', examples=[
 {'sv': 'En forskningsöversikt är ett bra sätt att börja läsa om ett nytt ämne.', 'ja': '{文献|ぶんけん}レビューは、{新|あたら}しいテーマについて{読|よ}み{始|はじ}めるのによい{方法|ほうほう}です。'},
 {'sv': 'De skrev en forskningsöversikt om musik och minne.', 'ja': '{彼|かれ}らは{音楽|おんがく}と{記憶|きおく}についての{文献|ぶんけん}レビューを{書|か}きました。'}])
fix('s.källkritik.1', defSv='Att noga pröva om man kan lita på en källa innan man använder den.')
fix('s.källkritisk.1', defSv='Som noga prövar om man kan lita på en källa.')
fix('s.etisk.1', examples=[
 {'sv': 'Är det etiskt att testa medicin på djur?', 'ja': '{動物|どうぶつ}で{薬|くすり}を{試|ため}すのは{倫理的|りんりてき}でしょうか。'},
 {'sv': 'Det är inte etiskt att ljuga för deltagarna i en studie.', 'ja': '{研究|けんきゅう}の{参加者|さんかしゃ}にうそをつくのは{倫理的|りんりてき}ではありません。'}])
fix('s.förstahandskälla.1', explanation={
 'sv': 'En förstahandskälla är till exempel ett brev, en dagbok, en inspelning eller artikeln där forskarna själva berättar om sin studie. Den är ofta mer tillförlitlig än andra källor, eftersom ingen annan har ändrat eller tolkat uppgifterna.',
 'ja': '「förstahandskälla」とは、たとえば{手紙|てがみ}、{日記|にっき}、{録音|ろくおん}、{研究者|けんきゅうしゃ}{自身|じしん}が{研究|けんきゅう}について{書|か}いた{論文|ろんぶん}などです。ほかの{人|ひと}が{情報|じょうほう}を{変|か}えたり{解釈|かいしゃく}したりしていないので、ほかの{情報源|じょうほうげん}より{信頼|しんらい}できることが{多|おお}いです。'})
reading = ('Omar skriver sin första uppsats', [
 'Omar skriver sin första uppsats. Han vill veta vad forskningen säger om hur unga använder mobilen. Hans handledare ger honom ett råd: Börja med en forskningsöversikt. Där har någon redan läst många studier och sammanfattat dem.',
 'Sedan läser Omar några av studierna själv. Det är svårt i början, eftersom artiklarna har många facktermer. Men inledningen är ofta lättare att läsa. Där förklarar författarna varför ämnet är viktigt och vad de vill ta reda på.',
 'Omar försöker vara källkritisk. Han frågar sig vem som har skrivit texten och när. Han vill helst använda förstahandskällor, alltså artiklar där forskarna själva berättar om sin studie. Han läser också vad forskarna skriver om studiens begränsningar, till exempel att bara några få personer var med. Källkritik är en stor del av arbetet.',
 'Omar vill också intervjua några unga. Men då måste han tänka på etik. Det är inte etiskt att intervjua någon som inte vet vad svaren ska användas till. Deltagarna ska också veta att de kan sluta när de vill.',
 'Större forskningsprojekt med människor måste ofta gå igenom en etikprövning innan de får börja. För en uppsats som Omars räcker det oftast att handledaren läser planen och säger ja.'],
 [ch('q1', 'detail', 'Vilket råd ger handledaren Omar?', ['Att börja med en forskningsöversikt', 'Att intervjua många unga', 'Att skriva inledningen sist', 'Att bara läsa på nätet'],
     'Hans handledare ger honom ett råd: Börja med en forskningsöversikt.', '{指導教員|しどうきょういん}は、まず{文献|ぶんけん}レビューを{読|よ}むようにアドバイスします。'),
  ch('q2', 'usage', 'Varför är artiklarna svåra att läsa i början?', ['De har många facktermer', 'De är skrivna på japanska', 'De är mycket korta', 'De har ingen inledning'],
     'Det är svårt i början, eftersom artiklarna har många facktermer.', '{論文|ろんぶん}には{専門用語|せんもんようご}が{多|おお}いので、{最初|さいしょ}は{読|よ}むのが{難|むずか}しいです。'),
  tf('q3', 'usage', 'En förstahandskälla är en text där forskarna själva berättar om sin studie.', True,
     'Han vill helst använda förstahandskällor, alltså artiklar där forskarna själva berättar om sin studie.', '{一次資料|いちじしりょう}とは、{研究者|けんきゅうしゃ}{自身|じしん}が{自分|じぶん}の{研究|けんきゅう}について{書|か}いた{論文|ろんぶん}のことです。'),
  tf('q4', 'inference', 'De unga som Omar intervjuar måste vara med till slutet.', False,
     'Deltagarna ska också veta att de kan sluta när de vill.', '{参加者|さんかしゃ}は、いつでもやめられることを{知|し}っていなければなりません。'),
  ch('q5', 'detail', 'Vad måste större forskningsprojekt med människor ofta gå igenom innan de börjar?', ['En etikprövning', 'En forskningsöversikt', 'Ett samtal', 'Ett prov'],
     'Större forskningsprojekt med människor måste ofta gå igenom en etikprövning innan de får börja.', '{人|ひと}を{対象|たいしょう}にした{大|おお}きな{研究|けんきゅう}プロジェクトは、{始|はじ}める{前|まえ}に{倫理審査|りんりしんさ}を{受|う}けなければならないことが{多|おお}いです。')])
conv = ('Ni pratar om hur man läser forskning och om etik i forskningen.',
 ['Hur gör du för att vara källkritisk när du läser på nätet?', 'Vilka facktermer från ditt eget ämne är svåra att förklara för andra?',
  'Vilka etiska frågor tycker du är viktigast i forskning med människor?', 'Läser du hellre en forskningsöversikt eller en enda studie? Varför?'])
gk(205, 'kallkritik-och-forskningsetik', 'Källkritik och forskningsetik', '{情報源|じょうほうげん}の{批判的検討|ひはんてきけんとう}と{研究倫理|けんきゅうりんり}',
   'Lär dig hur man läser vetenskapliga texter med ett kritiskt öga, och vilka regler som gäller när forskare arbetar med människor.',
   '{学術的|がくじゅつてき}な{文章|ぶんしょう}を{批判的|ひはんてき}に{読|よ}む{方法|ほうほう}と、{研究者|けんきゅうしゃ}が{人|ひと}を{対象|たいしょう}に{研究|けんきゅう}するときのルールを{学|まな}びます。',
   'B2', reading, conv, tags=['utbildning', 'forskning', 'källkritik'])
