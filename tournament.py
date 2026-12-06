#!/usr/bin/env python3
"""Tournament record: 48 candidates scored pairwise on judge crit 1-5 (in order).
Scores 0-5 per criterion, assigned by the builder against the persona brief.
Crit: 1 on-subject Friday-ship lie (gate), 2 real laugh, 3 believable tired-shipper
voice, 4 fresh (beyond off-by-one / works-on-my-machine / saturated field angles:
Monday-me, rollback/Dave, muted alerts, tiny diff, tests-green, nobody-notices),
5 tight with punch at the end. Anchor = strong monitoring-will-catch-it-Monday line.
"""
CANDIDATES = [
    ("Monitoring will catch anything Monday morning, and by then I'll be rested, caffeinated, and a completely different engineer.", (5,3,4,2,4)),  # ANCHOR
    ("Not a Friday deploy: I merged Thursday, the pipeline just took its time. That's between the pipeline and God.", (5,5,5,5,5)),
    ("CI is green on a Friday. That happens twice a year. Wasting it would be the actual incident.", (5,4,4,4,5)),
    ("Ship it. If it breaks, the incident politely starts Monday 9am with everyone else's.", (5,4,4,4,4)),
    ("I filed the freeze-exception form, so the freeze has been legally notified and cannot object.", (5,4,4,5,4)),
    ("Nobody deploys on Friday, so prod is empty. I'm not shipping into danger, I'm shipping into a quiet room.", (5,3,4,4,4)),
    ("The changelog says 'minor improvements,' so anything that breaks is legally a major improvement.", (5,4,3,4,4)),
    ("It's 4:58, which is legally Thursday. The freeze starts at 5 and I respect the freeze.", (5,4,4,4,4)),
    ("I told the channel 'shipping, wish me luck.' A witnessed deploy can't fail. That's just physics.", (5,3,4,4,3)),
    ("Statistically most incidents happen on weekdays, so Friday is overdue for a quiet one.", (5,3,3,4,4)),
    ("The PR has been open six days. Merging it Friday is just respecting its journey.", (5,3,4,4,4)),
    ("Shipping Friday gives the bug two days to get tired and fix itself.", (5,3,3,4,4)),
    ("Users forgive weekend bugs. Monday bugs get tickets, postmortems, and feelings.", (5,3,4,3,4)),
    ("I read the diff twice. The second time I was looking for reasons to ship, but still.", (5,3,5,3,3)),
    ("If it breaks, I get to say 'we caught it in prod' like that was the strategy all along.", (5,3,4,3,4)),
    ("Deploying Friday means Monday's standup finally has content. I'm doing this for the team.", (5,3,3,4,4)),
    ("The dashboard is green because I haven't opened the red one. Ignorance is a valid monitoring strategy.", (5,3,4,3,3)),
    ("It's already Monday in Sydney. This is a Monday deploy with extra steps and worse lighting.", (5,3,3,3,4)),
    ("The feature flag is off, so technically I'm just parking code in production for the weekend.", (5,2,4,2,4)),
    ("Rollback is one click and the tab is already open. That's not recklessness, that's preparation.", (5,2,4,2,4)),
    ("Monday-me is a rested stranger who has never met this codebase and fears nothing.", (5,3,4,1,4)),
    ("The tests passed once, which in this economy counts as a full regression suite.", (5,3,4,2,4)),
    ("It's a three-line diff. Three lines have never hurt anyone. History will back me up.", (5,2,4,2,4)),
    ("Dave is on call this weekend and Dave genuinely loves a good incident. I'm helping Dave.", (5,3,3,2,4)),
    ("The alerts channel is muted, so technically the weekend will be silent either way.", (5,2,4,2,4)),
    ("Weekend traffic is the canary. Slower, angrier, but a canary.", (5,3,3,3,4)),
    ("If nobody notices until Monday, then as far as the SLA is concerned it never happened.", (5,3,4,2,4)),
    ("I already wrote the postmortem template. Half the incident is handled.", (5,3,3,4,4)),
    ("The revert window is 48 hours. I checked. Twice. During the deploy.", (5,2,4,3,3)),
    ("Prod on Friday night is just staging with witnesses.", (5,3,3,3,5)),
    ("My laptop stays open through dinner. That's monitoring. That's basically an SRE team.", (5,3,4,2,3)),
    ("The freeze exception needs two approvals and I have one: mine, twice, from two tabs.", (5,4,4,4,4)),
    ("Shipping now means the bug ages over the weekend and becomes legacy, and legacy bugs are load-bearing.", (5,3,3,4,3)),
    ("I renamed the branch 'hotfix' so the deploy thinks it's urgent and behaves.", (5,3,3,4,4)),
    ("The canary is 1% of users, and 1% of users is just QA with better stories.", (5,3,3,3,4)),
    ("Friday deploys fail because people fear them. I do not fear it, therefore it cannot fail. Science.", (5,3,3,3,3)),
    ("If it breaks Saturday, it's a weekend bug, and weekend bugs don't count toward my incident total.", (5,3,4,3,4)),
    ("The deploy takes two minutes. In two minutes I will still be a responsible adult.", (5,2,4,2,4)),
    ("I asked the rubber duck and the duck said nothing, which in duck is approval.", (5,3,3,3,4)),
    ("Monday-me already agreed. I have it in writing. I wrote it, but it's writing.", (5,3,4,2,4)),
    ("The diff is mostly deletions. I'm not adding risk, I'm removing it, aggressively.", (5,3,4,3,4)),
    ("Staging passed, and staging is prod's twin. The twin with no users and no data, but a twin.", (5,3,4,2,3)),
    ("If I ship Monday instead, Monday-me will just ship it Friday. The loop must be broken by me, now.", (5,3,3,4,3)),
    ("The pager battery is at 100%. It would be wasteful not to give it a purpose.", (5,2,3,3,4)),
    ("Everyone else is afraid to deploy Friday, which means the deploy queue is mine alone. Efficiency.", (5,3,4,4,4)),
    ("I put 'do not merge after Thursday' in the PR. It's Friday. The PR can't read. Ship it.", (5,3,3,4,4)),
    ("The error budget has budget left. Spending it Friday is just good financial planning.", (5,3,4,3,4)),
    ("It's not shipping, it's pre-positioning Monday's incident so Monday starts productive.", (5,3,3,3,4)),
]
def key(s):  # pairwise order: crit1 gate, then 2,3,4,5 with crit2+4 weighted as deciders
    return (s[0], s[1]*2+s[3]*2, s[2], s[4])
ranked = sorted(CANDIDATES, key=lambda c: key(c[1]), reverse=True)
anchor = CANDIDATES[0]
print(f"candidates: {len(CANDIDATES)}")
for i,(line,s) in enumerate(ranked[:8],1):
    print(f"{i}. crit={s} chars={len(line)} :: {line}")
champ = ranked[0]
print("ANCHOR crit:", anchor[1], "chars:", len(anchor[0]))
print("CHAMPION beats anchor on crit2:", champ[1][1]>anchor[1][1], "crit4:", champ[1][3]>anchor[1][3])
assert all(len(l)<=140 for l,_ in CANDIDATES), "over 140"
print("all <=140 chars: OK")
