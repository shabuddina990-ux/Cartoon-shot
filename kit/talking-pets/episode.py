# One episode. who: dog | cat | ham. show='sign' = the dog holds the Cantina board (final CTA lines).
# cap: caption pieces (words in CAPITALS turn yellow). mood: angry squint stare deadpan night silence. close=1: punch-in.
SLUG='10_bedtime'
HOOK=['Your pets explain','WHO OWNS THE BED']
TAGS={'dog':('DESMOND','needs only 90 percent'),'cat':('MISS PAULETTE','sleeps on your face'),'ham':('LIL TREVOR','works the night shift')}
LINES=[
dict(who='dog',gap=.15,mood='angry',say="Every night, a big woman climb into my bed!",cap=['EVERY NIGHT,','a big WOMAN','climb into MY BED!']),
dict(who='cat',mood='squint',say="She bought a king size. Thank you. The king is me.",cap=['She bought a','KING SIZE.','Thank you.','Di KING is ME.']),
dict(who='dog',say="Me sleep sideways. She get six inches and one corner of the blanket.",cap=['Me sleep SIDEWAYS.','She get SIX INCHES','and one CORNER','of di BLANKET.']),
dict(who='cat',mood='squint',say="Me sleep on her neck. It is warm, and it keep her quiet.",cap=['Me sleep','on her NECK.','It is WARM,','and it keep her QUIET.']),
dict(who='ham',close=1,say="Bedtime? Me just woke up! Time to run on my squeaky wheel!",cap=['BEDTIME?!','Me just WOKE UP!','Time to run on','my SQUEAKY WHEEL!']),
dict(who='dog',mood='angry',say="Four hours, Trevor! Where are you going?",cap=['FOUR HOURS, Trevor!','WHERE are you going?']),
dict(who='ham',gap=.4,close=1,mood='deadpan silence',speed=.95,say="Nowhere. But me making great time.",cap=['NOWHERE.','But me making','GREAT TIME.']),
dict(who='cat',say="Five in the morning, me tap her face. One tap is polite. Two taps is breakfast.",cap=['FIVE in di morning,','me TAP her FACE.','One tap is POLITE.','Two taps is BREAKFAST.']),
dict(who='dog',say="And she tell everybody, the dog is not allowed on the bed.",cap=['And she tell EVERYBODY,','di dog is','NOT ALLOWED','on di BED.']),
dict(who='cat',gap=.4,close=1,mood='deadpan silence',speed=.93,say="Desmond. You have your own pillow.",cap=['DESMOND.','You have your','OWN PILLOW.']),
dict(who='dog',show='sign',gap=.45,say="You want your pet to talk like this? Download Cantina. Right now!",ph="ju wˈaːnt jɔr pˈɛt tə tˈaːk lˈIk dˈɪs? dˈWnlˌoːd kantˈina. rˈIt nˈW!",cap=['You want your pet','to talk like dis?','DOWNLOAD CANTINA!','RIGHT NOW!']),
dict(who='dog',show='sign',gap=.25,speed=.95,say="Now move over. You are on my side.",cap=['Now MOVE OVER.','You are on','MY SIDE.']),
]
CAPTION="""She bought a king size bed and sleeps on six inches of it. 😭🛏️🐾

Follow @petstalkback.in for more. ⭐

#madewithcantina #ad #TalkingPets #FunnyAnimals #DogsOfInstagram"""
