# One episode. who: dog | cat | ham. show='sign' = the dog holds the Cantina board (final CTA lines).
# cap: caption pieces (words in CAPITALS turn yellow). mood: angry squint stare deadpan night silence. close=1: punch-in.
SLUG='11_work_from_home'
HOOK=['Your pets explain','HER JOB AT HOME']
TAGS={'dog':('DESMOND','head of security'),'cat':('MISS PAULETTE','upper management'),'ham':('LIL TREVOR','unpaid intern')}
LINES=[
dict(who='dog',gap=.15,mood='angry',say="She is home all day, and still no walk!",cap=['She is HOME','ALL DAY,','and still','NO WALK!']),
dict(who='cat',mood='squint',say="She talk to a laptop for eight hours. The laptop never even purr.",cap=['She talk to a LAPTOP','for EIGHT HOURS.','Di laptop never','even PURR.']),
dict(who='dog',say="Mailman at the door! Me bark and save her life. She say, sorry about him.",cap=['MAILMAN','at di door!','Me bark and','SAVE her LIFE.','She say, SORRY','about him.']),
dict(who='cat',mood='squint',say="On camera, a nice shirt. Under the table, pajamas since Monday.",cap=['On camera,','a NICE SHIRT.','Under di table,','PAJAMAS','since MONDAY.']),
dict(who='ham',close=1,say="She say, let us circle back! Me circle all night, and nobody pay me!",cap=['She say, let us','CIRCLE BACK!','Me circle ALL NIGHT,','and NOBODY pay me!']),
dict(who='dog',gap=.4,mood='deadpan silence',say="Trevor. You are on mute.",cap=['TREVOR.','You are','ON MUTE.']),
dict(who='cat',say="Me walk on the keyboard one time. Best email she ever send.",cap=['Me walk on','di KEYBOARD','one time.','BEST EMAIL','she ever send.']),
dict(who='dog',say="She tell them, I have a hard stop at five. The hard stop is my dinner.",cap=['She tell dem, I have a','HARD STOP at five.','Di hard stop','is MY DINNER.']),
dict(who='ham',close=1,say="Wait! So who is the boss in this house?",cap=['WAIT!','So who is di BOSS','in dis house?']),
dict(who='cat',gap=.4,close=1,mood='deadpan silence',speed=.93,say="Trevor. She clean my toilet.",cap=['TREVOR.','She CLEAN','MY TOILET.']),
dict(who='dog',show='sign',gap=.45,say="You want your pet to talk like this? Download Cantina. Right now!",ph="ju wˈaːnt jɔr pˈɛt tə tˈaːk lˈIk dˈɪs? dˈWnlˌoːd kantˈina. rˈIt nˈW!",cap=['You want your pet','to talk like dis?','DOWNLOAD CANTINA!','RIGHT NOW!']),
dict(who='dog',show='sign',gap=.25,speed=.95,say="This meeting could have been a treat.",cap=['Dis MEETING','could have been','A TREAT.']),
]
CAPTION="""She works from home. Her pets have some feedback for management. 😭💻🐾

Follow @petstalkback.in for more. ⭐

#madewithcantina #ad #TalkingPets #FunnyAnimals #WorkFromHome"""
