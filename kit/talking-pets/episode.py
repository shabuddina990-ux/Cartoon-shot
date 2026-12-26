# One episode. who: dog | cat | ham. show='sign' = the dog holds the Cantina board (final CTA lines).
# cap: caption pieces (words in CAPITALS turn yellow). mood: angry squint stare deadpan night silence. close=1: punch-in.
SLUG='03_christmas_gifts'
HOOK=['Your pets review their','CHRISTMAS GIFTS']
TAGS={'dog':('DESMOND','full-time good boy'),'cat':('MISS PAULETTE','owns the house'),'ham':('LIL TREVOR','professional runner')}
LINES=[
dict(who='dog',gap=.15,mood='angry',say="She buy me a sweater. Me already have fur!",cap=['She buy me a SWEATER.','Me ALREADY have fur!']),
dict(who='cat',say="She put a whole tree in my house, then tell me, don't climb it.",cap=['She put a WHOLE TREE','in MY house, then tell me,',"don't climb it."]),
dict(who='cat',gap=.35,close=1,mood='stare silence',speed=.92,say="So, me climb it. Two times!",cap=['So... me climb it.','TWO TIMES!']),
dict(who='ham',say="My stocking was empty. She say, the gift is love.",cap=['My stocking was EMPTY.','She say, "Di gift is LOVE."']),
dict(who='ham',gap=.3,close=1,mood='deadpan',say="Me cannot eat love!",cap=['Me cannot EAT love!']),
dict(who='dog',say="Me get a squeaky toy. Me kill the squeak in four minutes.",cap=['Me get a squeaky toy.','Me kill di squeak','in FOUR MINUTES.']),
dict(who='cat',mood='squint',say="She make us take a family photo. Me want a lawyer.",cap=['She make us take','a FAMILY PHOTO.','Me want a LAWYER.']),
dict(who='dog',gap=.3,say="You know the best part? The Christmas ham.",cap=['You know di best part?','Di CHRISTMAS HAM.']),
dict(who='ham',gap=.6,close=1,mood='silence deadpan',speed=.9,say="Wait. Christmas, hamster?",cap=['Wait...','Christmas HAMSTER?!']),
dict(who='cat',gap=.5,close=1,mood='stare',speed=.92,say="Relax. You are just a snack.",cap=['Relax.','You are just a SNACK.']),
dict(who='dog',show='sign',gap=.45,say="You want your pet to talk like this? Download Cantina. Right now!",ph="ju wˈaːnt jɔr pˈɛt tə tˈaːk lˈIk dˈɪs? dˈWnlˌoːd kantˈina. rˈIt nˈW!",cap=['You want your pet','to talk like dis?','DOWNLOAD CANTINA!','RIGHT NOW!']),
dict(who='dog',show='sign',gap=.25,speed=.95,say="And return the sweater.",cap=['And RETURN di sweater.']),
]
CAPTION="""Your pets have opened their gifts, and they have some notes. 😭🎄

Follow @petstalkback.in for more. ⭐

#madewithcantina #ad #TalkingPets #FunnyAnimals #Christmas"""
