# One episode. who: dog | cat | ham. show='sign' = the dog holds the Cantina board (final CTA lines).
# cap: caption pieces (words in CAPITALS turn yellow). mood: angry squint stare deadpan night silence. close=1: punch-in.
SLUG='05_vet_visit'
HOOK=['Your pets explain','THE VET VISIT']
TAGS={'dog':('DESMOND','thought it was the park'),'cat':('MISS PAULETTE','not a carrier cat'),'ham':('LIL TREVOR','weighs one ounce')}
LINES=[
dict(who='dog',gap=.15,mood='angry',say="She say, car ride! She did not say where!",cap=['She say,','"CAR RIDE!"','She did NOT','say WHERE!']),
dict(who='dog',gap=.45,close=1,mood='silence deadpan',speed=.92,say="It was the vet.",cap=['It was DI VET.']),
dict(who='cat',say="She bring two towels and a box. Me bring ten claws.",cap=['She bring TWO TOWELS','and a box.','Me bring','TEN CLAWS.']),
dict(who='cat',mood='squint',say="The doctor say my belly is big. No! Your table is small.",cap=['Di doctor say','my belly is BIG.','No! Your TABLE','is SMALL.']),
dict(who='ham',say="My checkup cost ninety dollars.",cap=['My checkup cost','NINETY DOLLARS.']),
dict(who='ham',gap=.4,close=1,mood='deadpan silence',speed=.92,say="She buy me for twelve.",cap=['She buy me','for TWELVE.']),
dict(who='dog',mood='angry',say="Then they check my temperature. Nobody warn me where.",cap=['Then dem check','my TEMPERATURE.','NOBODY warn me','where.']),
dict(who='cat',say="At home, me limp for three days. At the vet, me walk like a model.",cap=['At home, me LIMP','for THREE days.','At di vet, me walk','like a MODEL.']),
dict(who='cat',gap=.4,close=1,mood='stare silence',speed=.92,say="Two hundred dollars, please.",cap=['TWO HUNDRED dollars,','please.']),
dict(who='dog',say="But the doctor give me one cookie. Now he is my best friend.",cap=['But di doctor give me','ONE COOKIE.','Now he is my','BEST FRIEND.']),
dict(who='ham',say="We were all very brave. Only she cry, when she have to pay.",cap=['We were all','very BRAVE.','Only SHE cry.','when she have','to PAY.']),
dict(who='dog',show='sign',gap=.45,say="You want your pet to talk like this? Download Cantina. Right now!",ph="ju wˈaːnt jɔr pˈɛt tə tˈaːk lˈIk dˈɪs? dˈWnlˌoːd kantˈina. rˈIt nˈW!",cap=['You want your pet','to talk like dis?','DOWNLOAD CANTINA!','RIGHT NOW!']),
dict(who='dog',show='sign',gap=.25,speed=.95,say="And bring more cookies.",cap=['And bring','more COOKIES.']),
]
CAPTION="""She said "car ride." She did not say where. 😭🚗🐾

Follow @petstalkback.in for more. ⭐

#madewithcantina #ad #TalkingPets #FunnyAnimals #VetVisit"""
