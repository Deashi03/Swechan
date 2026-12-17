import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Etapp 6: "logik", "filosofi", "grekiskan", "felaktig", "ohållbar", "motpart", "motståndare", "halm", "extrem", "angripa" och "cirkel" lärs inte ut före modulen.
fix('s.härleda.1', explanation={'sv': 'Att härleda är att resonera sig fram till något, steg för steg. Man använder ordet mest i matematik och vetenskap. Ordet kan också betyda att man hittar varifrån något kommer: Man kan härleda ordet ”demokrati” från grekiska.',
    'ja': '「härleda」は、{一歩|いっぽ}ずつ{筋道|すじみち}を{立|た}てて{考|かんが}え、{何|なに}かにたどり{着|つ}くことです。{主|おも}に{数学|すうがく}や{学問|がくもん}で{使|つか}います。{何|なに}かの{由来|ゆらい}を{突|つ}き{止|と}めるという{意味|いみ}もあります。「demokrati（{民主主義|みんしゅしゅぎ}）」という{語|ご}はギリシャ{語|ご}から{来|き}ていると{言|い}えます。'})
fix('s.härleda.2', examples=[{'sv': 'Man kan härleda ordet från grekiska.', 'ja': 'その{語|ご}はギリシャ{語|ご}に{由来|ゆらい}すると{言|い}えます。'}])
fix('s.premiss.1', explanation={'sv': 'Ett argument består av premisser och en slutsats. Premisserna är det man börjar med. Om premisserna är sanna och man tänker rätt, är slutsatsen också sann. Ordet används mest på universitetet, när man talar om hur ett argument är byggt.',
    'ja': '{論証|ろんしょう}は{前提|ぜんてい}と{結論|けつろん}からできています。{前提|ぜんてい}は{出発点|しゅっぱつてん}になるものです。{前提|ぜんてい}が{正|ただ}しく、{正|ただ}しく{考|かんが}えれば、{結論|けつろん}も{正|ただ}しくなります。この{言葉|ことば}は{主|おも}に{大学|だいがく}で、{論証|ろんしょう}の{組|く}み{立|た}てについて{話|はな}すときに{使|つか}われます。'})
fix('s.slutledning.1', examples=[
    {'sv': 'Det var en logisk slutledning.', 'ja': 'それは{論理的|ろんりてき}な{推論|すいろん}でした。'},
    {'sv': 'Hans slutledning var fel, fast premisserna var sanna.', 'ja': '{前提|ぜんてい}は{正|ただ}しかったのに、{彼|かれ}の{推論|すいろん}は{間違|まちが}っていました。'}],
    explanation={'sv': 'En slutledning är själva steget från premisserna till slutsatsen. Ordet betyder ungefär samma sak som resonemang, men det är mer formellt. En slutledning kan vara riktig eller fel.',
                 'ja': '「slutledning」は、{前提|ぜんてい}から{結論|けつろん}へ{進|すす}むその{一歩|いっぽ}のことです。「resonemang（{推論|すいろん}・{考|かんが}えの{筋道|すじみち}）」とほぼ{同|おな}じ{意味|いみ}ですが、よりかたい{言葉|ことば}です。{推論|すいろん}は{正|ただ}しいこともあれば、{間違|まちが}っていることもあります。'})
fix('s.hållbar.3', explanation={'sv': 'Ett hållbart argument klarar kritik och motargument. Man säger också att ett argument håller eller inte håller. Ett argument som inte håller är inte hållbart.',
    'ja': '「hållbart」な{論拠|ろんきょ}は、{批判|ひはん}や{反論|はんろん}にも{耐|た}えられます。{論拠|ろんきょ}が「håller（{成|な}り{立|た}つ）」「håller inte（{成|な}り{立|た}たない）」とも{言|い}います。{成|な}り{立|た}たない{論拠|ろんきょ}は「hållbar」ではありません。'})
fix('s.halmgubbe.1', defSv='När man ändrar det den andra personen har sagt till något svagare och sedan argumenterar mot det.',
    defJa='{相手|あいて}の{言|い}ったことを{弱|よわ}いものに{作|つく}り{変|か}えてから、それに{反論|はんろん}すること。',
    examples=[{'sv': 'Du bygger en halmgubbe – det har jag aldrig sagt!', 'ja': 'それはわら{人形論法|にんぎょうろんぽう}だよ。そんなことは{一度|いちど}も{言|い}っていない！'},
              {'sv': 'Politikern argumenterade mot en halmgubbe i stället för mot det andra partiets verkliga förslag.', 'ja': 'その{政治家|せいじか}は、{相手|あいて}の{政党|せいとう}の{実際|じっさい}の{提案|ていあん}ではなく、わら{人形|にんぎょう}に{反論|はんろん}しました。'}],
    explanation={'sv': 'En halmgubbe är egentligen en docka av torrt gräs som man kan slå på utan att den slår tillbaka. I en diskussion betyder det att man gör den andra personens åsikt enklare eller dummare än den är, så att den blir lätt att argumentera mot. Man säger att någon bygger en halmgubbe.',
                 'ja': '「halmgubbe」はもともと、{叩|たた}いても{叩|たた}き{返|かえ}してこない、わらでできた{人形|にんぎょう}のことです。{議論|ぎろん}では、{相手|あいて}の{意見|いけん}を{実際|じっさい}より{単純|たんじゅん}に、またはばかげたものにして、{反論|はんろん}しやすくすることを{言|い}います。「bygga en halmgubbe（わら{人形|にんぎょう}を{作|つく}る）」と{言|い}います。'})
fix('s.cirkelresonemang.1', explanation={'sv': 'I ett cirkelresonemang går man runt, runt: man använder det man vill visa som skäl för samma sak. Därför kommer man ingenstans. Argumentet kan se bra ut, men det ger inga nya skäl att tro på slutsatsen.',
    'ja': '{循環論法|じゅんかんろんぽう}では、ぐるぐる{回|まわ}ります。{示|しめ}したいことそのものを、{同|おな}じことの{理由|りゆう}として{使|つか}うのです。そのため、どこにも{進|すす}みません。よい{論証|ろんしょう}に{見|み}えることもありますが、{結論|けつろん}を{信|しん}じる{新|あたら}しい{理由|りゆう}は{何|なに}も{与|あた}えません。'})

reading = ('Hur ett argument är byggt', [
 'Ett argument består av premisser och en slutsats. Premisserna är de påståenden som man bygger på. Slutsatsen är det man vill visa. Steget från premisserna till slutsatsen kallas en slutledning.',
 'Ett klassiskt exempel är: ”Alla människor kommer att dö. Sokrates är en människa.” Slutsatsen att Sokrates kommer att dö följer av de två premisserna. Man kan härleda slutsatsen steg för steg. Om premisserna är sanna och slutledningen är riktig, måste slutsatsen också vara sann.',
 'Vi drar slutsatser hela tiden i vardagen, men ofta för snabbt. Kenji ser att Sara inte svarar på hans meddelande och tror att hon är arg. Det är en förhastad slutsats. Hon kanske bara sover.',
 'I en diskussion vill man att ens argument ska vara övertygande. Men ett argument kan låta övertygande utan att vara hållbart. Ett hållbart argument klarar kritik. Ett vanligt fel är en halmgubbe: man ändrar det den andra personen har sagt till något svagare och argumenterar sedan mot det. Om Sara säger att skolan ska börja senare, och Ali svarar ”Sara vill att vi ska sova hela dagen”, bygger Ali en halmgubbe.',
 'Ett annat fel är ett cirkelresonemang. Då finns slutsatsen redan i premisserna. ”Skolan ska börja klockan åtta, för det är rätt tid att börja” ger inget nytt skäl. Argumentet går bara runt.'],
 [ch('q1', 'detail', 'Vad kallas steget från premisserna till slutsatsen?', ['En slutledning', 'En premiss', 'En halmgubbe', 'Ett cirkelresonemang'],
     'Steget från premisserna till slutsatsen kallas en slutledning.', '{前提|ぜんてい}から{結論|けつろん}へ{進|すす}む{一歩|いっぽ}は「slutledning（{推論|すいろん}）」と{呼|よ}ばれます。'),
  tf('q2', 'inference', 'Kenji vet säkert att Sara är arg.', False,
     'Hon kanske bara sover.', 'サラはただ{寝|ね}ているだけかもしれません。ケンジの{結論|けつろん}は{早|はや}まったものです。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Det är en … slutsats. Du har inte tänkt efter.”', ['förhastad', 'hållbar', 'övertygande', 'riktig'],
     'Det är en förhastad slutsats.', 'よく{考|かんが}えずに{急|いそ}いで{出|だ}した{結論|けつろん}は「förhastad（{早|はや}まった）」です。'),
  tf('q4', 'detail', 'Ett argument som låter övertygande är alltid hållbart.', False,
     'Men ett argument kan låta övertygande utan att vara hållbart.', '{説得力|せっとくりょく}があるように{聞|き}こえても、{批判|ひはん}に{耐|た}えられるとは{限|かぎ}りません。'),
  ch('q5', 'inference', 'Varför är ”Skolan ska börja klockan åtta, för det är rätt tid att börja” ett svagt argument?', ['Det ger inget nytt skäl', 'Det är ett personangrepp', 'Det har för många premisser', 'Det bygger på induktion'],
     '”Skolan ska börja klockan åtta, för det är rätt tid att börja” ger inget nytt skäl.', '{結論|けつろん}がすでに{前提|ぜんてい}に{含|ふく}まれていて、{新|あたら}しい{理由|りゆう}がない{循環論法|じゅんかんろんぽう}です。')])
conv = ('Ni argumenterar för och emot en fråga och letar efter fel i argumenten.',
 ['Ska skoldagen börja senare? Ge ett argument med två premisser.', 'Har du någon gång dragit en förhastad slutsats? Vad hände?',
  'Har du hört någon bygga en halmgubbe i en debatt? Berätta.', 'Vad gör ett argument övertygande för dig?'])
gk(144, 'argument-och-premiss', 'Argument och premiss', '{論証|ろんしょう}と{前提|ぜんてい}',
   'Lär dig hur ett argument är byggt av premisser, slutledning och slutsats, varför man inte ska dra slutsatser för snabbt och hur man känner igen två vanliga fel i en diskussion.',
   '{論証|ろんしょう}が{前提|ぜんてい}・{推論|すいろん}・{結論|けつろん}からどのように{組|く}み{立|た}てられているか、なぜ{急|いそ}いで{結論|けつろん}を{出|だ}してはいけないか、そして{議論|ぎろん}でよくある{二|ふた}つの{誤|あやま}りの{見分|みわ}け{方|かた}を{学|まな}びます。',
   'B2', reading, conv, tags=['filosofi', 'logik', 'argumentation'])
