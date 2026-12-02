# Final scoring: 535 conversations

Judges: Rachel voice = Qwen3-8B LoRA (Tinker); partner = TF-IDF + logistic regression (6 partners).

| | Real Rachel line | Generated line | Difference (95% CI) |
|---|---|---|---|
| Mean P(Rachel's voice) | 0.55 | 0.38 | +0.17 (+0.15 to +0.19) |
| Lines judged Rachel (P > 0.5) | 325/535 | 121/535 | |
| Ross vs Monica classified correctly | 0.31 | 0.31 | -0.00 (-0.02 to +0.01) |
| Mean P(true partner), 6-way | 0.16 | 0.16 | |

Ross vs Monica classification (rows = true partner):

| | Real: →Ross | Real: →Monica | Generated: →Ross | Generated: →Monica |
|---|---|---|---|---|
| Ross | 7 | 366 | 8 | 365 |
| Monica | 2 | 160 | 2 | 160 |

## Per conversation

| id | partner | real P(R) | real → | gen P(R) | gen → | generated line |
|---|---|---|---|---|---|---|
| s03_e12_c15_u001 | Ross | 0.36 | Monica | 0.59 | Monica | Wait a minute, you just met her last night and now you're taking Person D to a playdate? T… |
| s03_e05_c11_u001 | Ross | 0.56 | Monica | 0.45 | Monica | Oh, you're the one who's been making all the plans then? |
| s09_e05_c12_u000 | Ross | 0.38 | Monica | 0.59 | Monica | I'm sorry, I didn't mean to let that slip out. I've just been thinking about Person D a lo… |
| s10_e17_c04_u000 | Ross | 0.28 | Monica | 0.26 | Monica | Hey there. What's up? |
| s02_e03_c09_u001 | Monica | 0.58 | Monica | 0.28 | Monica | What game are we talking about here? |
| s04_e15_c08_u001 | Monica | 0.45 | Monica | 0.50 | Monica | Really? You think that's all it was? I'm telling you, there was something more to it. I ca… |
| s07_e16_c05_u001 | Ross | 0.53 | Monica | 0.35 | Monica | Well, I didn't do it myself, but I do think a good laugh never hurt anyone. Maybe it was j… |
| s02_e03_c09_u001 | Monica | 0.62 | Monica | 0.22 | Monica | Really? Let's give it a shot. But I warn you, I've gotten pretty good at this game. |
| s03_e21_c08_u001 | Ross | 0.56 | Monica | 0.31 | Monica | Alright then, see you around. |
| s03_e11_c11_u001 | Ross | 0.44 | Monica | 0.62 | Monica | Really? I guess I'll have to call him there then. |
| s03_e15_c04_u001 | Ross | 0.80 | Monica | 0.27 | Monica | Hey there, how's your day been? |
| s10_e17_c02_u000 | Ross | 0.50 | Monica | 0.26 | Monica | Hey there. What's up? |
| s05_e10_c06_u001 | Monica | 0.53 | Monica | 0.35 | Monica | I'll show him, I'll make him regret ever leaving my side. |
| s03_e19_c06_u001 | Ross | 0.87 | Monica | 0.35 | Monica | I'm not trying to hurt you. I just thought you might want your things back. I found them i… |
| s02_e02_c08_u001 | Monica | 0.76 | Monica | 0.56 | Monica | Hmm, that is strange. Did you check your account balance online? Maybe there's a mistake? |
| s10_e04_c03_u000 | Ross | 0.82 | Monica | 0.50 | Monica | Excuse me, could we please focus on getting the bunny cake for my daughter's birthday inst… |
| s04_e05_c12_u001 | Monica | 0.56 | Monica | 0.56 | Monica | What do you mean, "no, sorry"? Could you please clarify? |
| s10_e09_c05_u000 | Ross | 0.83 | Monica | 0.47 | Monica | Wait, hold on a sec. Where are you going? Let's talk this out first. |
| s05_e01_c08_u001 | Ross | 0.47 | Monica | 0.35 | Monica | I see. Well, I guess I'll just wait it out then. But if she doesn't show up soon, I might … |
| s10_e09_c05_u000 | Ross | 0.89 | Monica | 0.22 | Monica | Alright, alright. I'll keep that in mind. But why the sudden aversion to silver, hair, and… |
| s02_e03_c06_u001 | Monica | 0.29 | Monica | 0.62 | Monica | Well, then, why do you get to decide what goes in our shared space? I have just as much ri… |
| s06_e23_c06_u001 | Monica | 0.73 | Monica | 0.45 | Monica | I'm just trying to process this, give me a minute. |
| s03_e21_c09_u001 | Ross | 0.48 | Monica | 0.15 | Monica | Sure thing, I'd be happy to help. Let me lend a hand. |
| s10_e04_c03_u000 | Ross | 0.77 | Monica | 0.53 | Monica | Hang on a sec, what's up? I thought everyone had left. |
| s09_e07_c13_u000 | Ross | 0.44 | Monica | 0.12 | Monica | Really? That's quite a vivid description. I'm not quite sure I follow the analogy, though.… |
| s09_e07_c13_u000 | Ross | 0.27 | Monica | 0.35 | Monica | Really? That's quite an image. Let's not get carried away now. |
| s03_e21_c09_u001 | Ross | 0.48 | Monica | 0.17 | Monica | Be more careful with that, please. You're getting too close to my eye. Just gently sweep i… |
| s01_e05_c07_u001 | Ross | 0.44 | Monica | 0.59 | Monica | I guess not, I mean, I've always just thrown it all in together and hoped for the best. Bu… |
| s08_e03_c06_u001 | Ross | 0.69 | Monica | 0.22 | Monica | Hey, have we met before? You seem familiar. |
| s09_e07_c09_u000 | Ross | 0.73 | Monica | 0.38 | Monica | Oh, hello there! I was just trying to entertain my little one here. You know how it is, ri… |
| s01_e15_c10_u001 | Monica | 0.50 | Monica | 0.15 | Monica | Hey, hey, hey, calm down. I know we had a deal, but let's talk about this rationally. What… |
| s05_e12_c13_u001 | Monica | 0.62 | Monica | 0.59 | Monica | Person D again? Well, I guess it's better late than never to have a conversation about it. |
| s07_e24_c05_u001 | Monica | 0.32 | Monica | 0.11 | Monica | I've been diagnosed with a serious illness. I need your support now more than ever. |
| s10_e15_c12_u000 | Ross | 0.65 | Monica | 0.15 | Monica | I guess I'll give it some thought then. Thanks for the encouragement. |
| s06_e23_c06_u001 | Monica | 0.53 | Monica | 0.17 | Monica | I'll bring my own, thanks. But seriously, I think I need to figure out how to handle this … |
| s07_e16_c12_u001 | Ross | 0.31 | Monica | 0.38 | Monica | Hey there! What's up? How's your day been? |
| s01_e15_c01_u001 | Monica | 0.74 | Monica | 0.35 | Monica | [Laughs] I have no idea, [Other Person]. Maybe it's a new design? Or a prank? Let's check … |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.27 | Monica | I think there might be some misunderstanding here. Let's talk it out. |
| s09_e12_c09_u000 | Monica | 0.41 | Monica | 0.65 | Monica | Really? You invited him knowing how I feel about it? That's just... insensitive, don't you… |
| s10_e17_c04_u000 | Ross | 0.41 | Monica | 0.44 | Ross | I can't stop thinking about it. Person A: Yeah, me too. It was amazing. Person A: I mean, … |
| s03_e21_c08_u001 | Ross | 0.20 | Monica | 0.27 | Monica | I appreciate the offer, but I think I can manage on my own for now. Thanks though. |
| s02_e04_c11_u001 | Ross | 0.53 | Monica | 0.31 | Monica | Alright then, good luck with that. Let me know how it goes. |
| s08_e03_c06_u001 | Ross | 0.48 | Monica | 0.47 | Monica | Really? You do? Well, I guess it's good that we're on the same page then. Let's talk about… |
| s03_e05_c14_u001 | Ross | 0.73 | Monica | 0.78 | Monica | [Other Person], let's not forget how long it took you to admit that to me. |
| s07_e16_c12_u001 | Ross | 0.62 | Monica | 0.53 | Monica | Person D, what's going on? What did they say? I'll back you up. |
| s06_e23_c06_u001 | Monica | 0.56 | Monica | 0.32 | Monica | (sighs) I suppose that could be an option. But I'd rather try to talk it out first. I mean… |
| s03_e21_c08_u001 | Ross | 0.59 | Monica | 0.47 | Monica | I'll be fine, really. I'll just take it easy at the dinner. Thanks for your concern. |
| s09_e20_c01_u000 | Monica | 0.38 | Monica | 0.20 | Monica | What's your take on the new project proposal? I'm a bit unsure about some of the details. |
| s10_e10_c05_u000 | Ross | 0.73 | Monica | 0.44 | Monica | Well, you know, I've always felt like I was meant for more than just one thing. Maybe it's… |
| s02_e07_c11_u001 | Ross | 0.72 | Monica | 0.53 | Monica | Well, if that's how you feel, then I guess I'll just let it go. But don't expect me to be … |
| s10_e04_c03_u000 | Ross | 0.65 | Monica | 0.22 | Monica | What in the world are you talking about? That's not something we need to be discussing her… |
| s02_e04_c11_u001 | Ross | 0.41 | Monica | 0.13 | Monica | I get it. It's a big moment, and you don't want to ruin it. But remember, everyone's first… |
| s02_e15_c12_u001 | Ross | 0.76 | Monica | 0.52 | Monica | Wait, what do you mean "you're done"? Can we talk about this? |
| s10_e15_c01_u000 | Ross | 0.15 | Monica | 0.38 | Monica | Really? You think so? Well, I guess I can't argue with that. Let's toast then. |
| s10_e04_c02_u000 | Ross | 0.47 | Monica | 0.17 | Monica | Person D isn't even born yet. We're still in the planning stages. |
| s03_e12_c15_u001 | Ross | 0.73 | Monica | 0.29 | Monica | Oh, cool. Have a good time. Let's catch up later. |
| s04_e21_c06_u001 | Ross | 0.56 | Monica | 0.27 | Monica | Hmm, you're wondering about something in a general sense? Care to elaborate a bit? I'll do… |
| s06_e05_c04_u001 | Ross | 0.80 | Monica | 0.59 | Ross | I can't believe you did that again! Why can't you just be honest with me? [Other Person]: … |
| s02_e04_c04_u001 | Ross | 0.65 | Monica | 0.35 | Monica | Why not? What's on your mind? |
| s02_e08_c08_u001 | Ross | 0.39 | Monica | 0.12 | Monica | That sounds nice, but let's not forget we have responsibilities. We can't just leave them … |
| s05_e01_c08_u001 | Ross | 0.62 | Monica | 0.39 | Monica | Alright, I'll go get your jacket. |
| s10_e15_c12_u000 | Ross | 0.65 | Monica | 0.80 | Ross | Well, you know, I guess I was just trying to be honest about my feelings. I mean, Paris is… |
| s03_e12_c15_u001 | Ross | 0.36 | Monica | 0.15 | Monica | That's great. I'm sure they'll have a blast. But just remember, we should probably discuss… |
| s10_e17_c02_u000 | Ross | 0.53 | Monica | 0.56 | Monica | Oh, really? Well, I'm glad you found it helpful. I'll see you around. |
| s04_e24_c19_u001 | Ross | 0.59 | Monica | 0.44 | Monica | So, what's new with you? |
| s06_e05_c04_u001 | Ross | 0.32 | Monica | 0.68 | Monica | I can't believe you did that without telling me first! Why didn't you discuss it with me? |
| s02_e04_c11_u001 | Ross | 0.62 | Monica | 0.18 | Monica | I think you've got the idea. Let's try it out sometime. |
| s01_e04_c05_u001 | Monica | 0.56 | Monica | 0.39 | Monica | I'm not really in the mood for alcohol right now. Thanks, though. |
| s03_e25_c05_u001 | Ross | 0.53 | Monica | 0.39 | Monica | Wait a minute, what rule are we talking about here? |
| s02_e19_c11_u001 | Monica | 0.38 | Monica | 0.85 | Monica | Well, I mean, it was an accident, wasn't it? I didn't mean to make it a big deal. And besi… |
| s05_e01_c08_u001 | Ross | 0.80 | Monica | 0.44 | Monica | I really think it would be best for you, you know, to take some time for yourself. It's im… |
| s05_e05_c06_u001 | Ross | 0.56 | Monica | 0.44 | Monica | Go on... [Other Person]: ...is a divorce. She's been seeing someone else for months now. I… |
| s01_e24_c08_u001 | Monica | 0.71 | Monica | 0.27 | Monica | I've been giving it a lot of thought, and I think it's best for both of us if we take a st… |
| s07_e16_c05_u001 | Ross | 0.41 | Monica | 0.09 | Monica | What kind of bone we talking about here? A metaphorical one or something more literal? I'm… |
| s04_e14_c09_u001 | Monica | 0.44 | Monica | 0.32 | Monica | Really? I've always found Petite to be quite endearing. But everyone has their preferences… |
| s03_e21_c08_u001 | Ross | 0.68 | Monica | 0.50 | Monica | Really? I had no idea. Guess I'll have to try it next time. |
| s02_e16_c14_u001 | Ross | 0.59 | Monica | 0.38 | Monica | (laughs) Well, I'll have to take that as a compliment, won't I? But no, it's not a tattoo,… |
| s05_e01_c08_u001 | Ross | 0.55 | Monica | 0.50 | Monica | (pauses, then with a hint of confusion) What is it that you want me to do again? |
| s06_e13_c08_u001 | Ross | 0.67 | Monica | 0.69 | Monica | What? No, I didn't. Why would you think that? |
| s10_e15_c12_u000 | Ross | 0.47 | Monica | 0.67 | Monica | Well, I hadn't really thought about it, but now that you mention it, yeah, I guess I am. |
| s09_e08_c01_u000 | Ross | 0.12 | Monica | 0.32 | Monica | [Laughs] I see what you did there, but let's focus on Person D. I think it would be good f… |
| s08_e03_c06_u001 | Ross | 0.62 | Monica | 0.39 | Monica | Wait a minute, are we talking about the same thing here? Because I thought we were on the … |
| s07_e06_c01_u001 | Monica | 0.53 | Monica | 0.29 | Monica | I know, I feel the same way. But let's not jump into any hasty decisions here. Let's take … |
| s03_e15_c04_u001 | Ross | 0.85 | Monica | 0.56 | Monica | That would be great, thank you so much. I really appreciate it. |
| s05_e01_c08_u001 | Ross | 0.68 | Monica | 0.50 | Monica | Hang on a sec, I'm not quite following. Could you please clarify what you mean by "that's … |
| s09_e07_c04_u000 | Ross | 0.73 | Monica | 0.22 | Monica | Really? You rapped "Baby Got Back" to our baby? And you think that's promoting a healthy b… |
| s02_e09_c04_u001 | Ross | 0.59 | Monica | 0.41 | Monica | I don't think that's a good idea right now, [Other Person]. Let's just focus on what's imp… |
| s01_e01_c13_u001 | Monica | 0.48 | Monica | 0.20 | Monica | Oh, you know, I've got a few investments here and there. It's all good. |
| s03_e12_c15_u001 | Ross | 0.68 | Monica | 0.41 | Monica | I see. Well, it's good that you're both finding activities for your kids to do together. J… |
| s09_e21_c02_u000 | Monica | 0.65 | Monica | 0.53 | Monica | (laughs) No, I don't want to go hunting. But seriously, why can't I get a massage at this … |
| s03_e19_c06_u001 | Ross | 0.62 | Monica | 0.29 | Monica | I'm sorry, but I think it's best if we go our separate ways. I hope you understand. |
| s02_e15_c12_u001 | Ross | 0.68 | Monica | 0.18 | Monica | Hey there, what seems to be the issue? |
| s02_e02_c08_u001 | Monica | 0.64 | Monica | 0.59 | Monica | Wait a minute, you were shopping with Julie while she was still with Person F? That's not … |
| s07_e06_c01_u001 | Monica | 0.55 | Monica | 0.20 | Monica | I understand, but I still believe it's important to make a decision that's best for both o… |
| s03_e21_c08_u001 | Ross | 0.59 | Monica | 0.24 | Monica | I think I might have overdone it this time. Maybe I should take a break. |
| s02_e04_c11_u001 | Ross | 0.76 | Monica | 0.22 | Monica | I guess every guy has his own way, huh? Goodnight. |
| s09_e20_c01_u000 | Monica | 0.68 | Monica | 0.48 | Monica | I'm not even gonna entertain that question. Let's just drop it, okay? |
| s01_e24_c08_u001 | Monica | 0.53 | Monica | 0.41 | Monica | My sister. |
| s07_e16_c10_u001 | Ross | 0.48 | Monica | 0.38 | Monica | I don't know, off the top of my head. Let me check my phone. |
| s07_e06_c01_u001 | Monica | 0.64 | Monica | 0.47 | Monica | Person D as your maid of honor? That's an interesting thought. Have you considered the imp… |
| s07_e16_c10_u001 | Ross | 0.41 | Monica | 0.18 | Monica | I'm just trying to make things fun for them, not cause any harm. But if you're really conc… |
| s10_e04_c03_u000 | Ross | 0.73 | Monica | 0.17 | Monica | I know, but that's not the point. It's about us, not her. We should have been there for he… |
| s03_e25_c05_u001 | Monica | 0.65 | Monica | 0.68 | Monica | Wait a minute, that's not what I was doing at all! |
| s03_e25_c05_u001 | Ross | 0.65 | Monica | 0.41 | Monica | Why are you being so defensive? I'm just trying to have a conversation here. |
| s02_e08_c08_u001 | Ross | 0.44 | Monica | 0.27 | Monica | I know you are, and that's what makes this so confusing. Let's talk about it. |
| s01_e01_c13_u001 | Monica | 0.41 | Monica | 0.53 | Monica | Well, I'll figure it out. Don't worry about it. |
| s03_e11_c11_u001 | Ross | 0.78 | Monica | 0.29 | Monica | I guess I'll give it a try, but I'm not making any promises. |
| s01_e05_c07_u001 | Ross | 0.67 | Monica | 0.50 | Monica | Oh, just figuring out some things here and there. You know how it is. |
| s03_e19_c06_u001 | Ross | 0.47 | Monica | 0.32 | Monica | I don't need your help to move on. That T-shirt holds memories for me. |
| s02_e04_c04_u001 | Ross | 0.58 | Monica | 0.29 | Monica | What's your problem? Let's not make a scene here. |
| s02_e15_c12_u001 | Ross | 0.39 | Monica | 0.24 | Monica | Alright then, I guess we'll just have to agree to disagree. Let's go our separate ways for… |
| s10_e15_c01_u000 | Ross | 0.69 | Monica | 0.53 | Monica | Really? That's unexpected. I'll need some time to think about it. |
| s05_e01_c08_u001 | Ross | 0.56 | Monica | 0.38 | Monica | (pauses, considering) Alright, I'll think about it. But I'm not making any promises. |
| s02_e05_c07_u001 | Monica | 0.41 | Monica | 0.62 | Monica | Oh, are you okay? That must have been quite a fall. |
| s08_e03_c06_u001 | Ross | 0.35 | Ross | 0.47 | Monica | I'm sorry, but I need some time to process this. Can we talk about it later? |
| s03_e21_c09_u001 | Ross | 0.62 | Monica | 0.53 | Monica | What are you talking about? I'm wearing enough, aren't I? |
| s02_e16_c14_u001 | Ross | 0.27 | Monica | 0.29 | Monica | Yeah, I did. It's not what you think. It's a meaningful design, not some random dot. |
| s05_e01_c08_u001 | Ross | 0.52 | Monica | 0.22 | Monica | Sure thing, happy to help out! |
| s01_e21_c02_u001 | Monica | 0.47 | Monica | 0.18 | Monica | You know what? Let's talk about this. I think there's more to it than just her buying tick… |
| s04_e24_c19_u001 | Monica | 0.72 | Monica | 0.73 | Monica | I see. Well, I guess I'll just have to talk to [Other Person] about it then. |
| s04_e24_c19_u001 | Ross | 0.59 | Monica | 0.64 | Monica | Well, you know, it's all good. Mistakes happen. I'm sure Person D will understand. Right? |
| s06_e14_c06_u001 | Monica | 0.50 | Monica | 0.22 | Monica | Why not? I'm curious now. Let's just finish this scene and then we can decide. |
| s03_e11_c04_u001 | Monica | 0.88 | Monica | 0.22 | Monica | I guess I'll just have to keep thinking about it then. Thanks for the soup though. |
| s02_e02_c08_u001 | Monica | 0.55 | Monica | 0.62 | Monica | Person E, did you order a whole lobster? Person A: No, just a salad. Person A: A salad tha… |
| s09_e12_c09_u000 | Monica | 0.88 | Monica | 0.22 | Monica | (laughs) I don't think it's that simple. But thanks for the idea. I'll keep it in mind. |
| s07_e16_c10_u001 | Ross | 0.27 | Monica | 0.32 | Monica | Oh, hey there! I was just passing by and thought I'd stop in. Is everything alright? |
| s04_e15_c11_u001 | Monica | 0.55 | Monica | 0.22 | Monica | That's a risk I'm not willing to take. Let's leave it alone for now. |
| s01_e05_c12_u001 | Ross | 0.68 | Monica | 0.62 | Monica | (laughs) Well, I guess that's one more thing I can check off my list then. Uh-oh, the laun… |
| s01_e24_c08_u001 | Monica | 0.76 | Monica | 0.20 | Monica | I appreciate the thought, but I think it's best if we keep things the way they are for now… |
| s07_e02_c10_u001 | Monica | 0.73 | Monica | 0.12 | Monica | Wow, that's quite a lot. I hadn't realized I had that much saved up. It's really impressiv… |
| s05_e20_c08_u001 | Monica | 0.56 | Monica | 0.56 | Monica | Wait a minute, where are we going? I thought we were just having a drink here. |
| s01_e05_c12_u001 | Ross | 0.59 | Monica | 0.35 | Monica | Oh no, not again. Let me see that. (laughs) You know I can't resist a good pink shirt. |
| s10_e09_c05_u000 | Ross | 0.35 | Monica | 0.41 | Monica | Great! I'm glad you like them. Let's try them on and see how they fit. |
| s04_e14_c09_u001 | Monica | 0.56 | Monica | 0.47 | Monica | Yeah, she's got that certain something, you know? |
| s09_e04_c07_u000 | Monica | 0.41 | Monica | 0.29 | Monica | I guess everyone has their quirks, right? Maybe we should give him a chance to explain him… |
| s05_e01_c08_u001 | Ross | 0.53 | Monica | 0.24 | Monica | I know it's confusing. Maybe we should talk to her directly about her intentions. |
| s04_e21_c14_u001 | Ross | 0.61 | Monica | 0.24 | Monica | Well, I guess it's up to you then. But just remember, actions have consequences. |
| s06_e09_c03_u001 | Monica | 0.50 | Monica | 0.59 | Monica | Huh? You said nothing? What do you mean by that? |
| s02_e07_c11_u001 | Ross | 0.58 | Monica | 0.29 | Monica | I'm sorry if I gave you the wrong impression. It wasn't my intention to upset you. Let's t… |
| s03_e21_c09_u001 | Ross | 0.61 | Monica | 0.15 | Monica | Sure thing. Let's get this done together. |
| s02_e08_c08_u001 | Ross | 0.78 | Monica | 0.24 | Monica | Thank you for offering, but I've got it covered. Let's go. |
| s06_e05_c04_u001 | Ross | 0.48 | Monica | 0.17 | Monica | I've got this covered, trust me. You just focus on your own things. |
| s04_e24_c19_u001 | Monica | 0.71 | Monica | 0.17 | Monica | Aside from the fact that he's married, what do you mean by "the right thing" and "thread t… |
| s08_e14_c07_u001 | Ross | 0.32 | Monica | 0.44 | Monica | I promise, it's nothing. I just need to check something out. Let me be, Mona. |
| s10_e12_c05_u000 | Ross | 0.83 | Monica | 0.41 | Monica | I haven't made a decision on that yet. Why do you ask? |
| s03_e21_c09_u001 | Ross | 0.41 | Monica | 0.38 | Monica | Could you please be a bit more careful next time? I don't appreciate getting poked in the … |
| s09_e07_c13_u000 | Ross | 0.32 | Monica | 0.44 | Monica | (laughs) Alright then, let's see it! |
| s02_e04_c04_u001 | Ross | 0.39 | Monica | 0.27 | Monica | I think you should give it some time and see how things develop between you two. Sometimes… |
| s04_e01_c01_u001 | Ross | 0.41 | Monica | 0.06 | Monica | Man, that's rough. I guess you better just go then. But, you know, maybe you could try tal… |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.11 | Monica | I guess we both have our moments, huh? Let's focus on the bigger picture. |
| s04_e05_c12_u001 | Ross | 0.47 | Monica | 0.50 | Monica | Wait a minute, what's the matter? Did I say something wrong? |
| s05_e01_c08_u001 | Ross | 0.55 | Monica | 0.17 | Monica | I suppose I could give it a try. But seriously, how about we focus on the positive aspects… |
| s02_e08_c08_u001 | Ross | 0.62 | Monica | 0.11 | Monica | I'm not judging, but maybe she's just insecure about her ankles? We all have our quirks. L… |
| s03_e19_c06_u001 | Ross | 0.47 | Monica | 0.17 | Monica | I'll keep the mug, but I'd rather not part with the T-shirt. It's not about being petty, i… |
| s01_e24_c08_u001 | Monica | 0.61 | Monica | 0.76 | Monica | Yeah, it is. Thanks! I got it from that new boutique downtown. You should check it out. |
| s08_e18_c04_u001 | Ross | 0.69 | Monica | 0.18 | Monica | (laughs) Well, I can't speak for Person D, but I'd like to think they'd understand the exc… |
| s02_e08_c08_u001 | Ross | 0.76 | Monica | 0.24 | Monica | I insist on seeing it. Let me read it for myself. |
| s02_e23_c13_u001 | Ross | 0.56 | Monica | 0.41 | Monica | Well, I think it would make things clearer for everyone involved. But ultimately, it's you… |
| s02_e07_c11_u001 | Ross | 0.35 | Monica | 0.32 | Monica | I'll just find my own way then. |
| s09_e20_c01_u000 | Monica | 0.61 | Monica | 0.13 | Monica | Well, I suppose it depends on the individuals involved and the nature of their friendship.… |
| s10_e10_c05_u000 | Monica | 0.41 | Monica | 0.24 | Monica | Transponding, huh? Well, I'm no expert, but I'll do my best to help you out. What exactly … |
| s02_e03_c06_u001 | Monica | 0.34 | Monica | 0.44 | Monica | Really? I thought we were merging our stuff, not just yours. This lamp is perfect for our … |
| s04_e21_c06_u001 | Ross | 0.76 | Monica | 0.35 | Monica | Go ahead and finish your thought. I'm here to listen. |
| s03_e19_c06_u001 | Ross | 0.82 | Monica | 0.27 | Monica | Hey there, what's up? How's your day been? |
| s10_e15_c01_u000 | Ross | 0.56 | Monica | 0.35 | Monica | Great, let's sit down and talk about it then. |
| s09_e20_c01_u000 | Monica | 0.42 | Monica | 0.41 | Monica | Well, I guess it depends on the people involved and their relationship, but for me, I've f… |
| s02_e19_c11_u001 | Monica | 0.18 | Monica | 0.53 | Monica | Huh? What's that supposed to mean? |
| s07_e16_c12_u001 | Ross | 0.71 | Ross | 0.67 | Monica | Person B, what's going on? I think I should step in here. |
| s07_e16_c10_u001 | Ross | 0.73 | Monica | 0.65 | Monica | Oh, that. (laughs) I guess I didn't notice it. Must have been a long day. |
| s01_e21_c02_u001 | Monica | 0.34 | Monica | 0.18 | Monica | Whoa, wait a minute. That's quite an investment she's making in her hobbies. Maybe you sho… |
| s04_e15_c08_u001 | Monica | 0.68 | Monica | 0.73 | Monica | Person D asked me out? Really? I can't believe it. I mean, I've always thought he was nice… |
| s01_e05_c02_u001 | Ross | 0.47 | Monica | 0.18 | Monica | Well, I hadn't planned on it being a threesome at the Laundromat, but I guess it could be … |
| s02_e04_c04_u001 | Ross | 0.28 | Monica | 0.29 | Monica | Hey there, what's up? I just said goodbye to someone, that's all. |
| s04_e21_c14_u001 | Ross | 0.76 | Monica | 0.47 | Monica | I see. Well, it's up to you, I guess. But just be careful, okay? Two weeks can turn into a… |
| s01_e04_c05_u001 | Monica | 0.47 | Monica | 0.15 | Monica | Hmm, I'd have to think about that. I mean, I did have a great time with my friends, but I'… |
| s02_e08_c08_u001 | Ross | 0.73 | Monica | 0.17 | Monica | I think I need a little more context to understand where this is coming from. Could you pl… |
| s01_e04_c05_u001 | Monica | 0.50 | Monica | 0.29 | Monica | Really? Unusual activity? I'll need to check my statements to see what that might be. Can … |
| s08_e04_c06_u001 | Ross | 0.67 | Monica | 0.44 | Monica | Hey there, no thanks, I'm good for now. But, you know, Person B, I think we need to talk a… |
| s02_e08_c05_u001 | Monica | 0.44 | Monica | 0.26 | Monica | Hey there. What's up? |
| s10_e15_c12_u000 | Ross | 0.58 | Monica | 0.15 | Monica | I appreciate your perspective, but I think I'll stick with what I know for now. It's not t… |
| s07_e16_c05_u001 | Ross | 0.56 | Monica | 0.41 | Monica | Person D learned a new trick, huh? Well, what's the trick about? |
| s10_e04_c03_u000 | Ross | 0.38 | Monica | 0.44 | Monica | Well, you know how it is, these things just happen sometimes. I'll explain it to Person D … |
| s05_e04_c01_u001 | Monica | 0.41 | Monica | 0.58 | Monica | Well, I guess that explains it then. Good for you! I'm happy for you. But next time, try n… |
| s03_e25_c05_u001 | Ross | 0.42 | Monica | 0.50 | Monica | No, not at all. I just thought you might like another one. You seemed to enjoy the last on… |
| s02_e07_c11_u001 | Ross | 0.42 | Monica | 0.53 | Monica | I see. Well, everyone has their own preferences. If it's not something you're interested i… |
| s02_e08_c08_u001 | Ross | 0.68 | Monica | 0.61 | Monica | Oh, you were at Person D's place? What was that about? |
| s05_e05_c06_u001 | Ross | 0.59 | Monica | 0.50 | Monica | I'm listening. What's on your mind?  (Note: Person A's communication style is generally co… |
| s03_e19_c06_u001 | Ross | 0.56 | Monica | 0.24 | Monica | I think it's best for both of us then. Let's part ways amicably. |
| s03_e19_c06_u001 | Ross | 0.32 | Monica | 0.32 | Monica | Really? I didn't realize you felt that way about it. Person A: I mean, I thought it was ju… |
| s05_e01_c08_u001 | Ross | 0.64 | Monica | 0.32 | Monica | No problem, I'll go get it for you. |
| s03_e25_c05_u001 | Ross | 0.53 | Monica | 0.32 | Monica | Wait a minute, what's going on here? Let's talk this out. |
| s04_e24_c19_u001 | Monica | 0.58 | Monica | 0.71 | Monica | I see. Well, I guess I'll go talk to [Other Person] about what they meant then. |
| s05_e01_c08_u001 | Ross | 0.67 | Monica | 0.45 | Monica | Hang on a sec, what do you mean "nah"? Are we still going to the airport? |
| s03_e21_c09_u001 | Ross | 0.44 | Monica | 0.32 | Monica | Alright, but be gentle with it. We don't want to damage the paint. |
| s10_e09_c02_u000 | Ross | 0.82 | Monica | 0.38 | Monica | Hey there! What's up? How's your day been? |
| s10_e15_c12_u000 | Ross | 0.74 | Monica | 0.20 | Monica | I can't believe I'm actually doing this. But, I guess it's time to pack my bags and head t… |
| s10_e17_c04_u000 | Ross | 0.47 | Monica | 0.34 | Monica | Hey there, [Other Person], what's on your mind this fine morning? |
| s07_e02_c10_u001 | Monica | 0.79 | Monica | 0.29 | Monica | What's going on here? Let's take a deep breath and try to figure this out. |
| s03_e19_c06_u001 | Ross | 0.47 | Monica | 0.52 | Monica | Well, if you love it so much, I guess it's your call. But I'm just saying, it might not be… |
| s09_e07_c13_u000 | Ross | 0.13 | Monica | 0.62 | Monica | Well, I never. You're really getting into the spirit of things, aren't you? But seriously,… |
| s03_e07_c14_u001 | Ross | 0.68 | Monica | 0.44 | Monica | Wait, wait, hold on a minute. Let's talk about this. What's really going on here? Person B… |
| s02_e07_c11_u001 | Ross | 0.44 | Monica | 0.64 | Monica | Well, if that's how you feel, then I guess I'll just let you be. But don't come crying to … |
| s04_e01_c01_u001 | Ross | 0.68 | Monica | 0.55 | Monica | Wait, where are you going? Can we talk about this one more time? |
| s02_e10_c04_u001 | Monica | 0.47 | Monica | 0.68 | Monica | Oh no, what's wrong now?  (Note: Person A's communication style is generally conversationa… |
| s05_e20_c08_u001 | Monica | 0.64 | Monica | 0.32 | Monica | No, no, we can't just let it go like that. Let's try to figure out a way to make things ri… |
| s02_e04_c04_u001 | Ross | 0.28 | Monica | 0.71 | Monica | (pauses) Julie, what did you mean by that? |
| s10_e17_c02_u000 | Ross | 0.22 | Monica | 0.34 | Monica | Thanks, it was great being here with you. But I really need to get going now. |
| s02_e04_c04_u001 | Ross | 0.47 | Monica | 0.38 | Monica | Sure, go ahead. What's on your mind? |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.44 | Monica | Yes, there's something we need to talk about. |
| s08_e03_c06_u001 | Ross | 0.73 | Monica | 0.56 | Monica | Wait a minute. Are we really having this conversation again? I thought we agreed to keep t… |
| s05_e12_c13_u001 | Monica | 0.56 | Monica | 0.50 | Monica | Oh, I see. Well, good for you then. Keep up the good work. I'll be here if you need anythi… |
| s01_e01_c01_u001 | Monica | 0.50 | Monica | 0.29 | Ross | I see. Well, it's not exactly a simple situation, is it? But I figured you'd understand be… |
| s01_e09_c10_u001 | Monica | 0.24 | Monica | 0.32 | Monica | Let me check the timer. I'm sure it's not ready yet. |
| s10_e12_c05_u000 | Ross | 0.72 | Monica | 0.22 | Monica | Alright, alright, I'll consider it. But first, let's talk about this groomsman situation. … |
| s03_e21_c08_u001 | Ross | 0.29 | Monica | 0.27 | Monica | What's going on here? I think I need to take a look at that injury. |
| s01_e05_c12_u001 | Ross | 0.48 | Monica | 0.11 | Monica | Wow, I guess I better get started then. I'll be a laundry master in no time! |
| s09_e21_c02_u000 | Monica | 0.32 | Monica | 0.35 | Monica | Really? I didn't know that. I'll keep it hidden then. Maybe I can find something else she'… |
| s01_e04_c05_u001 | Monica | 0.72 | Monica | 0.53 | Monica | Oh, Visa card people? What's the issue? |
| s10_e04_c03_u000 | Ross | 0.58 | Monica | 0.12 | Monica | I get it, but maybe we could still make it special for her. We could take some pictures wi… |
| s07_e16_c10_u001 | Ross | 0.56 | Monica | 0.32 | Monica | Yes, we go way back. Why do you ask? |
| s04_e04_c01_u001 | Monica | 0.55 | Monica | 0.29 | Monica | I guess I'll take care of that next time then. |
| s04_e23_c02_u001 | Ross | 0.56 | Monica | 0.20 | Monica | I wish I could, but I have some things I need to take care of here. Maybe next time. |
| s05_e12_c13_u001 | Monica | 0.56 | Monica | 0.44 | Monica | (laughs) Well, I guess I'll be on my way then. (picks up the lamp) Thanks for letting me b… |
| s01_e05_c12_u001 | Ross | 0.82 | Monica | 0.44 | Monica | Well, I guess we'll have to figure out a way to make this work. Let's just be more careful… |
| s10_e09_c05_u000 | Ross | 0.59 | Monica | 0.47 | Monica | Yes, I'll make sure to get you some great things. Just take a walk for now. |
| s02_e08_c08_u001 | Ross | 0.50 | Monica | 0.32 | Monica | I'm not saying that's a bad thing, but just remember, I have my quirks too. |
| s08_e20_c01_u001 | Monica | 0.47 | Monica | 0.27 | Monica | Wait a minute, you mean my mom wasn't invited to the party? That's unbelievable! I can't b… |
| s02_e04_c11_u001 | Ross | 0.50 | Monica | 0.50 | Monica | Well, you know, communication is key. It might be a good idea to discuss it beforehand. Ju… |
| s01_e24_c08_u001 | Monica | 0.88 | Monica | 0.62 | Monica | Oh, right. I better go pick him up then. Thanks for the skirt, by the way. It's really nic… |
| s07_e24_c05_u001 | Monica | 0.50 | Monica | 0.41 | Monica | Oh, I'm so sorry to hear that! Best of luck to you both. Congratulations on your wedding d… |
| s02_e02_c08_u001 | Monica | 0.52 | Monica | 0.47 | Monica | Wait a minute, $53 for lunch? That doesn't sound right. Let me check your account online. |
| s10_e04_c03_u000 | Ross | 0.35 | Monica | 0.35 | Monica | That's a nice thought, but I don't think I can force a one-year-old to eat a cake that's n… |
| s09_e21_c02_u000 | Monica | 0.58 | Monica | 0.47 | Monica | Hang on a sec, let me take a look. |
| s04_e23_c02_u001 | Ross | 0.68 | Monica | 0.53 | Monica | Well, I really wanted to, but I've got a few things I need to take care of here. Maybe nex… |
| s04_e05_c12_u001 | Ross | 0.59 | Monica | 0.27 | Monica | Wait a minute, ten bucks? That's not even enough for a cup of coffee. Let's talk about thi… |
| s10_e04_c04_u000 | Ross | 0.61 | Monica | 0.34 | Monica | Sure, let's get started. |
| s02_e03_c06_u001 | Monica | 0.59 | Monica | 0.47 | Monica | Well, maybe we could try rearranging some things to make it fit in? Or, you know, we could… |
| s05_e12_c13_u001 | Monica | 0.59 | Monica | 0.62 | Monica | Oh, I see. Well, good for you then. Carry on with your new job and your lamp cleaning gig.… |
| s08_e18_c04_u001 | Ross | 0.18 | Monica | 0.27 | Monica | Oh, just checking the camera settings. I think Person D will be fine. We'll be back in a m… |
| s05_e01_c08_u001 | Ross | 0.59 | Monica | 0.29 | Monica | I think you need some time to think things through. It's important for both of us. |
| s07_e06_c08_u001 | Ross | 0.59 | Ross | 0.44 | Monica | Alright, well, I'd like to start by saying how truly honored I am to be standing here toda… |
| s10_e10_c05_u000 | Ross | 0.80 | Monica | 0.27 | Monica | Person D is a astronaut. |
| s03_e05_c14_u001 | Ross | 0.68 | Monica | 0.47 | Monica | Come on, you wouldn't really do that, would you? |
| s05_e22_c04_u001 | Monica | 0.36 | Monica | 0.52 | Monica | Wait a minute, you're joking right? That's not real, is it? |
| s08_e04_c06_u001 | Ross | 0.52 | Monica | 0.18 | Monica | Hey there, no thanks, I'm good for now. Just enjoying the view. How about you? |
| s07_e16_c12_u001 | Ross | 0.88 | Monica | 0.18 | Monica | Sure thing, no problem at all. I'll be happy to help out. Just let me know how long you'll… |
| s02_e01_c07_u001 | Ross | 0.38 | Monica | 0.52 | Monica | Whoa, hold on a sec. Which "he" are we talking about here? |
| s06_e09_c03_u001 | Monica | 0.29 | Monica | 0.47 | Monica | Really? You trust me that much? That's amazing. Thank you. |
| s10_e04_c03_u000 | Ross | 0.41 | Monica | 0.29 | Monica | Really? I had no idea. That's amazing! I'll have to remember that for the next time I'm tr… |
| s05_e05_c06_u001 | Ross | 0.71 | Ross | 0.09 | Monica | I know it's tough, but we'll find a way to make it work. We'll see each other in secret un… |
| s10_e16_c11_u000 | Ross | 0.58 | Monica | 0.58 | Monica | Well, I guess we'll have to talk about that then. |
| s10_e12_c05_u000 | Ross | 0.44 | Monica | 0.12 | Monica | I see where you're coming from, but maybe we can talk about the groomsman situation first … |
| s09_e07_c04_u000 | Ross | 0.78 | Monica | 0.22 | Monica | Hey, have we met before? You seem familiar. |
| s07_e24_c05_u001 | Monica | 0.76 | Monica | 0.47 | Monica | I tripped over that stupid tree root. I'm fine, though. Just give me a minute to get up. |
| s02_e04_c11_u001 | Ross | 0.35 | Monica | 0.12 | Monica | It's a big moment, and it's important to both of you. Just take your time and make sure yo… |
| s05_e21_c04_u001 | Monica | 0.62 | Monica | 0.27 | Monica | Oh, that? Just a little roughhousing with the kids. No big deal. |
| s07_e24_c05_u001 | Monica | 0.53 | Monica | 0.24 | Monica | Come on, just a quick lunch before we head to the hotel? It'll make things easier for both… |
| s01_e05_c07_u001 | Ross | 0.82 | Monica | 0.41 | Monica | Separate what? I'm not quite following you. Could you please clarify? |
| s02_e04_c04_u001 | Ross | 0.65 | Monica | 0.24 | Monica | Well, I'm not here to judge. Everyone has their own unique experiences and ways of dealing… |
| s09_e07_c04_u000 | Ross | 0.38 | Monica | 0.27 | Monica | (laughs) Really? That's great! I wish I could have been there to see it. Maybe next time, … |
| s06_e05_c04_u001 | Ross | 0.59 | Monica | 0.80 | Monica | Really? That's great, honey. I appreciate it. But can we talk about this later? I need som… |
| s02_e04_c11_u001 | Ross | 0.35 | Monica | 0.32 | Monica | Well, I suppose it's up to you. Just remember, communication is key. Good luck. |
| s10_e15_c12_u000 | Ross | 0.59 | Monica | 0.44 | Monica | Really? That's great news! I'll have to think about it. Thanks for listening. |
| s04_e05_c12_u001 | Monica | 0.62 | Monica | 0.22 | Monica | Amanda's not here? But why didn't you say so earlier? I could have fetched the cough drops… |
| s09_e07_c09_u000 | Ross | 0.68 | Ross | 0.12 | Monica | I just recited a rap for her, it's called "Baby Got Back" by Sir Mix-a-Lot. She found it h… |
| s02_e16_c14_u001 | Ross | 0.52 | Monica | 0.27 | Monica | (laughs) I suppose we could give it a try. But let's take it slow, okay? |
| s08_e22_c07_u001 | Ross | 0.50 | Monica | 0.62 | Ross | Did we make plans for tonight? [Other Person]: Not that I recall. Why?  Person A: I though… |
| s02_e02_c08_u001 | Monica | 0.83 | Monica | 0.50 | Monica | Well, I'll give you that. But still, why not just tell me directly? It would have saved us… |
| s06_e05_c04_u001 | Ross | 0.94 | Monica | 0.20 | Monica | I've had enough of this. Let's talk about it like adults, not throw numbers around. What e… |
| s05_e10_c06_u001 | Monica | 0.27 | Monica | 0.53 | Monica | I'm not saying it was a relationship, but you did encourage us to spend more time together… |
| s05_e21_c04_u001 | Monica | 0.56 | Monica | 0.41 | Monica | I'm sorry, I didn't mean to come across as insensitive. What were you discussing that took… |
| s03_e16_c06_u001 | Ross | 0.82 | Monica | 0.34 | Monica | Hey there! What's up? |
| s02_e07_c11_u001 | Ross | 0.53 | Monica | 0.41 | Monica | I didn't realize it was such a big deal. Maybe we should just talk about it. |
| s10_e15_c12_u000 | Ross | 0.45 | Monica | 0.17 | Monica | I guess I'll give it some thought. It's not a simple decision, you know? But thanks for th… |
| s05_e01_c08_u001 | Ross | 0.53 | Monica | 0.22 | Monica | No problem at all. Glad we're on the same page. |
| s02_e04_c04_u001 | Ross | 0.44 | Monica | 0.15 | Monica | I've always believed that patience is a virtue. It gives you time to think and consider yo… |
| s02_e07_c04_u001 | Ross | 0.29 | Monica | 0.35 | Monica | That's a big commitment. I mean, cats can be a lot of work. Are you sure you're ready for … |
| s09_e20_c01_u000 | Monica | 0.41 | Monica | 0.32 | Monica | I don't know, I guess it depends on the people involved and their relationship. But I've h… |
| s01_e09_c10_u001 | Monica | 0.53 | Monica | 0.41 | Monica | Are you serious? I'm pretty sure you said "I got the keys." We both heard it. Let's go, I'… |
| s05_e01_c08_u001 | Ross | 0.71 | Ross | 0.35 | Monica | I don't know, I'll have to think about it. It's not that I don't want to help, but I'm jus… |
| s04_e15_c08_u001 | Monica | 0.50 | Monica | 0.29 | Monica | Wait a minute, you got electrical plans from city hall for what exactly? And why did you f… |
| s04_e24_c19_u001 | Monica | 0.62 | Monica | 0.15 | Monica | Whoa, wait a minute. I think I need to clarify a few things here. "Thread the needle," "to… |
| s08_e20_c01_u001 | Monica | 0.50 | Monica | 0.47 | Monica | Well, that's unfortunate. I guess we'll just have to make the best of it then. |
| s07_e24_c05_u001 | Monica | 0.62 | Monica | 0.17 | Monica | I understand, take care and good luck with your wedding day. It's a new beginning, may it … |
| s02_e07_c04_u001 | Ross | 0.35 | Monica | 0.27 | Monica | A cat, huh? Well, I've heard they can be quite independent. Do you think that might be a p… |
| s03_e05_c11_u001 | Ross | 0.68 | Monica | 0.47 | Monica | I see. Well, if it's your list, then I suppose it's your call. But just remember, sometime… |
| s05_e01_c08_u001 | Ross | 0.82 | Monica | 0.47 | Monica | Really? You're offering me a ticket? That's unexpected. Let me check my schedule. |
| s09_e07_c04_u000 | Ross | 0.76 | Monica | 0.24 | Monica | That's great! I'm glad you were able to make Person E laugh. I hope the meeting with Perso… |
| s03_e16_c06_u001 | Ross | 0.38 | Monica | 0.22 | Monica | I understand. Let's talk about it in person when you're ready. I'll be here for you. |
| s07_e16_c05_u001 | Ross | 0.65 | Monica | 0.52 | Monica | (laughs) Well, I'll have to remember that one. Thanks for sharing! |
| s02_e08_c08_u001 | Ross | 0.64 | Monica | 0.65 | Monica | Oh, really? Well, I'd be happy to hear more about that other thing. Let's go grab a coffee… |
| s10_e04_c03_u000 | Ross | 0.78 | Monica | 0.32 | Monica | I think we should hold off on making any big decisions just yet. Let's wait and see how Pe… |
| s03_e11_c11_u001 | Ross | 0.74 | Ross | 0.35 | Monica | Really? I'll have to give that a try. But first, I need to find something to eat before I … |
| s10_e10_c05_u000 | Ross | 0.68 | Monica | 0.10 | Monica | That's a tough one. I've always loved it here, but new opportunities sometimes call for bi… |
| s05_e07_c09_u001 | Monica | 0.45 | Monica | 0.10 | Monica | I don't know, you tell me. One minute I'm sailing my yacht, the next thing I know, I've go… |
| s03_e16_c02_u001 | Ross | 0.44 | Monica | 0.41 | Monica | Person B? I thought you knew. We've been working on this project together for months. |
| s08_e03_c06_u001 | Ross | 0.56 | Monica | 0.39 | Monica | Alright, go ahead then. I'll listen. |
| s09_e08_c01_u000 | Ross | 0.44 | Monica | 0.65 | Monica | Yes, let's go upstairs. (whispers) Person D, I'll be back soon, don't worry. |
| s03_e25_c05_u001 | Ross | 0.18 | Monica | 0.27 | Monica | I think we can find a way to make it work, just give me a chance. |
| s07_e21_c03_u001 | Monica | 0.61 | Monica | 0.32 | Monica | Whoa, hold on a sec. Vows? You mean for your wedding? But we've only been dating for a mon… |
| s02_e04_c06_u001 | Ross | 0.56 | Monica | 0.64 | Monica | I see. Well, I'm glad you had that conversation with Person D. Let me know how it goes. |
| s09_e22_c02_u000 | Ross | 0.65 | Monica | 0.45 | Monica | Oh, hey there! I was just looking for some clothes in that closet and it seems to be empty… |
| s10_e04_c02_u000 | Monica | 0.50 | Monica | 0.29 | Monica | I understand that you're excited, but please try to be more considerate of our feelings in… |
| s04_e15_c11_u001 | Monica | 0.47 | Monica | 0.53 | Monica | Really? I hadn't noticed that. Let me take a closer look. |
| s01_e05_c02_u001 | Ross | 0.47 | Monica | 0.27 | Monica | Well, I guess it's not every day you run into someone at the Laundromat. Seven it is. But … |
| s02_e02_c08_u001 | Monica | 0.39 | Monica | 0.44 | Monica | I'm not sure. Maybe they're in the kitchen getting something to eat or in the living room … |
| s07_e06_c01_u001 | Monica | 0.50 | Monica | 0.47 | Monica | What do you mean, "you don't have to"? Could you please clarify? |
| s02_e19_c11_u001 | Monica | 0.38 | Monica | 0.10 | Monica | Alright, alright, let's revisit question 29 then. Have I ever betrayed another goddess for… |
| s02_e02_c08_u001 | Monica | 0.68 | Monica | 0.81 | Monica | Oh, Julie. Well, I'm sure it was just a friendly lunch then. Right? |
| s09_e07_c13_u000 | Ross | 0.32 | Monica | 0.29 | Monica | (laughs) Alright, alright, I get it. But seriously, have you two thought about what you're… |
| s01_e05_c12_u001 | Ross | 0.41 | Monica | 0.18 | Monica | I get it. It's those little moments of independence that make us feel capable, you know? I… |
| s04_e01_c01_u001 | Ross | 0.47 | Monica | 0.65 | Monica | Wait, what? Person D? Are you serious? I thought things were going well between you two. |
| s01_e15_c10_u001 | Monica | 0.64 | Monica | 0.48 | Monica | Oh no, that's not good. What can I do to help? |
| s03_e12_c15_u001 | Ross | 0.53 | Monica | 0.32 | Monica | No, not at all. I'm just trying to make sure we're all on the same page here. |
| s02_e02_c08_u001 | Monica | 0.64 | Monica | 0.29 | Monica | I'll believe that when I see it. |
| s02_e07_c11_u001 | Ross | 0.50 | Monica | 0.56 | Monica | Well, if that's how you feel, then I guess we're done here. |
| s06_e05_c10_u001 | Ross | 0.58 | Monica | 0.32 | Monica | I didn't mean it like that, come on, let's not make this bigger than it is. Let's talk abo… |
| s08_e03_c06_u001 | Ross | 0.58 | Monica | 0.38 | Monica | Really? You want to talk about us? I've been thinking about that a lot lately too. Let's g… |
| s05_e21_c04_u001 | Ross | 0.28 | Monica | 0.35 | Monica | Hey there! What's up? How have you been? |
| s10_e15_c12_u000 | Ross | 0.82 | Monica | 0.13 | Monica | But what about the challenge, the adventure? I mean, isn't that what life's all about? |
| s02_e02_c08_u001 | Monica | 0.62 | Monica | 0.62 | Monica | I see. Well, I hope Person D had a good time at the park. Let me know if there's anything … |
| s08_e20_c01_u001 | Monica | 0.58 | Monica | 0.29 | Monica | Well, in that case, let's make sure she has a good time. I'll help you plan some activitie… |
| s03_e07_c14_u001 | Ross | 0.59 | Monica | 0.38 | Monica | What's going on? You seem upset. Let's talk about it. |
| s04_e04_c01_u001 | Monica | 0.71 | Monica | 0.48 | Monica | Whoops, my apologies. I must have missed seeing that it was empty. |
| s02_e03_c09_u001 | Monica | 0.42 | Monica | 0.29 | Monica | Really? I had no idea. But let's get back to Hide the Lamp, shall we? |
| s01_e15_c10_u001 | Monica | 0.47 | Monica | 0.53 | Monica | I'm sorry, but I can't afford that right now. Maybe next time. |
| s10_e04_c03_u000 | Ross | 0.50 | Monica | 0.48 | Monica | What did you mean by "that was just... yeah!"? |
| s01_e09_c10_u001 | Monica | 0.53 | Monica | 0.32 | Monica | Are you serious? Then who does? Let me check my pockets. |
| s02_e03_c06_u001 | Monica | 0.53 | Monica | 0.35 | Monica | Really? But this one has a touch of something, you know? It's not just a lamp, it's a stat… |
| s02_e10_c04_u001 | Ross | 0.58 | Monica | 0.61 | Monica | I see. Well, good luck with that. Let me know how it goes. |
| s08_e22_c07_u001 | Ross | 0.48 | Monica | 0.22 | Monica | Sure thing. Do you have a minute to talk about that project we've been working on? I'd lik… |
| s07_e16_c05_u001 | Ross | 0.73 | Monica | 0.71 | Monica | Well, I guess it's a good thing Person D didn't try that one on me. I might not have found… |
| s02_e08_c08_u001 | Ross | 0.39 | Monica | 0.35 | Monica | Oh, sorry about that. I was just checking if we had any snacks or something. You know, to … |
| s02_e08_c03_u001 | Ross | 0.45 | Monica | 0.15 | Monica | I'm good. You know, it's funny how life works out sometimes. But hey, I'm here now. How ab… |
| s08_e04_c07_u001 | Ross | 0.59 | Monica | 0.24 | Monica | Why not? I'm not ashamed of it. Let them see it if they want to. |
| s05_e20_c08_u001 | Monica | 0.59 | Ross | 0.53 | Monica | Hang on a sec. I need to finish this email first. Then we can go. |
| s07_e16_c10_u001 | Ross | 0.45 | Monica | 0.65 | Monica | Oh, that? It's just a little wrinkle. No big deal. |
| s02_e04_c11_u001 | Ross | 0.68 | Monica | 0.15 | Monica | Maybe we could try taking things slower this time around. It might make the experience mor… |
| s05_e12_c13_u001 | Monica | 0.65 | Monica | 0.42 | Monica | I came to see Person B, actually. Is he around? |
| s02_e05_c07_u001 | Monica | 0.42 | Monica | 0.58 | Monica | Oh, you mean that kind of fall? Well, I've had worse. |
| s03_e16_c06_u001 | Ross | 0.38 | Monica | 0.32 | Monica | I know, right? But still, it's important that we clear the air. Can we talk about it? I re… |
| s02_e04_c04_u001 | Ross | 0.38 | Monica | 0.22 | Monica | I'd marry him. A man who can resist my advances is a real challenge. It's like a game of c… |
| s03_e16_c02_u001 | Ross | 0.85 | Monica | 0.58 | Monica | No, it's not Person D. It's just nobody. |
| s03_e21_c09_u001 | Ross | 0.44 | Monica | 0.27 | Monica | Thanks, I really appreciate it. This is much easier with two hands. |
| s02_e02_c08_u001 | Monica | 0.71 | Monica | 0.24 | Monica | Oh, you're back. I thought you were abandoning us all. Person A: No, just needed some spac… |
| s10_e17_c04_u000 | Ross | 0.59 | Monica | 0.35 | Monica | I know, right? It's like we were meant to be. I can't wait to see what the future holds fo… |
| s01_e05_c07_u001 | Ross | 0.68 | Monica | 0.41 | Monica | Oh, I see. So it's like a color-coded laundry system? I'll give it a try. Thanks for the h… |
| s07_e16_c10_u001 | Ross | 0.24 | Monica | 0.17 | Monica | I see your point, but maybe we could find a compromise? Something that's still fun for the… |
| s03_e21_c09_u001 | Ross | 0.36 | Monica | 0.39 | Monica | What are you trying to put on me now? I thought we were just having a casual conversation. |
| s09_e08_c01_u000 | Ross | 0.65 | Monica | 0.18 | Monica | I understand your concerns, but I think it's important for Person E and Person D to get to… |
| s01_e05_c02_u001 | Ross | 0.44 | Monica | 0.71 | Monica | Well, I was planning on catching up on some work at home. Why do you ask? |
| s08_e04_c07_u001 | Ross | 0.24 | Monica | 0.27 | Monica | I think I need to understand why you're so against showing me the tape. Is there something… |
| s08_e14_c07_u001 | Ross | 0.50 | Monica | 0.38 | Monica | I thought you said "I went to the movies with Mona"? I must have misunderstood. I need to … |
| s02_e10_c04_u001 | Ross | 0.65 | Monica | 0.29 | Ross | Really? I thought we had an understanding. Person A: I mean, I didn't realize things had c… |
| s04_e24_c19_u001 | Ross | 0.50 | Monica | 0.44 | Monica | I guess we'll see. I just need some time to figure things out. |
| s05_e12_c13_u001 | Monica | 0.64 | Monica | 0.50 | Monica | Oh, really? That's nice. I didn't know you were a cleaning service now. But hey, no judgme… |
| s03_e05_c14_u001 | Ross | 0.56 | Monica | 0.52 | Monica | (chuckles) Well, I guess we all have our ways of expressing ourselves. |
| s04_e15_c11_u001 | Monica | 0.58 | Monica | 0.44 | Monica | So, what's new with you? |
| s10_e16_c11_u000 | Ross | 0.62 | Monica | 0.22 | Monica | I'm sorry, I didn't mean to overlook your goodbye. It must have slipped my mind in all the… |
| s04_e04_c01_u001 | Monica | 0.62 | Monica | 0.32 | Monica | I'll take care of it, I promise. |
| s03_e21_c08_u001 | Ross | 0.53 | Monica | 0.44 | Monica | I know you mean well, but I really need to go to this dinner. I'll make an appointment wit… |
| s10_e04_c03_u000 | Ross | 0.52 | Monica | 0.22 | Monica | I get it, but still, it's just not the same, you know? It's not what I had imagined for he… |
| s02_e07_c11_u001 | Ross | 0.41 | Monica | 0.29 | Monica | I'm sorry if I caused any confusion or hurt. I didn't mean to interfere. |
| s07_e22_c15_u001 | Ross | 0.59 | Monica | 0.28 | Monica | Calm down. Let's find out before we jump to conclusions. |
| s02_e16_c14_u001 | Ross | 0.68 | Monica | 0.35 | Monica | (laughs) I don't think that's a good idea, you know. It's a surprise, after all. But thank… |
| s07_e16_c12_u001 | Ross | 0.71 | Monica | 0.56 | Monica | I know, I know, but I can't just let him leave like that. He's got an important meeting an… |
| s02_e02_c08_u001 | Monica | 0.48 | Monica | 0.55 | Monica | Wait a minute, you had lunch with Julie and you didn't mention it? What's going on here? |
| s01_e05_c02_u001 | Ross | 0.55 | Monica | 0.35 | Monica | Really? That's wild. Let's make it a double date then. |
| s05_e07_c09_u001 | Monica | 0.41 | Monica | 0.59 | Monica | Person D again? Well, I guess it's better late than never to meet him. What do you mean, "… |
| s02_e09_c04_u001 | Ross | 0.85 | Monica | 0.15 | Monica | I guess I did, but I'm not sure that making a list is really going to help anything here. … |
| s05_e05_c06_u001 | Ross | 0.47 | Monica | 0.17 | Monica | I'll help you come up with a cover story, make it believable for her. Just give me a minut… |
| s06_e14_c06_u001 | Monica | 0.35 | Monica | 0.36 | Monica | I don't think that's a good idea. Let's find something else to watch instead. |
| s02_e07_c11_u001 | Ross | 0.21 | Monica | 0.11 | Monica | I get it, but it still hurts. I didn't know, and now it feels like I've been left behind. … |
| s04_e01_c01_u001 | Ross | 0.65 | Monica | 0.56 | Monica | Wait, wait, wait. You can't just leave like that. Can't we talk about this first? |
| s10_e09_c02_u000 | Ross | 0.53 | Monica | 0.18 | Monica | That's a tough one. Let me see... It looks good on you, but I think a belt or a scarf migh… |
| s04_e24_c19_u001 | Monica | 0.71 | Monica | 0.47 | Monica | Shh, it's important. Do you believe in ghosts? |
| s07_e02_c10_u001 | Monica | 0.78 | Monica | 0.22 | Monica | Eight weddings? That's quite a commitment. How are we going to afford that? |
| s04_e21_c28_u001 | Monica | 0.68 | Monica | 0.38 | Monica | Person D? I hadn't planned on it, no. But things can change, you know? I'll let you know i… |
| s02_e07_c11_u001 | Ross | 0.65 | Monica | 0.47 | Monica | Well, if that's how you feel, then I guess there's not much I can do about it now, is ther… |
| s10_e17_c04_u000 | Ross | 0.47 | Monica | 0.29 | Monica | Pretty good, thanks for asking. How about you? |
| s01_e15_c10_u001 | Monica | 0.44 | Monica | 0.20 | Monica | I appreciate the offer, but I've made other arrangements for today. Thank you, though. |
| s01_e05_c07_u001 | Ross | 0.44 | Monica | 0.44 | Monica | Yes, it was. I can't believe she took it without asking. I need that machine for work. |
| s08_e22_c07_u001 | Ross | 0.59 | Monica | 0.47 | Monica | I'm just trying to understand, was it really that bad back then? |
| s03_e16_c06_u001 | Ross | 0.38 | Monica | 0.29 | Monica | Great, let's get started then. What's on the agenda? |
| s08_e04_c07_u001 | Ross | 0.36 | Monica | 0.17 | Monica | I understand where you're coming from, but I just can't let it go that easily. I need to k… |
| s07_e14_c09_u001 | Ross | 0.68 | Monica | 0.20 | Monica | They're all excited about their own birthdays, and you bringing up mine is making them fee… |
| s01_e15_c10_u001 | Monica | 0.52 | Monica | 0.22 | Monica | I'm sorry to hear that. But I can't promise anything without knowing the details first. Le… |
| s05_e01_c08_u001 | Ross | 0.62 | Monica | 0.41 | Monica | I guess I'll just wait it out then. |
| s05_e01_c08_u001 | Ross | 0.61 | Monica | 0.31 | Monica | What do you mean by "pretty soon"? Are we talking about a specific plan or timeline? |
| s10_e04_c03_u000 | Monica | 0.53 | Monica | 0.62 | Monica | Really? I had no idea it was such a popular spot. I just knew Person D worked there and th… |
| s09_e08_c01_u000 | Ross | 0.76 | Monica | 0.12 | Monica | I understand your concerns, but I think it's important for us to be inclusive and give Per… |
| s05_e05_c06_u001 | Ross | 0.50 | Monica | 0.35 | Monica | Sure thing, go ahead. I'm here to listen. |
| s09_e04_c07_u000 | Monica | 0.24 | Monica | 0.41 | Monica | Well, I suppose I'll have to take your word for it then. But still, it seems a bit odd to … |
| s02_e10_c04_u001 | Ross | 0.68 | Monica | 0.56 | Monica | Oh, really? When and where? I'd love to meet them. |
| s06_e09_c03_u001 | Monica | 0.73 | Monica | 0.32 | Monica | Well, I hope you're right. But just in case, it might be a good idea to have a backup plan… |
| s02_e09_c04_u001 | Ross | 0.82 | Monica | 0.38 | Monica | A list about you? Why would that make me feel better? |
| s02_e07_c11_u001 | Ross | 0.44 | Monica | 0.27 | Monica | I see your point, but it's not that simple. Let's talk about this. |
| s02_e04_c04_u001 | Ross | 0.52 | Monica | 0.38 | Monica | Well, I guess everyone has their preferences and paces. But I'd rather not discuss this an… |
| s01_e15_c01_u001 | Monica | 0.56 | Monica | 0.59 | Monica | Yes, of course. Here you go. |
| s02_e05_c07_u001 | Ross | 0.44 | Monica | 0.28 | Monica | Hey there, what's up? |
| s07_e16_c10_u001 | Ross | 0.18 | Monica | 0.15 | Monica | I get it, but it's just a harmless prank. I'll try to keep it more age-appropriate in the … |
| s07_e22_c15_u001 | Ross | 0.38 | Monica | 0.27 | Monica | I think we should take this seriously, [Other Person]. Let's assume it was what it seemed … |
| s02_e08_c08_u001 | Ross | 0.65 | Monica | 0.42 | Monica | Hang on, let me check that for you. |
| s03_e25_c05_u001 | Monica | 0.73 | Monica | 0.44 | Monica | That's not what was happening at all. Let's talk about this. |
| s05_e21_c04_u001 | Monica | 0.48 | Monica | 0.44 | Monica | My cat, it scratched me while I was trying to give it a bath. It's not a big deal, really. |
| s05_e01_c08_u001 | Ross | 0.55 | Monica | 0.32 | Monica | I understand if you're feeling uncertain, but I truly believe this opportunity could be be… |
| s09_e07_c13_u000 | Ross | 0.27 | Monica | 0.20 | Monica | I think we should focus on the conversation at hand, not get carried away by metaphors. |
| s05_e05_c06_u001 | Ross | 0.78 | Monica | 0.56 | Monica | Really? I see. Well, I guess that's her decision then. Good luck with your marriage. |
| s09_e07_c13_u000 | Ross | 0.35 | Monica | 0.50 | Monica | (laughs) Well, I'll be. I guess that's a yes then. |
| s01_e04_c05_u001 | Monica | 0.41 | Monica | 0.65 | Monica | Well, I'm here, but I'm not feeling great about this. I mean, I haven't used my card in we… |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.34 | Monica | Alright then, I'll start packing up my things. It was good while it lasted. |
| s08_e14_c07_u001 | Ross | 0.53 | Monica | 0.68 | Monica | Oh, Mona was with you? I didn't realize. That's nice. What movie did you guys go see? |
| s09_e05_c12_u000 | Ross | 0.53 | Monica | 0.38 | Monica | I'm sorry, I didn't mean to be so distracted. Let me focus on you now. |
| s01_e04_c05_u001 | Monica | 0.76 | Monica | 0.56 | Monica | Really? Well, I'll be happy to speak with them and clear up any misunderstandings. But I'm… |
| s03_e16_c06_u001 | Ross | 0.50 | Monica | 0.41 | Monica | Alright then, see you at 8:30 tomorrow. Goodnight. |
| s02_e08_c08_u001 | Ross | 0.65 | Monica | 0.27 | Monica | What do you mean, "worst writer in the whole world"? Let's talk about it. |
| s07_e06_c01_u001 | Monica | 0.47 | Monica | 0.27 | Monica | That's an interesting idea. I'll have to think about it. |
| s02_e08_c08_u001 | Ross | 0.67 | Monica | 0.18 | Monica | Well, if that's how you feel, I guess I'll just have to trust that what I wrote was good e… |
| s06_e13_c08_u001 | Ross | 0.62 | Monica | 0.50 | Monica | Really? Well, I thought you might like her. You two get along well, and she's a great pers… |
| s10_e09_c02_u000 | Ross | 0.80 | Monica | 0.41 | Monica | Really? I think it makes you look a bit too casual for the occasion. Have you considered t… |
| s05_e01_c08_u001 | Ross | 0.61 | Monica | 0.47 | Monica | That's great, [Other Person]. I really think you'll benefit from some time away. Take care… |
| s07_e16_c12_u001 | Ross | 0.18 | Monica | 0.73 | Monica | Person D, I can't keep up with this pace. It's too much for me. |
| s10_e09_c05_u000 | Ross | 0.59 | Monica | 0.15 | Monica | Absolutely, my friend. Trust me on this one. |
| s05_e04_c01_u001 | Monica | 0.59 | Monica | 0.68 | Monica | Well, I didn't know that. I guess it's nice to know. But, um, just be careful, okay? I mea… |
| s03_e25_c05_u001 | Monica | 0.68 | Monica | 0.68 | Monica | Well, it's a bit complicated. Person B and I had a misunderstanding, and I think I need to… |
| s10_e17_c02_u000 | Ross | 0.61 | Monica | 0.20 | Monica | That's impressive. But I really need to go now. Let's do it again sometime. |
| s09_e07_c04_u000 | Ross | 0.68 | Monica | 0.24 | Monica | Wow, that's amazing! I wish I could have seen it. But hey, Phoebe's meeting with Person D'… |
| s03_e11_c11_u001 | Ross | 0.56 | Monica | 0.32 | Monica | Person D has a certain way about them, that's for sure. But I'd rather not jump to conclus… |
| s02_e04_c06_u001 | Ross | 0.53 | Monica | 0.24 | Monica | No problem at all. I'm glad we could clear things up. |
| s03_e19_c06_u001 | Ross | 0.53 | Monica | 0.47 | Monica | I see. Well, if that's how you feel about it. Keep the mug and the book. I'll get my T-shi… |
| s05_e01_c08_u001 | Ross | 0.55 | Monica | 0.47 | Monica | Well, if that's what you want to do... Person A: I'm not gonna stop you. Person A: Just re… |
| s03_e21_c09_u001 | Ross | 0.53 | Monica | 0.50 | Monica | Really? You're sorry for poking my eye? That's it? Come on, let's not make a big deal out … |
| s02_e02_c08_u001 | Monica | 0.58 | Monica | 0.29 | Monica | I need some time to process this. Let's talk about it later. |
| s02_e01_c07_u001 | Ross | 0.42 | Monica | 0.38 | Monica | Then what's the point of bringing it up? |
| s02_e03_c06_u001 | Monica | 0.59 | Monica | 0.58 | Monica | Well, even if that's how you see it, I still need a place to keep my things. Can't we find… |
| s03_e12_c15_u001 | Ross | 0.78 | Monica | 0.50 | Monica | Well, I suppose it's natural for people to have certain feelings or assumptions about thin… |
| s02_e04_c04_u001 | Ross | 0.53 | Monica | 0.53 | Monica | Yes, really. It's a turn-on when a man is in control of his desires and isn't pressuring m… |
| s01_e21_c02_u001 | Monica | 0.62 | Monica | 0.27 | Monica | Well, you know, everyone has their own path in life. Maybe one day you'll find the supplie… |
| s01_e21_c02_u001 | Monica | 0.58 | Monica | 0.68 | Monica | Come on, [Other Person], let it go. That was just a misunderstanding. Let's focus on the p… |
| s02_e10_c04_u001 | Monica | 0.71 | Monica | 0.61 | Monica | I see. Well, I guess we'll just have to find someone else then. |
| s03_e21_c09_u001 | Ross | 0.34 | Monica | 0.44 | Monica | Really? And who decides what's sophisticated, huh? Me or you? I'll wear what I want, thank… |
| s10_e15_c12_u000 | Ross | 0.62 | Monica | 0.18 | Monica | I accidentally bought a goat instead of a goose for Thanksgiving dinner. Now what am I sup… |
| s03_e12_c15_u001 | Ross | 0.34 | Monica | 0.53 | Monica | Whoa, wait a minute, you met her last night and now you're taking her to a play date with … |
| s08_e22_c07_u001 | Ross | 0.67 | Monica | 0.32 | Monica | Fine, we'll not speak until the doctor comes. But just know, I'll be thinking about how yo… |
| s10_e15_c12_u000 | Ross | 0.68 | Monica | 0.24 | Monica | I don't know yet. I need to think about it. But this is definitely a turn of events. I'll … |
| s10_e09_c02_u000 | Ross | 0.68 | Monica | 0.31 | Monica | Sure thing! What's the occasion? |
| s03_e19_c06_u001 | Ross | 0.41 | Monica | 0.50 | Monica | [Other Person], I appreciate your efforts, but I'd rather keep the mug as a reminder of ou… |
| s05_e10_c06_u001 | Monica | 0.59 | Monica | 0.27 | Monica | Hey there, not much. Just trying to figure out what to do about this situation with Person… |
| s07_e06_c08_u001 | Ross | 0.83 | Monica | 0.53 | Ross | Really? I wasn't expecting that. Well, I guess I'd better get started then. (pauses) To my… |
| s05_e04_c01_u001 | Monica | 0.78 | Monica | 0.52 | Monica | Whoa, hold on a sec. I didn't see you there. I thought someone was breaking in. |
| s03_e16_c06_u001 | Ross | 0.71 | Monica | 0.44 | Monica | I know it might seem crazy, but I really mean it. I want us to give it another try. What d… |
| s07_e04_c02_u001 | Monica | 0.56 | Monica | 0.44 | Monica | That's a great question, but let me find out first before I make any assumptions. Person D… |
| s08_e04_c07_u001 | Ross | 0.41 | Monica | 0.53 | Monica | Well, I'm not the one who's begging here, am I? Let's just drop it, shall we? |
| s02_e15_c12_u001 | Ross | 0.65 | Monica | 0.18 | Monica | Alright, let's go then. But for the record, I think we both knew this wasn't going anywher… |
| s05_e04_c01_u001 | Monica | 0.38 | Monica | 0.76 | Monica | Oh, really? Person E? That's interesting. Tell me more about him. What does he look like? … |
| s10_e04_c03_u000 | Ross | 0.41 | Monica | 0.34 | Monica | I hope it didn't melt. That was a beautiful cake. |
| s02_e04_c11_u001 | Ross | 0.59 | Monica | 0.53 | Ross | Really? I mean, I didn't realize you were that committed. Person A: I am. I've been thinki… |
| s10_e09_c05_u000 | Ross | 0.50 | Monica | 0.32 | Monica | I know it seems expensive, but just think about how often you'll wear it. It's an investme… |
| s10_e15_c12_u000 | Ross | 0.59 | Monica | 0.44 | Monica | So, what's new with you? |
| s10_e15_c12_u000 | Ross | 0.65 | Monica | 0.22 | Monica | I'll have to think about it. Thanks for the advice. |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.58 | Monica | I see. Well, it's a thoughtful gesture, regardless of where it came from. |
| s10_e12_c05_u000 | Ross | 0.56 | Monica | 0.11 | Monica | I'll think about it, I promise. But I can't make any promises about the jokes. |
| s03_e11_c11_u001 | Ross | 0.88 | Monica | 0.27 | Monica | I know it sounds strange, but it's the truth. I'll call you back once I've talked to him. |
| s04_e21_c06_u001 | Ross | 0.59 | Monica | 0.24 | Monica | Go on then, spill the beans. I'm all ears. |
| s04_e23_c02_u001 | Ross | 0.87 | Monica | 0.27 | Monica | I wish I could, but I've got a lot on my plate right now. Maybe another time? |
| s02_e10_c04_u001 | Ross | 0.55 | Monica | 0.41 | Monica | Wait a minute, you're telling me you've been seeing someone else, but you're still keeping… |
| s04_e23_c02_u001 | Ross | 0.68 | Monica | 0.52 | Monica | Well, I'm sorry I can't make it. But you know what they say, life goes on. Have a great ti… |
| s02_e08_c01_u001 | Monica | 0.42 | Monica | 0.56 | Monica | Whoa, wait a minute, let's not jump to conclusions here. What exactly happened? |
| s10_e04_c04_u000 | Ross | 0.83 | Monica | 0.32 | Monica | Wait, what's this about recording? I need to know what's going on here. |
| s06_e13_c08_u001 | Ross | 0.82 | Monica | 0.34 | Monica | Hey there! How's it going? What's on your mind? |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.13 | Monica | I think we're getting somewhere here. Let's focus on finding a solution instead of labelin… |
| s07_e24_c05_u001 | Monica | 0.39 | Monica | 0.44 | Monica | I understand, really I do. But could we maybe talk about this later? I know you have a big… |
| s02_e07_c11_u001 | Ross | 0.53 | Monica | 0.59 | Monica | Oh, I see. Well, if that's the case, then I guess we don't have to worry about the cat hai… |
| s04_e04_c01_u001 | Monica | 0.58 | Monica | 0.34 | Monica | Hey there! What's up? |
| s03_e15_c04_u001 | Ross | 0.78 | Monica | 0.68 | Ross | Well, I was just thinking about our plans for the weekend. I was hoping we could maybe go … |
| s03_e11_c04_u001 | Monica | 0.59 | Monica | 0.53 | Monica | Yeah, it's just not for me, I think I need to find something else. Maybe I'll take some ti… |
| s06_e23_c06_u001 | Monica | 0.36 | Monica | 0.47 | Monica | (laughs) Well, I guess I'll have to try that next time then. Thanks for the tip. |
| s03_e21_c08_u001 | Ross | 0.55 | Monica | 0.45 | Monica | I think I might need to sit down for a moment. |
| s01_e21_c02_u001 | Monica | 0.76 | Monica | 0.44 | Monica | Well, maybe it's time you tried doing those things yourself. You never know, you might dis… |
| s03_e12_c15_u001 | Ross | 0.24 | Monica | 0.38 | Monica | Well, I'm not denying that I might have some feelings there, but it's not just about jealo… |
| s10_e10_c05_u000 | Ross | 0.27 | Monica | 0.29 | Monica | He's a doctor. But what's your point? |
| s02_e04_c04_u001 | Ross | 0.47 | Monica | 0.41 | Monica | Well, I don't think that's any of your business, but to answer your question, it varies. S… |
| s02_e04_c11_u001 | Ross | 0.29 | Monica | 0.55 | Monica | Wait, hold on a sec. Did you mean what I think you meant? |
| s10_e15_c12_u000 | Ross | 0.68 | Monica | 0.22 | Monica | Alright then, I'll make the arrangements. But I'll be back, I promise. |
| s03_e05_c14_u001 | Ross | 0.50 | Monica | 0.41 | Monica | Well, I suppose it's worth considering. But what exactly do you mean by "it"? Could you pl… |
| s09_e07_c09_u000 | Ross | 0.22 | Monica | 0.24 | Monica | Yes, I did. And it worked! She had a great laugh. It's amazing what a little humor can do. |
| s04_e23_c02_u001 | Ross | 0.29 | Monica | 0.56 | Monica | Wait a minute, what do you mean "we're off"? Are we breaking up? I thought things were goi… |
| s03_e25_c05_u001 | Monica | 0.69 | Monica | 0.41 | Monica | That's not what it looked like to me! Let me explain... |
| s04_e15_c08_u001 | Monica | 0.42 | Monica | 0.41 | Ross | Really? Electrical plans? I thought it was something more... exciting. Person A: Exciting?… |
| s10_e04_c03_u000 | Ross | 0.41 | Monica | 0.47 | Monica | I'll call the bakery and see if they can deliver. |
| s10_e04_c03_u000 | Ross | 0.53 | Monica | 0.29 | Monica | That's really cool! I didn't know you could make a bunny cake. I'm impressed. |
| s02_e05_c07_u001 | Monica | 0.39 | Monica | 0.64 | Monica | Oh, really? How is he doing now? |
| s03_e21_c08_u001 | Ross | 0.80 | Monica | 0.44 | Monica | Alright, alright, I'll go to the doctor. But seriously, I'm not that bad. It's just a litt… |
| s08_e22_c07_u001 | Ross | 0.48 | Monica | 0.29 | Monica | Did you notice anything unusual about me during that time? |
| s02_e04_c11_u001 | Ross | 0.35 | Monica | 0.53 | Monica | Well, you know, communication is key. Maybe you should consider discussing it beforehand, … |
| s05_e01_c08_u001 | Ross | 0.82 | Monica | 0.56 | Monica | Yes? What is it? |
| s05_e10_c06_u001 | Monica | 0.73 | Monica | 0.44 | Monica | I think I need to have a talk with him about that. It's not what I signed up for. |
| s02_e08_c03_u001 | Ross | 0.29 | Monica | 0.47 | Monica | I see. Well, I'm glad things are working out for you with Person D. But just remember, lif… |
| s08_e14_c07_u001 | Ross | 0.59 | Monica | 0.53 | Monica | Really? I didn't realize you were at the movies. I'll call you back later. Enjoy the show. |
| s06_e13_c08_u001 | Ross | 0.61 | Monica | 0.24 | Monica | I guess she has good taste then, huh? |
| s01_e01_c01_u001 | Monica | 0.78 | Ross | 0.36 | Monica | I'm sorry, I didn't mean to keep you in the dark. Let me explain. |
| s02_e04_c04_u001 | Ross | 0.53 | Monica | 0.36 | Monica | That's an odd question. Why do you ask? |
| s02_e02_c08_u001 | Monica | 0.71 | Monica | 0.24 | Monica | I need some time to process this. I'll get back to you. |
| s03_e19_c06_u001 | Ross | 0.58 | Monica | 0.29 | Monica | I guess so. It's just that, you know, things change. And it's important to move forward. B… |
| s10_e04_c02_u000 | Ross | 0.39 | Monica | 0.65 | Monica | Person E is at the park with my mom. I promised him a day out since he's been cooped up at… |
| s04_e01_c01_u001 | Ross | 0.55 | Monica | 0.35 | Monica | Well, I guess you have to find a creative way to handle that situation then. Maybe try dis… |
| s02_e16_c14_u001 | Monica | 0.69 | Monica | 0.38 | Monica | I'll wait then. I don't want to open it without him here. |
| s04_e21_c14_u001 | Ross | 0.47 | Monica | 0.59 | Monica | Based on Person A's past utterances, they tend to express their opinions and observations,… |
| s02_e07_c04_u001 | Ross | 0.44 | Monica | 0.35 | Monica | Well, I've always been more of a dog person myself, but I guess a cat could work too. Let'… |
| s05_e01_c08_u001 | Ross | 0.61 | Monica | 0.27 | Monica | I came to the party, didn't I? I thought you invited me. |
| s02_e05_c07_u001 | Ross | 0.62 | Monica | 0.35 | Monica | It was fine, just a typical night. How about yours? |
| s10_e10_c05_u000 | Monica | 0.62 | Monica | 0.35 | Monica | (laughs) Well, I guess we'll have to figure out what that means together then, huh? |
| s10_e13_c04_u000 | Ross | 0.56 | Monica | 0.55 | Monica | I see. Well, let me know if there's anything I can do to help. |
| s05_e05_c06_u001 | Ross | 0.76 | Monica | 0.44 | Monica | I see. Well, I can't stop you from making that decision, but I'm not going to make it easy… |
| s03_e21_c09_u001 | Ross | 0.31 | Monica | 0.27 | Monica | No problem. Let's try again. Just gently sweep it across the lid. |
| s09_e12_c09_u000 | Monica | 0.58 | Monica | 0.32 | Monica | I don't know, I guess so. We had a falling out a long time ago and I don't think we've spo… |
| s10_e15_c01_u000 | Ross | 0.47 | Monica | 0.41 | Monica | Absolutely, I'm positive. Let's move forward with this. |
| s10_e04_c03_u000 | Monica | 0.35 | Monica | 0.35 | Monica | Yeah, I did! It turned out really well. Let me show you once we finish here. |
| s03_e21_c09_u001 | Ross | 0.24 | Monica | 0.35 | Monica | I mean, come on, we need to make sure the floor is level. Let's work together on this. |
| s01_e05_c07_u001 | Ross | 0.53 | Monica | 0.32 | Monica | I need my machine to do my laundry, you know. I can't just go buy a new one right now. Per… |
| s08_e22_c07_u001 | Ross | 0.53 | Monica | 0.50 | Monica | Really? I had no idea. I must have been preoccupied with the impending arrival of Person E… |
| s04_e21_c28_u001 | Monica | 0.68 | Monica | 0.50 | Monica | Well, I hadn't thought of that. Guess I'll have to figure something out then. Maybe I can … |
| s05_e21_c04_u001 | Ross | 0.64 | Monica | 0.35 | Monica | Really? That's impressive. I've been having a hard time keeping up with mine lately. |
| s02_e08_c05_u001 | Monica | 0.32 | Monica | 0.68 | Monica | Oh, okay then. Let me know if you need anything. |
| s05_e01_c08_u001 | Ross | 0.50 | Monica | 0.56 | Monica | That's great to hear, [Other Person]. I really think it will do you some good. Take care a… |
| s02_e04_c04_u001 | Ross | 0.65 | Monica | 0.22 | Monica | Yeah, I mean, in a mysterious kind of way. I've always had a thing for the unknown, you kn… |
| s09_e04_c07_u000 | Monica | 0.82 | Monica | 0.18 | Monica | I guess I'll have to trust you on that one. But if it makes you happy, I'll support him in… |
| s07_e14_c09_u001 | Ross | 0.50 | Monica | 0.20 | Monica | Feeling great, thanks for asking! I can't believe another year has passed already. |
| s05_e05_c06_u001 | Ross | 0.50 | Monica | 0.68 | Monica | Well, I guess I'll just pack my things then. I didn't realize this was such a difficult si… |
| s02_e23_c13_u001 | Ross | 0.56 | Monica | 0.48 | Monica | That would be great, thank you. |
| s02_e04_c04_u001 | Ross | 0.56 | Monica | 0.22 | Monica | Exactly. The anticipation, the longing, the build-up. It's intoxicating. |
| s02_e04_c04_u001 | Ross | 0.41 | Monica | 0.10 | Monica | I believe they do, in their own way. It's a power play, a test even. If a woman truly want… |
| s02_e16_c14_u001 | Monica | 0.48 | Monica | 0.35 | Monica | I'm not quite sure what you mean by "it." Could you please clarify? |
| s02_e15_c12_u001 | Ross | 0.35 | Monica | 0.42 | Monica | Alright, alright, let's just go then. But we're doing it another night, I'm telling you. |
| s03_e11_c11_u001 | Ross | 0.56 | Monica | 0.29 | Monica | Person D? I thought you meant Person D. I can't believe Person D didn't call. It's unusual… |
