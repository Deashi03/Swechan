import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Hem från Japan', [
 'Yuki och hennes dotter Saki har varit i Japan i tre veckor. På flyget hem får båda tryck i öronen när planet ska landa. Saki tuggar tuggummi, men efteråt har hon lock för öronen i flera timmar.',
 'Hemma i Göteborg är det svårt att sova. På grund av tidsskillnaden har de vänt på dygnet. Yuki ligger vaken klockan tre på natten, och på dagen är hennes vakenhet låg. När hon går ut på morgonen kisar hon mot den starka solen.',
 'Efter några dagar har Yuki dragit på sig en förkylning. Hon är trött efter resan, och hennes immunförsvar är försvagat. Natten efter vaknar Saki och gråter. Hon har örsprång.',
 'Dagen efter går de till vårdcentralen. Läkaren tittar i Sakis öra. – Det är en öroninflammation efter förkylningen, säger hon. Den går oftast över på några dagar. Sakis örsprång försvinner redan nästa dag.',
 'Läkaren frågar också om Saki är vaccinerad mot allt som barn i Sverige brukar få. – Ja, säger Yuki. Vi vaccinerade henne både här och i Japan. Efter en vecka börjar Yuki bli frisk, och Saki mår också bättre. Nu sover de på natten igen.',
 ], [
  ch('q1', 'detail', 'Vad får Yuki och Saki när planet ska landa?', ['Tryck i öronen', 'Ont i magen', 'Feber', 'Ont i huvudet'],
     'På flyget hem får båda tryck i öronen när planet ska landa.', '{飛行機|ひこうき}が{着陸|ちゃくりく}するとき、{二人|ふたり}とも{耳|みみ}に{圧迫感|あっぱくかん}を{感|かん}じます。'),
  ch('q2', 'usage', 'Vad betyder det att de har vänt på dygnet?', ['De är vakna på natten och trötta på dagen.', 'De har köpt en ny klocka.', 'De har flyttat till Japan.', 'De sover mycket bra.'],
     'Yuki ligger vaken klockan tre på natten, och på dagen är hennes vakenhet låg.', '「vända på dygnet」は、{昼|ひる}と{夜|よる}が{逆|ぎゃく}になることです。'),
  tf('q3', 'inference', 'Resan har gjort Yukis immunförsvar svagare.', True,
     'Hon är trött efter resan, och hennes immunförsvar är försvagat.', '{旅|たび}の{疲|つか}れで{免疫|めんえき}が{弱|よわ}まっています。'),
  tf('q4', 'detail', 'Sakis örsprång håller i sig i en vecka.', False,
     'Sakis örsprång försvinner redan nästa dag.', '{耳|みみ}の{痛|いた}みは{次|つぎ}の{日|ひ}にはなくなりました。'),
  ch('q5', 'detail', 'Var vaccinerade Yuki sin dotter?', ['Både i Sverige och i Japan', 'Bara i Japan', 'Bara i Sverige', 'Ingenstans'],
     'Vi vaccinerade henne både här och i Japan.', 'スウェーデンでも{日本|にほん}でもワクチンを{接種|せっしゅ}しました。'),
 ])
conv = ('Ni pratar om att resa, sova och bli sjuk.',
 ['Brukar du få tryck i öronen när du flyger? Vad gör du då?', 'Har du vänt på dygnet någon gång? Varför?', 'Vad gör du för att inte dra på dig en förkylning?', 'Vilka vaccin får barn i Japan och i Sverige?'])
v3(255, 'kroppens-immunforsvar', 'Kroppens immunförsvar', '{体|からだ}の{免疫|めんえき}',
   'Lär dig berätta hur kroppen reagerar på en lång resa och på sjukdomar, beskriva problem med öronen och sömnen och prata om vaccin.',
   '{長|なが}い{旅|たび}や{病気|びょうき}に{体|からだ}がどう{反応|はんのう}するかを{話|はな}し、{耳|みみ}や{睡眠|すいみん}の{問題|もんだい}を{説明|せつめい}し、ワクチンについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hälsa', 'kroppen', 'resor'])
