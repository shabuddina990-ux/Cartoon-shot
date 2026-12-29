# One episode. who: dog | cat | ham. show='sign' = the dog holds the Cantina board (final CTA lines).
# cap: caption pieces (words in CAPITALS turn yellow). mood: angry squint stare deadpan night silence. close=1: punch-in.
SLUG='13_robot_vacuum'
HOOK=['Your pets just met','THE ROBOT VACUUM']
TAGS={'dog':('DESMOND','head of security'),'cat':('MISS PAULETTE','new owner of a car'),'ham':('LIL TREVOR','never touching the floor')}
LINES=[
dict(who='dog',gap=.15,mood='angry',say="There is a robot in my house, eating my crumbs!",cap=['There is a ROBOT','in my house,','EATING MY CRUMBS!']),
dict(who='cat',mood='squint',say="That is not a robot. That is my new car.",cap=['Dat is not','a ROBOT.','Dat is MY','NEW CAR.']),
dict(who='dog',say="Me bark at it. It bump my foot and keep driving!",cap=['Me BARK at it.','It BUMP my foot','and KEEP DRIVING!']),
dict(who='ham',close=1,say="It eat one sock already. Me is smaller than a sock!",cap=['It EAT one','SOCK already.','Me is SMALLER','than a SOCK!']),
dict(who='cat',gap=.4,mood='deadpan silence',speed=.95,say="Then stay off the road, Trevor.",cap=['Den stay','OFF DI ROAD,','Trevor.']),
dict(who='dog',mood='squint',say="She call it a good boy. Excuse me? That is my job!",cap=['She call it a','GOOD BOY.','EXCUSE ME?','Dat is MY JOB!']),
dict(who='cat',say="It get stuck under the couch. Me just sit there and watch.",cap=['It get STUCK','under di couch.','Me just SIT there','and WATCH.']),
dict(who='ham',close=1,say="At night, it sleep on a charger. Me want a charger!",cap=['At night,','it SLEEP on','a CHARGER.','Me want','a CHARGER!']),
dict(who='dog',gap=.4,close=1,mood='deadpan silence',speed=.95,say="Last night, me had a little accident on the rug.",cap=['Last night, me had','a little ACCIDENT','on DI RUG.']),
dict(who='cat',close=1,mood='squint',say="And the robot drive right through it. Every room. Every room!",cap=['And di robot drive','RIGHT THROUGH it.','EVERY ROOM.','EVERY ROOM!']),
dict(who='dog',say="So who is the good boy now?",cap=['So who is di','GOOD BOY now?']),
dict(who='dog',show='sign',gap=.45,say="You want your pet to talk like this? Download Cantina. Right now!",ph="ju wˈaːnt jɔr pˈɛt tə tˈaːk lˈIk dˈɪs? dˈWnlˌoːd kantˈina. rˈIt nˈW!",cap=['You want your pet','to talk like dis?','DOWNLOAD CANTINA!','RIGHT NOW!']),
dict(who='dog',show='sign',gap=.25,speed=.95,say="The robot is back in the box.",cap=['Di robot is','BACK IN','DI BOX.']),
]
CAPTION="""She bought a robot vacuum. The dog had one accident. You know the rest. 😭🤖🐾

Follow @petstalkback.in for more. ⭐

#madewithcantina #ad #TalkingPets #FunnyAnimals #RobotVacuum"""
