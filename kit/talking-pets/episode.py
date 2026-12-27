# One episode. who: dog | cat | ham. show='sign' = the dog holds the Cantina board (final CTA lines).
# cap: caption pieces (words in CAPITALS turn yellow). mood: angry squint stare deadpan night silence. close=1: punch-in.
SLUG='06_snow_day'
HOOK=['Your pets react to','THE SNOW']
TAGS={'dog':('DESMOND','will not go out in this'),'cat':('MISS PAULETTE','has checked both doors'),'ham':('LIL TREVOR','basically an ice cube')}
LINES=[
dict(who='dog',gap=.15,mood='angry',say="She open the door, and the whole yard is gone!",cap=['She open di door,','and di WHOLE YARD','is GONE!']),
dict(who='dog',gap=.4,close=1,mood='silence deadpan',speed=.92,say="Somebody stole my lawn.",cap=['Somebody STOLE','my LAWN.']),
dict(who='cat',say="Snow at the back door. So me go check the front door.",cap=['SNOW at di back door.','So me go check','di FRONT door.']),
dict(who='cat',gap=.4,close=1,mood='stare silence',speed=.92,say="Same snow. Fix it.",ph="sˈeːm snˈO. fˈɪks ɪt.",cap=['SAME snow.','FIX IT.']),
dict(who='ham',say="It is ten degrees, and me weigh one ounce.",cap=['It is TEN DEGREES,','and me weigh','ONE OUNCE.']),
dict(who='ham',gap=.35,close=1,mood='deadpan',say="That is not a pet. That is an ice cube!",cap=['That is not a PET.','That is an','ICE CUBE!']),
dict(who='dog',mood='angry',say="She put four little boots on me. Now me walk like a horse.",cap=['She put FOUR','little BOOTS on me.','Now me walk','like a HORSE.']),
dict(who='cat',mood='squint',say="Me find the warmest spot in the house. Her laptop.",cap=['Me find di','WARMEST spot','in di house.','Her LAPTOP.']),
dict(who='cat',gap=.35,close=1,speed=.95,say="Her boss say hello to me.",cap=['Her BOSS say','HELLO to me.']),
dict(who='dog',say="She stand in the snow, begging me. Go potty! Go potty!",ph="ʃiː stˈand ɪndə snˈO, bˈɛɡɪŋ mˌiː. ɡˌoː pˈɑɾi! ɡˌoː pˈɑɾi!",cap=['She stand in di snow,','BEGGING me.','GO POTTY!','GO POTTY!']),
dict(who='dog',gap=.45,close=1,mood='deadpan silence',speed=.9,say="Me already went. On the rug.",cap=['Me ALREADY went.','On di RUG.']),
dict(who='dog',show='sign',gap=.45,say="You want your pet to talk like this? Download Cantina. Right now!",ph="ju wˈaːnt jɔr pˈɛt tə tˈaːk lˈIk dˈɪs? dˈWnlˌoːd kantˈina. rˈIt nˈW!",cap=['You want your pet','to talk like dis?','DOWNLOAD CANTINA!','RIGHT NOW!']),
dict(who='dog',show='sign',gap=.25,speed=.95,say="And please, find my lawn.",cap=['And please,','find my LAWN.']),
]
CAPTION="""She opened the door and the whole yard was gone. 😭❄️🐾

Follow @petstalkback.in for more. ⭐

#madewithcantina #ad #TalkingPets #FunnyAnimals #SnowDay"""
