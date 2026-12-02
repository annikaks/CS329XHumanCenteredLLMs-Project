# Final scoring: 535 conversations

Judges: Rachel voice = Qwen3-8B LoRA (Tinker); partner = TF-IDF + logistic regression (6 partners).

| | Real Rachel line | Generated line | Difference (95% CI) |
|---|---|---|---|
| Mean P(Rachel's voice) | 0.55 | 0.35 | +0.20 (+0.18 to +0.22) |
| Lines judged Rachel (P > 0.5) | 325/535 | 102/535 | |
| Ross vs Monica classified correctly | 0.31 | 0.32 | -0.01 (-0.03 to +0.01) |
| Mean P(true partner), 6-way | 0.16 | 0.16 | |

Ross vs Monica classification (rows = true partner):

| | Real: →Ross | Real: →Monica | Generated: →Ross | Generated: →Monica |
|---|---|---|---|---|
| Ross | 7 | 366 | 14 | 359 |
| Monica | 2 | 160 | 4 | 158 |

## Per conversation

| id | partner | real P(R) | real → | gen P(R) | gen → | generated line |
|---|---|---|---|---|---|---|
| s03_e12_c15_u001 | Ross | 0.36 | Monica | 0.50 | Ross | Really? And you're taking Person D with you? [Other Person]: Yeah, she seems nice. Person … |
| s03_e05_c11_u001 | Ross | 0.56 | Monica | 0.35 | Monica | Oh, you're the one then? I was just wondering who was speaking. How can I help you? |
| s09_e05_c12_u000 | Ross | 0.38 | Monica | 0.50 | Monica | I'm sorry, I didn't mean to bring that up. I've just been thinking about Person D a lot la… |
| s10_e17_c04_u000 | Ross | 0.28 | Monica | 0.29 | Ross | Hey there! How's your day going? Is there something specific you'd like to talk about? I'm… |
| s02_e03_c09_u001 | Monica | 0.58 | Monica | 0.56 | Monica | Oh, I don't know. What are you thinking about? Let's see if it's something I'd be up for. |
| s04_e15_c08_u001 | Monica | 0.45 | Monica | 0.53 | Monica | Person D seemed a bit flustered when I showed him the cufflinks. I think he might have a h… |
| s07_e16_c05_u001 | Ross | 0.53 | Monica | 0.32 | Monica | Well, maybe it was just a harmless prank. But I'll make sure he knows it's not a good idea… |
| s02_e03_c09_u001 | Monica | 0.62 | Monica | 0.68 | Monica | Oh, that's a great idea! Let me just finish up this report and then we can give it a go. |
| s03_e21_c08_u001 | Ross | 0.56 | Monica | 0.50 | Monica | Alright then, I'll manage on my own. Goodbye. |
| s03_e11_c11_u001 | Ross | 0.44 | Monica | 0.59 | Monica | Yes, he did. I guess he wanted to make sure we could keep in touch easily. |
| s03_e15_c04_u001 | Ross | 0.80 | Monica | 0.53 | Ross | Oh, hi there. How was your day? [Other Person]: It was good, just busy as usual. How about… |
| s10_e17_c02_u000 | Ross | 0.50 | Monica | 0.29 | Ross | Hey there! How's your day going? Is there something specific you'd like to talk about? I'm… |
| s05_e10_c06_u001 | Monica | 0.53 | Monica | 0.59 | Monica | You know what? You're right. I'll give it a try. But I still think there's something there… |
| s03_e19_c06_u001 | Ross | 0.87 | Monica | 0.32 | Monica | I'm not trying to hurt you. I just thought you might want your things back. I found them i… |
| s02_e02_c08_u001 | Monica | 0.76 | Monica | 0.47 | Monica | Hmm, that is quite a mystery. Have you checked your account balance yet? |
| s10_e04_c03_u000 | Ross | 0.82 | Monica | 0.13 | Monica | I'm sorry, but I don't think that's an appropriate solution. Let's try to find a way to ge… |
| s04_e05_c12_u001 | Monica | 0.56 | Monica | 0.35 | Monica | Why not? Is there a reason? I'd really appreciate it if you could explain. |
| s10_e09_c05_u000 | Ross | 0.83 | Monica | 0.59 | Monica | Person C: Wait, where are you going? Person A: Why don't you tell me, Person C? What's goi… |
| s05_e01_c08_u001 | Ross | 0.47 | Monica | 0.59 | Monica | Well, I guess I'll just have to wait it out then. Do you have any suggestions for passing … |
| s10_e09_c05_u000 | Ross | 0.89 | Monica | 0.38 | Monica | Well, I understand your preferences, but I think there might be something here that could … |
| s02_e03_c06_u001 | Monica | 0.29 | Monica | 0.35 | Monica | Well then, let's make it our space together. I'll get a clock that fits in with your decor… |
| s06_e23_c06_u001 | Monica | 0.73 | Monica | 0.50 | Monica | I'm not crying, I just... I just found out some really shocking news. I need a moment to p… |
| s03_e21_c09_u001 | Ross | 0.48 | Monica | 0.13 | Monica | Sure thing, I'd be happy to help you out. Let me lend a hand. |
| s10_e04_c03_u000 | Ross | 0.77 | Monica | 0.24 | Monica | Hey, what's up? I thought everyone had left. |
| s09_e07_c13_u000 | Ross | 0.44 | Monica | 0.50 | Monica | What do you mean by that? That's not an appropriate way to describe someone. |
| s09_e07_c13_u000 | Ross | 0.27 | Monica | 0.06 | Monica | Let's focus on the matter at hand, shall we? That comment about her sweating was a bit ina… |
| s03_e21_c09_u001 | Ross | 0.48 | Monica | 0.29 | Monica | Be more gentle with the lid, please. It's delicate. |
| s01_e05_c07_u001 | Ross | 0.44 | Monica | 0.35 | Monica | No, I've done laundry before. I just need some clarification on the best way to separate a… |
| s08_e03_c06_u001 | Ross | 0.69 | Monica | 0.24 | Monica | I've been meaning to ask you, have you seen the new exhibit at the museum? It's supposed t… |
| s09_e07_c09_u000 | Ross | 0.73 | Monica | 0.22 | Monica | Oh, hello there! I was just trying to entertain my little one with a fun rap. You know, ke… |
| s01_e15_c10_u001 | Monica | 0.50 | Monica | 0.56 | Monica | Person D, I know we had a deal, but sometimes circumstances change. Let's talk about it an… |
| s05_e12_c13_u001 | Monica | 0.62 | Monica | 0.47 | Monica | Person D again? I guess it's time for another heart-to-heart. |
| s07_e24_c05_u001 | Monica | 0.32 | Monica | 0.18 | Monica | I have a condition, [Other Person]. It's called vertigo. I got it after that fall I took d… |
| s10_e15_c12_u000 | Ross | 0.65 | Monica | 0.20 | Monica | I'll think about it. Thanks for the advice. |
| s06_e23_c06_u001 | Monica | 0.53 | Monica | 0.20 | Monica | Thanks for the suggestion. I'll keep that in mind. But I think I'd rather try talking to h… |
| s07_e16_c12_u001 | Ross | 0.31 | Monica | 0.20 | Monica | Hey there! How's it going? Is everything alright? If you need to talk about anything, I'm … |
| s01_e15_c01_u001 | Monica | 0.74 | Monica | 0.38 | Monica | [Other Person], that's an interesting question. Let me take a look at it. Hmm, it seems li… |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.11 | Monica | I understand where you're coming from, but let's not let this escalate. Let's find a way t… |
| s09_e12_c09_u000 | Monica | 0.41 | Monica | 0.56 | Monica | I know you meant well, but I really can't handle seeing Person D right now. Is there a way… |
| s10_e17_c04_u000 | Ross | 0.41 | Monica | 0.53 | Monica | I can't stop thinking about it. [Other Person]: Mmhmm. Person A: Do you want to talk about… |
| s03_e21_c08_u001 | Ross | 0.20 | Monica | 0.59 | Monica | I appreciate your concern, but I really need to focus on getting ready for this dinner. Co… |
| s02_e04_c11_u001 | Ross | 0.53 | Monica | 0.31 | Monica | Alright then, good luck with that. Let me know how it goes. |
| s08_e03_c06_u001 | Ross | 0.48 | Monica | 0.44 | Monica | I see. Well, I'd still like to hear your perspective on the situation. Let's go inside and… |
| s03_e05_c14_u001 | Ross | 0.73 | Monica | 0.59 | Monica | [Other Person], let's not play games here. I remember every detail. You took ten years to … |
| s07_e16_c12_u001 | Ross | 0.62 | Monica | 0.73 | Monica | Person D, what's going on? Person [Other], what do you mean? |
| s06_e23_c06_u001 | Monica | 0.56 | Monica | 0.15 | Monica | That's an interesting perspective. I'll keep it in mind. But I think I'd rather try to und… |
| s03_e21_c08_u001 | Ross | 0.59 | Monica | 0.41 | Monica | I appreciate your concern, but I really need to go to this dinner. I'll make sure to take … |
| s09_e20_c01_u000 | Monica | 0.38 | Monica | 0.20 | Monica | What's your opinion on the new project proposal? I'm trying to decide if it's worth pursui… |
| s10_e10_c05_u000 | Ross | 0.73 | Monica | 0.62 | Monica | I know, Daddy. But I'm trying to find myself, you know? I'm not just a shoe, I can be anyt… |
| s02_e07_c11_u001 | Ross | 0.72 | Monica | 0.56 | Monica | I see. Well, if that's how you feel, then I suppose there's not much I can do about it. Go… |
| s10_e04_c03_u000 | Ross | 0.65 | Monica | 0.18 | Monica | (laughs) I think it's best if we focus on something else for now. Let's move on to a diffe… |
| s02_e04_c11_u001 | Ross | 0.41 | Monica | 0.13 | Monica | I understand. It's a big moment. Just take your time and make sure you're both ready. Good… |
| s02_e15_c12_u001 | Ross | 0.76 | Monica | 0.27 | Monica | I'm sorry to hear that. Is everything alright? If you need to talk, I'm here for you. |
| s10_e15_c01_u000 | Ross | 0.15 | Monica | 0.22 | Monica | That's a great idea. Let's celebrate then. Where can we find that bottle? |
| s10_e04_c02_u000 | Ross | 0.47 | Monica | 0.20 | Monica | Person D isn't here with us in this conversation. Let's focus on the present situation. Ho… |
| s03_e12_c15_u001 | Ross | 0.73 | Monica | 0.32 | Monica | Oh, cool. Have a great time! Let me know how it goes. |
| s04_e21_c06_u001 | Ross | 0.56 | Monica | 0.18 | Monica | Sure thing. Go ahead and share your wondering ment with me. I'll do my best to help out. |
| s06_e05_c04_u001 | Ross | 0.80 | Monica | 0.76 | Monica | [Other Person], I know we've had our differences, but this goes beyond that. I can't belie… |
| s02_e04_c04_u001 | Ross | 0.65 | Monica | 0.38 | Monica | Alright then, if you change your mind, let me know. |
| s02_e08_c08_u001 | Ross | 0.39 | Monica | 0.08 | Monica | That sounds nice, but let's not leave them behind. We'll take everyone for a walk. It'll d… |
| s05_e01_c08_u001 | Ross | 0.62 | Monica | 0.36 | Monica | I'll go get it for you. |
| s10_e15_c12_u000 | Ross | 0.65 | Monica | 0.44 | Monica | Well, I guess I was a bit ambiguous about my feelings. I mean, I was excited about the opp… |
| s03_e12_c15_u001 | Ross | 0.36 | Monica | 0.32 | Monica | That sounds great! I'm sure they'll have a blast. |
| s10_e17_c02_u000 | Ross | 0.53 | Monica | 0.29 | Monica | That's interesting. Maybe you should put those new moves to good use. Good luck at work! |
| s04_e24_c19_u001 | Ross | 0.59 | Monica | 0.32 | Monica | It's great to see you again. How have you been? |
| s06_e05_c04_u001 | Ross | 0.32 | Monica | 0.78 | Monica | [Other Person], I can't believe you did that without telling me first. I need to understan… |
| s02_e04_c11_u001 | Ross | 0.62 | Monica | 0.10 | Monica | I think I've got it now. Let's try something new. How about we surprise each other with sm… |
| s01_e04_c05_u001 | Monica | 0.56 | Monica | 0.27 | Monica | That sounds interesting. Let me give it a try. |
| s03_e25_c05_u001 | Ross | 0.53 | Monica | 0.22 | Monica | If that's the rule this weekend, then we'll follow it. But why the sudden objection? |
| s02_e19_c11_u001 | Monica | 0.38 | Monica | 0.47 | Monica | Person D and I have had our misunderstandings, but that was a long time ago. Let's focus o… |
| s05_e01_c08_u001 | Ross | 0.80 | Monica | 0.44 | Monica | I really believe it would be best for you, [Other Person]. Take some time for yourself, re… |
| s05_e05_c06_u001 | Ross | 0.56 | Monica | 0.29 | Monica | Go on... [Other Person]: She wants a divorce. Person A: I see. I'm sorry to hear that. Is … |
| s01_e24_c08_u001 | Monica | 0.71 | Monica | 0.17 | Monica | I think it's best for both of us if we take a step back and reevaluate our relationship. I… |
| s07_e16_c05_u001 | Ross | 0.41 | Monica | 0.38 | Monica | Oh, do I now? Let's hear it. |
| s04_e14_c09_u001 | Monica | 0.44 | Monica | 0.27 | Monica | Person D is charming, isn't she? But remember, everyone has their unique qualities that ma… |
| s03_e21_c08_u001 | Ross | 0.68 | Monica | 0.41 | Monica | Really? You think so? I'll have to remember that for next time. Thanks! |
| s02_e16_c14_u001 | Ross | 0.59 | Monica | 0.27 | Monica | (laughs) Well, I'll have to take that as a compliment, I suppose. But no, it's not a tatto… |
| s05_e01_c08_u001 | Ross | 0.55 | Monica | 0.42 | Monica | (taking the offered item) Thanks! I'll make sure to get it done as soon as possible. |
| s06_e13_c08_u001 | Ross | 0.67 | Monica | 0.69 | Monica | What? No, I didn't. Why would you think that? |
| s10_e15_c12_u000 | Ross | 0.47 | Monica | 0.53 | Monica | Yes, I am! I can't wait to see how it all turns out. |
| s09_e08_c01_u000 | Ross | 0.12 | Monica | 0.35 | Monica | [laughs] I see what you did there, [Other Person]. But seriously, I think it would be good… |
| s08_e03_c06_u001 | Ross | 0.62 | Monica | 0.32 | Monica | I see what you mean, but I think we should give our relationship a chance. Let's talk more… |
| s07_e06_c01_u001 | Monica | 0.53 | Monica | 0.32 | Monica | Absolutely, I value both of you as well. What's on your mind? |
| s03_e15_c04_u001 | Ross | 0.85 | Monica | 0.44 | Monica | That would be great, thank you so much for offering. I really appreciate it. But I think I… |
| s05_e01_c08_u001 | Ross | 0.68 | Monica | 0.35 | Monica | So, what do we do now? |
| s09_e07_c04_u000 | Ross | 0.73 | Monica | 0.38 | Monica | (sighs) I see. Well, I guess it's important to keep things fresh and fun for the baby too.… |
| s02_e09_c04_u001 | Ross | 0.59 | Monica | 0.28 | Monica | Alright, I'll make a list, but let's make it a positive one. I'll write down all the good … |
| s01_e01_c13_u001 | Monica | 0.48 | Monica | 0.24 | Monica | I saved up for them. It took some time, but they were worth it. |
| s03_e12_c15_u001 | Ross | 0.68 | Monica | 0.22 | Monica | That's great. It's always nice to find common ground with someone, especially when it come… |
| s09_e21_c02_u000 | Monica | 0.65 | Monica | 0.29 | Monica | No, I don't want to go hunting. But I do want a massage. I'll just go to a local spa inste… |
| s03_e19_c06_u001 | Ross | 0.62 | Monica | 0.44 | Monica | I'm sorry, but I can't continue this relationship anymore. I've been giving it a lot of th… |
| s02_e15_c12_u001 | Ross | 0.68 | Monica | 0.24 | Monica | Hello there! How can I help you today? Is everything alright? If you need to talk about so… |
| s02_e02_c08_u001 | Monica | 0.64 | Monica | 0.41 | Monica | Wait a minute. You were shopping with Julie, but you're brother's girlfriend? That's not r… |
| s07_e06_c01_u001 | Monica | 0.55 | Monica | 0.10 | Monica | I understand, but we're here for you. Let's explore some options together. What are your t… |
| s03_e21_c08_u001 | Ross | 0.59 | Monica | 0.24 | Monica | I think I might have overdone it this time. Maybe I should take a break. |
| s02_e04_c11_u001 | Ross | 0.76 | Monica | 0.24 | Monica | I guess everyone has their own preferences. Goodnight. |
| s09_e20_c01_u000 | Monica | 0.68 | Monica | 0.47 | Monica | I'm not even going there. Let's just drop it, okay? |
| s01_e24_c08_u001 | Monica | 0.53 | Monica | 0.68 | Monica | Person C gave me a beautiful skirt for my birthday. |
| s07_e16_c10_u001 | Ross | 0.48 | Monica | 0.15 | Monica | I'm not at liberty to disclose that information. It's a private matter between Carol and m… |
| s07_e06_c01_u001 | Monica | 0.64 | Monica | 0.53 | Monica | Person D as your maid of honor? That's an interesting thought. Have you considered asking … |
| s07_e16_c10_u001 | Ross | 0.41 | Monica | 0.12 | Monica | I'm sorry, I didn't realize that the actions I was modeling were causing discomfort for yo… |
| s10_e04_c03_u000 | Ross | 0.73 | Monica | 0.20 | Monica | [sighs] I know, but it still feels wrong. And I can't help but think that these early expe… |
| s03_e25_c05_u001 | Monica | 0.65 | Monica | 0.62 | Monica | [Laughs] No, not at all. We're just discussing some design ideas for her new shoes. |
| s03_e25_c05_u001 | Ross | 0.65 | Monica | 0.65 | Monica | [Other Person], I understand where you're coming from, but let's try to find a middle grou… |
| s02_e08_c08_u001 | Ross | 0.44 | Monica | 0.24 | Monica | I know you are, and I appreciate it. But let's not jump to conclusions or make assumptions… |
| s01_e01_c13_u001 | Monica | 0.41 | Monica | 0.44 | Monica | Well, I've been saving up for a while now. It's my money, after all. |
| s03_e11_c11_u001 | Ross | 0.78 | Monica | 0.20 | Monica | I appreciate your support, but I think it's best if I handle this myself. I'll let you kno… |
| s01_e05_c07_u001 | Ross | 0.67 | Monica | 0.22 | Monica | Hey there, just had a bit of a misunderstanding with someone. Nothing major, just need to … |
| s03_e19_c06_u001 | Ross | 0.47 | Monica | 0.38 | Monica | I'm not letting go of my T-shirt, it's a part of me. You can't make me feel petty for lovi… |
| s02_e04_c04_u001 | Ross | 0.58 | Monica | 0.35 | Monica | I didn't mean to upset you. Let's talk about it. |
| s02_e15_c12_u001 | Ross | 0.39 | Monica | 0.22 | Monica | Alright then, I'll see you around. Let's not make a scene about this. |
| s10_e15_c01_u000 | Ross | 0.69 | Monica | 0.12 | Monica | That sounds exciting! Shall we celebrate with a glass of champagne instead? I've heard the… |
| s05_e01_c08_u001 | Ross | 0.56 | Monica | 0.32 | Monica | [pauses, considering] Alright, I'll go with you. But I'm not promising anything about the … |
| s02_e05_c07_u001 | Monica | 0.41 | Monica | 0.42 | Monica | Are you okay? That must have been quite a fall. |
| s08_e03_c06_u001 | Ross | 0.35 | Ross | 0.18 | Monica | I value our friendship too much to risk it with something that might not work out. Let's j… |
| s03_e21_c09_u001 | Ross | 0.62 | Monica | 0.47 | Monica | What are you talking about? This amount is perfectly reasonable for the services provided. |
| s02_e16_c14_u001 | Ross | 0.27 | Monica | 0.41 | Monica | Yeah, I did. It's not a dot, it's a tattoo of a lily. |
| s05_e01_c08_u001 | Ross | 0.52 | Monica | 0.35 | Monica | Great, let's plan a time to meet up and catch up soon! |
| s01_e21_c02_u001 | Monica | 0.47 | Monica | 0.24 | Monica | You know what? Let's try this instead. Why don't we go out and buy those art supplies toge… |
| s04_e24_c19_u001 | Monica | 0.72 | Monica | 0.44 | Ross | [Other Person], what should I do? [Other Person]: Just uh, do the right thing. Person A: W… |
| s04_e24_c19_u001 | Ross | 0.59 | Monica | 0.44 | Monica | Well, maybe we should just clear the air then. I'll talk to Person D and explain it to the… |
| s06_e14_c06_u001 | Monica | 0.50 | Monica | 0.15 | Monica | Why do you think that's the case? Let's consider our options before making a decision. |
| s03_e11_c04_u001 | Monica | 0.88 | Monica | 0.35 | Monica | (sighs) I guess I'll keep at it for now. Thanks for listening. |
| s02_e02_c08_u001 | Monica | 0.55 | Monica | 0.62 | Monica | Person E, did they order a lot? Maybe that explains the high cost. |
| s09_e12_c09_u000 | Monica | 0.88 | Monica | 0.56 | Monica | That's not it at all. Person D and I have a history, and it's not a good one. I'd rather a… |
| s07_e16_c10_u001 | Ross | 0.27 | Monica | 0.36 | Monica | Hey there! I was just passing by and thought I'd stop in to say hello. How have you been? |
| s04_e15_c11_u001 | Monica | 0.55 | Monica | 0.11 | Monica | You're worrying too much about the wires. Let's focus on the bigger picture here. |
| s01_e05_c12_u001 | Ross | 0.68 | Monica | 0.20 | Monica | That's really sweet of you to sing the laundry song. I'll give it a try. But you know, if … |
| s01_e24_c08_u001 | Monica | 0.76 | Monica | 0.18 | Monica | I appreciate that, but I think it's best if we keep things the way they are for now. Let's… |
| s07_e02_c10_u001 | Monica | 0.73 | Monica | 0.24 | Monica | Wow, that's amazing news! I'd be honored to contribute to making your dream wedding a real… |
| s05_e20_c08_u001 | Monica | 0.56 | Monica | 0.47 | Monica | Person C: Where to, though? I'd like to grab a coffee first if that's okay with you. |
| s01_e05_c12_u001 | Ross | 0.59 | Monica | 0.56 | Monica | Oh no, not the pink laundry again! Let me see. (laughs) Person E, you know I can't help it… |
| s10_e09_c05_u000 | Ross | 0.35 | Monica | 0.11 | Monica | Great choice! I'm glad you like it. Let me help you find a matching belt or shoes to compl… |
| s04_e14_c09_u001 | Monica | 0.56 | Monica | 0.15 | Monica | I guess everyone has their preferences, huh? For me, it's Chantal all the way. |
| s09_e04_c07_u000 | Monica | 0.41 | Monica | 0.27 | Monica | Well, everyone has their quirks, right? Maybe your brother just finds sharks fascinating. … |
| s05_e01_c08_u001 | Ross | 0.53 | Monica | 0.13 | Monica | I know it's hard, but sometimes people's actions don't align with our expectations. It's n… |
| s04_e21_c14_u001 | Ross | 0.61 | Monica | 0.71 | Monica | You know what, [Other Person], maybe it's time to have that conversation with her. Let her… |
| s06_e09_c03_u001 | Monica | 0.50 | Monica | 0.44 | Monica | Well, if that's the case, then I suppose there's not much to discuss. Let me know if there… |
| s02_e07_c11_u001 | Ross | 0.58 | Monica | 0.32 | Monica | I'm sorry if I caused any confusion or discomfort. It was never my intention to make thing… |
| s03_e21_c09_u001 | Ross | 0.61 | Monica | 0.15 | Monica | Sure thing. Let's get this done together. |
| s02_e08_c08_u001 | Ross | 0.78 | Monica | 0.24 | Monica | Thank you for offering, but I've got it covered. Let's go. |
| s06_e05_c04_u001 | Ross | 0.48 | Monica | 0.12 | Monica | I appreciate your efforts, but I'd rather handle this myself. You just focus on your own t… |
| s04_e24_c19_u001 | Monica | 0.71 | Monica | 0.32 | Monica | I see. Well, I'll make sure to be more careful with my actions moving forward. Thank you f… |
| s08_e14_c07_u001 | Ross | 0.32 | Monica | 0.44 | Monica | I promised Mona I'd help her carry the groceries. That's all. |
| s10_e12_c05_u000 | Ross | 0.83 | Monica | 0.20 | Monica | No, not yet. But I'll keep that in mind when making my decision. Now, about your concern, … |
| s03_e21_c09_u001 | Ross | 0.41 | Monica | 0.34 | Monica | You know, maybe we should find a broom and make this easier on both of us. |
| s09_e07_c13_u000 | Ross | 0.32 | Monica | 0.18 | Monica | Alright then, let's go hit the town and find us some ladies with great derrieres! |
| s02_e04_c04_u001 | Ross | 0.39 | Monica | 0.17 | Monica | I think it's normal to feel unsure and have questions in a new relationship. It's importan… |
| s04_e01_c01_u001 | Ross | 0.41 | Monica | 0.47 | Monica | I see. Well, have you considered talking to her about this? Maybe explain how you're feeli… |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.12 | Monica | I see we're both in agreement then. Let's move past this and focus on the bigger picture. |
| s04_e05_c12_u001 | Ross | 0.47 | Monica | 0.18 | Monica | That's not very constructive, is it? Let's try to find a solution instead. |
| s05_e01_c08_u001 | Ross | 0.55 | Monica | 0.20 | Monica | I'd be happy to help you through this tough time. Let me know if there's anything specific… |
| s02_e08_c08_u001 | Ross | 0.62 | Monica | 0.24 | Monica | I see what you mean now. Let's focus on Person D's strengths. |
| s03_e19_c06_u001 | Ross | 0.47 | Monica | 0.17 | Monica | I'll keep the mug, but I'd rather not part with the T-shirt. It's not about being petty, i… |
| s01_e24_c08_u001 | Monica | 0.61 | Monica | 0.38 | Monica | No, I bought it myself. Thanks though! |
| s08_e18_c04_u001 | Ross | 0.69 | Monica | 0.20 | Monica | That's a great idea! Let's make sure everything is perfect for Person D's wedding. I'll do… |
| s02_e08_c08_u001 | Ross | 0.76 | Monica | 0.47 | Monica | Why don't you let me decide that for myself? I'll go get it right now. |
| s02_e23_c13_u001 | Ross | 0.56 | Monica | 0.47 | Monica | Well, I think it would make things easier for everyone involved. What do you think? |
| s02_e07_c11_u001 | Ross | 0.35 | Monica | 0.44 | Monica | Person A might respond with a dismissive or indifferent attitude, implying that they don't… |
| s09_e20_c01_u000 | Monica | 0.61 | Monica | 0.24 | Monica | Well, I suppose it depends on the individuals involved and the nature of their friendship.… |
| s10_e10_c05_u000 | Monica | 0.41 | Monica | 0.12 | Monica | Transponding, huh? That's an interesting topic. Have you read up on it recently? Or is the… |
| s02_e03_c06_u001 | Monica | 0.34 | Monica | 0.71 | Monica | [Other Person], I think this lamp adds character to the room. We don't have to match every… |
| s04_e21_c06_u001 | Ross | 0.76 | Monica | 0.35 | Monica | Go ahead and finish your thought. I'm here to listen. |
| s03_e19_c06_u001 | Ross | 0.82 | Monica | 0.29 | Ross | Hey there! How's your day going? Is there something specific you'd like to talk about? I'm… |
| s10_e15_c01_u000 | Ross | 0.56 | Monica | 0.29 | Monica | Great, let's sit down and discuss it calmly and rationally. |
| s09_e20_c01_u000 | Monica | 0.42 | Monica | 0.38 | Monica | Well, I mean, it really depends on the individuals involved and their dynamic, doesn't it?… |
| s02_e19_c11_u001 | Monica | 0.18 | Monica | 0.27 | Monica | Hey, is everything okay? You seemed a bit off just now. |
| s07_e16_c12_u001 | Ross | 0.71 | Ross | 0.56 | Monica | Person B, let's give them some space for now. We can talk about it later. |
| s07_e16_c10_u001 | Ross | 0.73 | Monica | 0.64 | Monica | Oh, that. It's just a little sunburn. No big deal. |
| s01_e21_c02_u001 | Monica | 0.34 | Monica | 0.44 | Monica | [Other Person], have you considered expressing your feelings to this woman? Maybe she does… |
| s04_e15_c08_u001 | Monica | 0.68 | Monica | 0.56 | Monica | No, he accidentally spilled coffee on my shirt and I had to help him clean up. But then he… |
| s01_e05_c02_u001 | Ross | 0.47 | Monica | 0.15 | Monica | That's a bit unexpected, but sure, why not? Let's make it a triple date at Laundromat. |
| s02_e04_c04_u001 | Ross | 0.28 | Monica | 0.65 | Monica | Oh, hello there. I didn't see you come in. How have you been? |
| s04_e21_c14_u001 | Ross | 0.76 | Monica | 0.27 | Monica | Well, it's up to you. But have you considered talking to her about how you feel? Sometimes… |
| s01_e04_c05_u001 | Monica | 0.47 | Monica | 0.27 | Monica | That sounds great, but I should probably get back to work soon. Let's save it for another … |
| s02_e08_c08_u001 | Ross | 0.73 | Monica | 0.17 | Monica | I think I need a little more context to fully understand where you're coming from. Could y… |
| s01_e04_c05_u001 | Monica | 0.50 | Monica | 0.24 | Monica | Alright, put them on speakerphone. I'll handle this. |
| s08_e04_c06_u001 | Ross | 0.67 | Monica | 0.17 | Monica | Hey there, no thanks, I'm good for now. But, you know, I've been meaning to ask, have you … |
| s02_e08_c05_u001 | Monica | 0.44 | Monica | 0.29 | Ross | Hey there! How's your day going? Is there something specific you'd like to talk about? I'm… |
| s10_e15_c12_u000 | Ross | 0.58 | Monica | 0.24 | Monica | I appreciate your perspective, but I think I'll give it some more thought before making a … |
| s07_e16_c05_u001 | Ross | 0.56 | Monica | 0.35 | Monica | Person D learned a new trick, huh? Well, what's the trick and why is there a problem with … |
| s10_e04_c03_u000 | Ross | 0.38 | Monica | 0.27 | Monica | Thanks, [Other Person]. I guess even the best drivers make mistakes sometimes. I'll make s… |
| s05_e04_c01_u001 | Monica | 0.41 | Monica | 0.47 | Monica | Well, I guess it's not my business then. Good luck with that! |
| s03_e25_c05_u001 | Ross | 0.42 | Monica | 0.62 | Monica | Oh, no, not at all. I just thought you might like another one. You seemed to enjoy the las… |
| s02_e07_c11_u001 | Ross | 0.42 | Monica | 0.35 | Monica | Well, everyone has their own preferences. If it's not something that sparks your interest,… |
| s02_e08_c08_u001 | Ross | 0.68 | Monica | 0.50 | Monica | Oh, how is Person D doing? I haven't seen them in a while. |
| s05_e05_c06_u001 | Ross | 0.59 | Monica | 0.35 | Monica | I see. Well, everyone's situation is unique, and what works for one person might not work … |
| s03_e19_c06_u001 | Ross | 0.56 | Monica | 0.20 | Monica | I understand. Let's pack up the rest of your things then. We can go our separate ways, but… |
| s03_e19_c06_u001 | Ross | 0.32 | Monica | 0.68 | Monica | I see. Well, if you love it so much, then keep it. I'll get another one. |
| s05_e01_c08_u001 | Ross | 0.64 | Monica | 0.32 | Monica | No problem, I'll go back and get it for you. |
| s03_e25_c05_u001 | Ross | 0.53 | Monica | 0.22 | Monica | Why are we arguing over this rule? Let's find a compromise. |
| s04_e24_c19_u001 | Monica | 0.58 | Monica | 0.62 | Monica | Whoa, wait, listen, I think I'm just gonna talk to [Other Person] about what they meant. |
| s05_e01_c08_u001 | Ross | 0.67 | Monica | 0.32 | Monica | Well then, I guess I'll be here for a while longer. Let me know if there's anything I can … |
| s03_e21_c09_u001 | Ross | 0.44 | Monica | 0.18 | Monica | Great. Just make sure you don't press too hard. It's important to be gentle with the paint… |
| s10_e09_c02_u000 | Ross | 0.82 | Monica | 0.20 | Monica | Hey there! How's it going? Is everything alright? If you need to talk about anything, I'm … |
| s10_e15_c12_u000 | Ross | 0.74 | Monica | 0.53 | Ross | I can't believe I'm actually doing this. Packing my bags for Paris... It's not like I have… |
| s10_e17_c04_u000 | Ross | 0.47 | Monica | 0.53 | Monica | Good morning, [Other Person]. How's your day starting out? |
| s07_e02_c10_u001 | Monica | 0.79 | Monica | 0.15 | Monica | What's got you so worked up? Let's take a deep breath and figure this out together. |
| s03_e19_c06_u001 | Ross | 0.47 | Monica | 0.56 | Monica | Well, if you really love it that much, I guess it's your decision. But please, let me know… |
| s09_e07_c13_u000 | Ross | 0.13 | Monica | 0.32 | Monica | Well, I guess we're in sync today. Let's keep the positive energy going! |
| s03_e07_c14_u001 | Ross | 0.68 | Monica | 0.80 | Monica | Person B, wait, don't go. Let me help you out here. Just tell him the truth, it's not a bi… |
| s02_e07_c11_u001 | Ross | 0.44 | Monica | 0.62 | Monica | Well, if that's what you want, I guess I'll just let it go then. Good luck with your new r… |
| s04_e01_c01_u001 | Ross | 0.68 | Monica | 0.27 | Monica | Alright, take care. Let me know if there's anything I can do to help. Goodbye! |
| s02_e10_c04_u001 | Monica | 0.47 | Monica | 0.64 | Monica | Oh, no. What's wrong with Person D? I'll go check on them. |
| s05_e20_c08_u001 | Monica | 0.64 | Monica | 0.73 | Monica | [Other Person], come on, we can't just let it go like this. Let's try to find a way to mak… |
| s02_e04_c04_u001 | Ross | 0.28 | Monica | 0.62 | Monica | Person B: Where are you going, Person A? Person A: Just out for a walk. Person B: Alone? P… |
| s10_e17_c02_u000 | Ross | 0.22 | Monica | 0.35 | Monica | Thanks, [Other Person]. I'll see you soon. Goodnight. |
| s02_e04_c04_u001 | Ross | 0.47 | Monica | 0.29 | Monica | Sure thing. What's on your mind? |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.53 | Monica | Yes, I do. May I ask what this is regarding? |
| s08_e03_c06_u001 | Ross | 0.73 | Monica | 0.13 | Monica | I appreciate the offer, but I think it's best if we keep things professional between us. L… |
| s05_e12_c13_u001 | Monica | 0.56 | Monica | 0.29 | Monica | That's interesting. Good for you, making the most of opportunities. Let me know if you nee… |
| s01_e01_c01_u001 | Monica | 0.50 | Monica | 0.59 | Monica | I know, I know. But I couldn't help it. I felt like I needed to tell someone, and you're t… |
| s01_e09_c10_u001 | Monica | 0.24 | Monica | 0.27 | Monica | Let me check the oven temperature. I might have set it too high or too low. |
| s10_e12_c05_u000 | Ross | 0.72 | Monica | 0.62 | Monica | [Other Person], I appreciate your enthusiasm, but I need to consider this carefully. Let m… |
| s03_e21_c08_u001 | Ross | 0.29 | Monica | 0.24 | Monica | I know you're concerned, but I can handle this. Let me take care of it. |
| s01_e05_c12_u001 | Ross | 0.48 | Monica | 0.10 | Monica | That's great news! I'll come help you fold it. After all, every little thing we do togethe… |
| s09_e21_c02_u000 | Monica | 0.32 | Monica | 0.29 | Monica | I know, but maybe I could use it myself? Or give it to someone else as a gift? |
| s01_e04_c05_u001 | Monica | 0.72 | Monica | 0.47 | Monica | Oh, okay. I'll take care of it. Thanks for letting me know. |
| s10_e04_c03_u000 | Ross | 0.58 | Monica | 0.18 | Monica | I understand your perspective, but let's try to make the best of this situation. We could … |
| s07_e16_c10_u001 | Ross | 0.56 | Monica | 0.32 | Monica | Yes, we go way back. Why do you ask? |
| s04_e04_c01_u001 | Monica | 0.55 | Monica | 0.20 | Monica | I'll take care of it from now on. Thanks for letting me know. |
| s04_e23_c02_u001 | Ross | 0.56 | Monica | 0.27 | Monica | I'd love to, but I have some important commitments here that I can't ignore. Maybe next ti… |
| s05_e12_c13_u001 | Monica | 0.56 | Monica | 0.38 | Monica | I'm glad you're not upset. I'll be back in a bit to return it. Thanks! |
| s01_e05_c12_u001 | Ross | 0.82 | Monica | 0.47 | Monica | [Other Person], I'll take care of it. Let me see the load. |
| s10_e09_c05_u000 | Ross | 0.59 | Monica | 0.41 | Monica | Absolutely, [Other Person]. I'll make sure to get you some great items that will look fant… |
| s02_e08_c08_u001 | Ross | 0.50 | Monica | 0.17 | Monica | I see, so you're not completely bonkers then? Just a little? I'll keep that in mind. |
| s08_e20_c01_u001 | Monica | 0.47 | Monica | 0.53 | Monica | Oh no, we can't forget my mom! Quick, let's call her and invite her over. |
| s02_e04_c11_u001 | Ross | 0.50 | Monica | 0.27 | Monica | Well, if you're unsure, it might be a good idea to communicate beforehand. But ultimately,… |
| s01_e24_c08_u001 | Monica | 0.88 | Monica | 0.56 | Monica | Yes, I know. I'll make sure to pick them up. Thanks for reminding me. |
| s07_e24_c05_u001 | Monica | 0.50 | Monica | 0.12 | Monica | I see, congratulations on your wedding day. I wish you both a happy life together. It's no… |
| s02_e02_c08_u001 | Monica | 0.52 | Monica | 0.32 | Monica | That's quite an expense for a solo lunch. Did someone steal your credit card? |
| s10_e04_c03_u000 | Ross | 0.35 | Monica | 0.17 | Monica | That's a great idea. Let me give it a try. (Pauses) Hmm, how about we turn it into a "Slee… |
| s09_e21_c02_u000 | Monica | 0.58 | Monica | 0.47 | Monica | (looking at the object) I'm not sure. Can you tell me more about it? |
| s04_e23_c02_u001 | Ross | 0.68 | Monica | 0.22 | Monica | I wish I could, but I have some important things to take care of here. Maybe next time. |
| s04_e05_c12_u001 | Ross | 0.59 | Monica | 0.68 | Monica | [Other Person], I didn't mean to upset you. Let's talk about it and find a solution. |
| s10_e04_c04_u000 | Ross | 0.61 | Monica | 0.29 | Monica | Yes, I'm ready. Let's get started. |
| s02_e03_c06_u001 | Monica | 0.59 | Monica | 0.85 | Monica | [Other Person], you know what? Let's compromise. How about we add this lamp to the living … |
| s05_e12_c13_u001 | Monica | 0.59 | Monica | 0.53 | Monica | Oh, I see. Well, good for you then. Keep up the good work. And about the lamp, can I still… |
| s08_e18_c04_u001 | Ross | 0.18 | Monica | 0.24 | Monica | Nothing much, just making sure Person D's photos are well-documented. You know how forgetf… |
| s05_e01_c08_u001 | Ross | 0.59 | Monica | 0.35 | Monica | I think it would be best if you took some time for yourself. Clear your head. Come back wh… |
| s07_e06_c08_u001 | Ross | 0.59 | Ross | 0.29 | Monica | Well, I suppose I should give it a try. But before I begin, I'd like to take a moment to t… |
| s10_e10_c05_u000 | Ross | 0.80 | Monica | 0.35 | Monica | Person D is a musician. |
| s03_e05_c14_u001 | Ross | 0.68 | Monica | 0.35 | Monica | Then why didn't you tell me you were going to do it? [Other Person]: I don't know, I just … |
| s05_e22_c04_u001 | Monica | 0.36 | Monica | 0.27 | Ross | Really? Can I see it up close? [Other Person]: I'm not sure that's a good idea. Person A: … |
| s08_e04_c06_u001 | Ross | 0.52 | Monica | 0.26 | Monica | Hey there! No, I'm good, thanks for asking. Just enjoying the view for now. How about you? |
| s07_e16_c12_u001 | Ross | 0.88 | Monica | 0.22 | Monica | Of course, no problem at all. I'll be happy to help out. Let me know how long you'll be an… |
| s02_e01_c07_u001 | Ross | 0.38 | Monica | 0.27 | Monica | Who is "he" that you're referring to? I'd like to make sure I have all the information bef… |
| s06_e09_c03_u001 | Monica | 0.29 | Monica | 0.12 | Monica | Thank you for your trust, [Other Person]. I won't let you down. |
| s10_e04_c03_u000 | Ross | 0.41 | Monica | 0.18 | Monica | That's amazing news! I'm so proud of her. Let's celebrate this achievement together. |
| s05_e05_c06_u001 | Ross | 0.71 | Ross | 0.15 | Monica | I'm here for you, [Other Person]. It's not easy, I know. But we'll find a way to make this… |
| s10_e16_c11_u000 | Ross | 0.58 | Monica | 0.27 | Monica | I'm sorry, I didn't mean to upset you. Let's talk about this calmly. Why do you feel you d… |
| s10_e12_c05_u000 | Ross | 0.44 | Monica | 0.10 | Monica | I understand your concern, but let's focus on the groomsman issue first. We can discuss yo… |
| s09_e07_c04_u000 | Ross | 0.78 | Monica | 0.24 | Monica | I've been meaning to ask you, have you seen the new exhibit at the museum? It's supposed t… |
| s07_e24_c05_u001 | Monica | 0.76 | Monica | 0.56 | Monica | I'm so clumsy today. I didn't see that step. Are you okay? I think I'm alright. Let me get… |
| s02_e04_c11_u001 | Ross | 0.35 | Monica | 0.29 | Monica | It's important to remember that every situation is unique, and my approach may vary depend… |
| s05_e21_c04_u001 | Monica | 0.62 | Monica | 0.29 | Monica | Oh, just a little roughhousing with the kids. Nothing to worry about. |
| s07_e24_c05_u001 | Monica | 0.53 | Monica | 0.27 | Monica | Come on, just a quick bite to eat before we head to the hotel. It'll make our evening bett… |
| s01_e05_c07_u001 | Ross | 0.82 | Monica | 0.15 | Monica | Separate what? I'll need more context to give you an accurate response. |
| s02_e04_c04_u001 | Ross | 0.65 | Monica | 0.10 | Monica | It's okay, I get it. It takes time to adjust to new relationships and sexual experiences. … |
| s09_e07_c04_u000 | Ross | 0.38 | Monica | 0.17 | Monica | That's amazing! I wish I could have been there to see it. What a great way to make someone… |
| s06_e05_c04_u001 | Ross | 0.59 | Monica | 0.73 | Monica | That's wonderful, dear. Thank you so much for taking care of this. I really appreciate it. |
| s02_e04_c11_u001 | Ross | 0.35 | Monica | 0.17 | Monica | Well, I think communication is key in situations like these. It might be a good idea to di… |
| s10_e15_c12_u000 | Ross | 0.59 | Monica | 0.53 | Monica | Should I take it? [Other Person]: It's your call. Person A: I mean, I've been thinking abo… |
| s04_e05_c12_u001 | Monica | 0.62 | Monica | 0.17 | Monica | I'll be right back with the cough drops. But first, I need to find Amanda. Is she with you… |
| s09_e07_c09_u000 | Ross | 0.68 | Ross | 0.13 | Monica | I recited a rap for Emma, and it made her laugh. It's a silly song about appreciating the … |
| s02_e16_c14_u001 | Ross | 0.52 | Monica | 0.18 | Monica | I suppose, but I'll need to check first. It's been a while, after all. |
| s08_e22_c07_u001 | Ross | 0.50 | Monica | 0.47 | Monica | Have you seen my phone charger? I seem to have misplaced it again. [Other Person]: Let me … |
| s02_e02_c08_u001 | Monica | 0.83 | Monica | 0.56 | Monica | Well, if that's the case, then maybe you should work on being more careful next time. |
| s06_e05_c04_u001 | Ross | 0.94 | Monica | 0.17 | Monica | Three failed marriages? That's not the reason for this. Let's focus on the issue at hand. |
| s05_e10_c06_u001 | Monica | 0.27 | Monica | 0.50 | Monica | I'm not saying it was a official relationship, but we had something special, don't you rem… |
| s05_e21_c04_u001 | Monica | 0.56 | Monica | 0.09 | Monica | I'm just saying, it seems like a lot of effort for something that may not even matter in t… |
| s03_e16_c06_u001 | Ross | 0.82 | Monica | 0.35 | Monica | Hey there! What's up? How have you been? |
| s02_e07_c11_u001 | Ross | 0.53 | Monica | 0.56 | Monica | [Other Person], I know it's not easy for either of us. But we can't change the past. Let's… |
| s10_e15_c12_u000 | Ross | 0.45 | Monica | 0.18 | Monica | I'll give it some thought. Thanks for your input. |
| s05_e01_c08_u001 | Ross | 0.53 | Monica | 0.20 | Monica | You're welcome! Let's keep moving forward. |
| s02_e04_c04_u001 | Ross | 0.44 | Monica | 0.10 | Monica | That's right. Giving things time can often lead to the best outcomes. Patience is a virtue… |
| s02_e07_c04_u001 | Ross | 0.29 | Monica | 0.29 | Monica | That's great! I'm sure the cat will bring a lot of joy and companionship to both of you. L… |
| s09_e20_c01_u000 | Monica | 0.41 | Monica | 0.32 | Monica | I don't know, maybe it could work under certain circumstances. But it's not something I'm … |
| s01_e09_c10_u001 | Monica | 0.53 | Monica | 0.22 | Monica | Are you sure you don't have the keys in your pocket? Let's check before we miss out on the… |
| s05_e01_c08_u001 | Ross | 0.71 | Ross | 0.17 | Monica | I appreciate the offer, but I think I'll pass this time. I hope you have a great time at t… |
| s04_e15_c08_u001 | Monica | 0.50 | Monica | 0.42 | Monica | I see. Well, I'll make sure to keep a safe distance from that switch from now on. |
| s04_e24_c19_u001 | Monica | 0.62 | Monica | 0.62 | Monica | Whoa, wait, listen, I think I'm just gonna talk to [Other Person] about what they meant. |
| s08_e20_c01_u001 | Monica | 0.50 | Monica | 0.22 | Monica | That's too bad. We'll have to make do with the people who can make it. |
| s07_e24_c05_u001 | Monica | 0.62 | Monica | 0.18 | Monica | I understand. Take care and good luck with your wedding day. May it be filled with joy and… |
| s02_e07_c04_u001 | Ross | 0.35 | Monica | 0.67 | Monica | Oh, really? That's great! When are you getting it? |
| s03_e05_c11_u001 | Ross | 0.68 | Monica | 0.53 | Monica | I see. Well, if it's your list, then I suppose it's up to you to decide who's on it. |
| s05_e01_c08_u001 | Ross | 0.82 | Monica | 0.41 | Monica | Really? You're offering me a ticket? That's great news! I'll pack my bags right away. |
| s09_e07_c04_u000 | Ross | 0.76 | Monica | 0.27 | Monica | That's great! I'm glad you were able to make Person E laugh. I hope the meeting goes well … |
| s03_e16_c06_u001 | Ross | 0.38 | Monica | 0.29 | Monica | Well then, let's talk about it in person. I'll come over and explain everything. We can cl… |
| s07_e16_c05_u001 | Ross | 0.65 | Monica | 0.53 | Monica | (laughs) Well, I'll have to have a talk with Person D about that one. Thanks for letting m… |
| s02_e08_c08_u001 | Ross | 0.64 | Monica | 0.38 | Monica | I see. Well, if you're sure it's not what it might seem, then I'll trust you on that. Let … |
| s10_e04_c03_u000 | Ross | 0.78 | Monica | 0.32 | Monica | I think we should hold off on making any big decisions just yet. Let's wait and see how Pe… |
| s03_e11_c11_u001 | Ross | 0.74 | Ross | 0.20 | Monica | That's an interesting observation. I'll keep that in mind. Thanks for the tip. |
| s10_e10_c05_u000 | Ross | 0.68 | Monica | 0.09 | Monica | I know it's tough, but sometimes change is necessary. We'll make new memories in the new p… |
| s05_e07_c09_u001 | Monica | 0.45 | Monica | 0.35 | Monica | I'm sorry, but I can't do that. The gala starts at 6:30 sharp, and I have important obliga… |
| s03_e16_c02_u001 | Ross | 0.44 | Monica | 0.27 | Monica | That's my friend, Person X. We go way back. |
| s08_e03_c06_u001 | Ross | 0.56 | Monica | 0.41 | Monica | Alright, go ahead. I'll listen. |
| s09_e08_c01_u000 | Ross | 0.44 | Monica | 0.76 | Ross | Person D, it's okay. I'll be right back. [To Other Person] Yes, let's go upstairs. |
| s03_e25_c05_u001 | Ross | 0.18 | Monica | 0.22 | Monica | I understand where you're coming from, but can we try to find a compromise? Let's find a b… |
| s07_e21_c03_u001 | Monica | 0.61 | Monica | 0.18 | Monica | Take a deep breath. We'll figure this out together. What's holding you back from writing y… |
| s02_e04_c06_u001 | Ross | 0.56 | Monica | 0.32 | Monica | Person D seems to have given you some perspective then. It's good that you considered thei… |
| s09_e22_c02_u000 | Ross | 0.65 | Monica | 0.68 | Ross | Oh, hello! I was just looking for some clothes in that closet, but it seems to be empty. |
| s10_e04_c02_u000 | Monica | 0.50 | Monica | 0.22 | Monica | I appreciate your understanding, thank you. Let's make sure Person D has a wonderful first… |
| s04_e15_c11_u001 | Monica | 0.47 | Monica | 0.35 | Monica | I know, but it's an old house. Let me check the fuse box first. |
| s01_e05_c02_u001 | Ross | 0.47 | Monica | 0.13 | Monica | That's quite the coincidence. But I think I'll stick to doing my laundry alone tonight. Yo… |
| s02_e02_c08_u001 | Monica | 0.39 | Monica | 0.41 | Monica | Person C might have accidentally left the room or stepped out for a moment. Let's check on… |
| s07_e06_c01_u001 | Monica | 0.50 | Monica | 0.29 | Monica | Well, if that's how you feel, then I suppose I can't make you. But I'd still appreciate it… |
| s02_e19_c11_u001 | Monica | 0.38 | Monica | 0.08 | Monica | Alright, let's revisit question 29 then. Have I ever betrayed another goddess for a lightn… |
| s02_e02_c08_u001 | Monica | 0.68 | Monica | 0.38 | Monica | Person E is a friend of yours? Have you two been up to something? I'm just saying, I found… |
| s09_e07_c13_u000 | Ross | 0.32 | Monica | 0.35 | Monica | (laughs) Alright, alright, let's cool it down a bit here. I was just joking around. No nee… |
| s01_e05_c12_u001 | Ross | 0.41 | Monica | 0.20 | Monica | That's understandable. I remember when I had to cook my first meal after moving out of my … |
| s04_e01_c01_u001 | Ross | 0.47 | Monica | 0.50 | Monica | I see. Well, I hope it goes well for you. Let me know if there's anything I can do to help… |
| s01_e15_c10_u001 | Monica | 0.64 | Monica | 0.22 | Monica | That's too bad. We could offer to help out for a shift or two until they find a replacemen… |
| s03_e12_c15_u001 | Ross | 0.53 | Monica | 0.24 | Monica | No, not at all. It's just important to know these things, you know? I'd hate for there to … |
| s02_e02_c08_u001 | Monica | 0.64 | Monica | 0.27 | Monica | I'm not buying it. You're just trying to cover up your mistake. Let's not pretend this was… |
| s02_e07_c11_u001 | Ross | 0.50 | Monica | 0.38 | Monica | Well, if that's how you feel, then I guess we're done here. Good luck with your "stupid sh… |
| s06_e05_c10_u001 | Ross | 0.58 | Monica | 0.32 | Ross | I didn't mean it like that. I was just trying to make a point. [Other Person]: A point tha… |
| s08_e03_c06_u001 | Ross | 0.58 | Monica | 0.17 | Monica | Absolutely, it's been quite a ride. I've been trying to figure out how to approach this, b… |
| s05_e21_c04_u001 | Ross | 0.28 | Monica | 0.24 | Ross | Hey there! How's it going? Is there something specific you'd like to talk about? I'm all e… |
| s10_e15_c12_u000 | Ross | 0.82 | Monica | 0.15 | Monica | But it's not the right choice for me. I need to follow my passion. |
| s02_e02_c08_u001 | Monica | 0.62 | Monica | 0.12 | Monica | Have a great time at the park, and let me know if you need anything else. I'll be here wor… |
| s08_e20_c01_u001 | Monica | 0.58 | Monica | 0.22 | Monica | That's alright then. I'll make sure she has a good time. |
| s03_e07_c14_u001 | Ross | 0.59 | Monica | 0.35 | Monica | What's going on? You seem upset. Let's talk it out. |
| s04_e04_c01_u001 | Monica | 0.71 | Monica | 0.53 | Monica | Oh, I'm so sorry. I must have missed seeing that it was empty. I'll take it out and recycl… |
| s02_e03_c09_u001 | Monica | 0.42 | Monica | 0.50 | Monica | [Other Person], let's not change the subject. Let's play Hide the Lamp instead. |
| s01_e15_c10_u001 | Monica | 0.47 | Monica | 0.47 | Monica | I'm sorry, but I can't afford that right now. Is there any chance we could negotiate a low… |
| s10_e04_c03_u000 | Ross | 0.50 | Monica | 0.18 | Monica | What did you think of my performance? I felt a little off today. |
| s01_e09_c10_u001 | Monica | 0.53 | Monica | 0.24 | Monica | Are you sure? I remember you saying you had them earlier. We can't cook the turkey if we c… |
| s02_e03_c06_u001 | Monica | 0.53 | Monica | 0.29 | Monica | [Other Person], you're missing out on a potential masterpiece here. Let's add it to the co… |
| s02_e10_c04_u001 | Ross | 0.58 | Monica | 0.24 | Monica | I'll see you around. |
| s08_e22_c07_u001 | Ross | 0.48 | Monica | 0.73 | Monica | [Other Person], have you seen my keys lately? I seem to have misplaced them. |
| s07_e16_c05_u001 | Ross | 0.73 | Monica | 0.13 | Monica | Well, maybe it's a lesson for him then. Pranks can be harmless fun, but it's important to … |
| s02_e08_c08_u001 | Ross | 0.39 | Monica | 0.35 | Monica | I was just wondering if you have any extra tickets for the concert tonight? I'd really lov… |
| s02_e08_c03_u001 | Ross | 0.45 | Monica | 0.32 | Monica | It's good to see you too. How have you been? |
| s08_e04_c07_u001 | Ross | 0.59 | Monica | 0.22 | Monica | Why not? I'd rather they see it and understand than keep it hidden. |
| s05_e20_c08_u001 | Monica | 0.59 | Ross | 0.56 | Monica | [Other Person], I have an idea. Let's take a detour and check out that new café we've been… |
| s07_e16_c10_u001 | Ross | 0.45 | Monica | 0.59 | Monica | Oh, that? It's just a little sunburn. No big deal. |
| s02_e04_c11_u001 | Ross | 0.68 | Monica | 0.18 | Monica | Maybe we could try taking things slower, seeing where things go naturally. It might make t… |
| s05_e12_c13_u001 | Monica | 0.65 | Monica | 0.17 | Monica | I came to pick up some files for the project we're working on together. I didn't realize y… |
| s02_e05_c07_u001 | Monica | 0.42 | Monica | 0.47 | Ross | Oh, you were at a party? Who was it from? [Other Person]: It was just an accident, really.… |
| s03_e16_c06_u001 | Ross | 0.38 | Monica | 0.53 | Monica | Great, I'm glad we're on the same page then. I just want to make things clear. Person D an… |
| s02_e04_c04_u001 | Ross | 0.38 | Monica | 0.35 | Monica | I'd marry him. A man who can resist my advances is a real challenge. It's like a game of c… |
| s03_e16_c02_u001 | Ross | 0.85 | Monica | 0.47 | Monica | Person D is not here. Let's focus on our conversation. |
| s03_e21_c09_u001 | Ross | 0.44 | Monica | 0.47 | Monica | You know what? This is really difficult for me to do with just one hand. Could you please … |
| s02_e02_c08_u001 | Monica | 0.71 | Monica | 0.20 | Monica | No problem. Glad you enjoyed the lunch. Let me know if you need anything else. The kids sh… |
| s10_e17_c04_u000 | Ross | 0.59 | Monica | 0.35 | Monica | I know, right? It's like we were meant to be. I can't wait to see what the future holds fo… |
| s01_e05_c07_u001 | Ross | 0.68 | Monica | 0.47 | Monica | Wow, I had no idea it was that complicated. Thanks for the help! I'll make sure to separat… |
| s07_e16_c10_u001 | Ross | 0.24 | Monica | 0.20 | Monica | I see your point, but maybe we could find a compromise? Something that's still fun for the… |
| s03_e21_c09_u001 | Ross | 0.36 | Monica | 0.80 | Monica | [Other Person], are you suggesting I need more of this? I'll have you know, I've been wear… |
| s09_e08_c01_u000 | Ross | 0.65 | Monica | 0.17 | Monica | I understand your concerns, but I believe it's important for Person D and Person E to conn… |
| s01_e05_c02_u001 | Ross | 0.44 | Monica | 0.41 | Monica | I was planning on staying in and catching up on some work. Why do you ask? |
| s08_e04_c07_u001 | Ross | 0.24 | Monica | 0.32 | Monica | I need to make sure it's really gone before I can move on. Can I please take a look? |
| s08_e14_c07_u001 | Ross | 0.50 | Monica | 0.44 | Monica | I thought you said "I went to the movies with Mona"? I must have misunderstood. I need to … |
| s02_e10_c04_u001 | Ross | 0.65 | Monica | 0.78 | Monica | [Other Person], I think we need to have a conversation about this. Let's sit down and talk… |
| s04_e24_c19_u001 | Ross | 0.50 | Monica | 0.24 | Monica | I guess so. I just need some time to figure things out. Maybe a change of scenery will hel… |
| s05_e12_c13_u001 | Monica | 0.64 | Monica | 0.53 | Monica | Oh, I see. Well, I'm glad you're taking care of things there. Let me know if you need any … |
| s03_e05_c14_u001 | Ross | 0.56 | Monica | 0.56 | Monica | [Other Person], let's not forget who's been playing the long game here. |
| s04_e15_c11_u001 | Monica | 0.58 | Monica | 0.39 | Monica | How have you been lately? Anything new and exciting happening in your world? |
| s10_e16_c11_u000 | Ross | 0.62 | Monica | 0.27 | Monica | I'm sorry, it seems there's been a misunderstanding. I'd be happy to give you a proper goo… |
| s04_e04_c01_u001 | Monica | 0.62 | Monica | 0.22 | Monica | I'll take care of it right away. Sorry for the inconvenience. |
| s03_e21_c08_u001 | Ross | 0.53 | Monica | 0.53 | Monica | I appreciate your concern, but I really need to go to this dinner. I'll make an appointmen… |
| s10_e04_c03_u000 | Ross | 0.52 | Monica | 0.10 | Monica | I know it's not bad, but I can't help feeling like I let her down. Maybe I should make it … |
| s02_e07_c11_u001 | Ross | 0.41 | Monica | 0.32 | Monica | I'm sorry if I caused any confusion or hurt. It wasn't my intention. |
| s07_e22_c15_u001 | Ross | 0.59 | Monica | 0.29 | Monica | Well, it's not for me to say, but maybe you should find out directly from him? It's import… |
| s02_e16_c14_u001 | Ross | 0.68 | Monica | 0.29 | Monica | I'm not really in the mood to show it off right now. Maybe another time. |
| s07_e16_c12_u001 | Ross | 0.71 | Monica | 0.53 | Ross | I know, I know, but I can't let him make that mistake. He'll regret it later. [Other Perso… |
| s02_e02_c08_u001 | Monica | 0.48 | Monica | 0.59 | Monica | [Other Person], are you serious? Why didn't you tell me you were having lunch with Julie a… |
| s01_e05_c02_u001 | Ross | 0.55 | Monica | 0.41 | Monica | Person B? Let's go confront him together. |
| s05_e07_c09_u001 | Monica | 0.41 | Monica | 0.53 | Monica | Person D is here? I better go check on him. |
| s02_e09_c04_u001 | Ross | 0.85 | Monica | 0.09 | Monica | I suppose making a list could help clear things up, but let's make it a fair one. Here's w… |
| s05_e05_c06_u001 | Ross | 0.47 | Monica | 0.18 | Monica | I'll help you craft a convincing message for your partner. Just give me a moment to think … |
| s06_e14_c06_u001 | Monica | 0.35 | Monica | 0.56 | Monica | [Other Person], I think it's best if we stick to our initial decision. Let's focus on some… |
| s02_e07_c11_u001 | Ross | 0.21 | Monica | 0.38 | Monica | I see. Well, it's not like we had a formal agreement or anything. But I do understand that… |
| s04_e01_c01_u001 | Ross | 0.65 | Monica | 0.71 | Monica | [Other Person], are you sure about this? I mean, it's a big decision. Maybe you should wai… |
| s10_e09_c02_u000 | Ross | 0.53 | Monica | 0.41 | Monica | That's a great color on you! The fit is really flattering too. What occasion are you weari… |
| s04_e24_c19_u001 | Monica | 0.71 | Monica | 0.62 | Monica | Yes, now is good. I was just wondering, do you think you could help me out with something … |
| s07_e02_c10_u001 | Monica | 0.78 | Monica | 0.13 | Monica | Eight weddings? That's quite a commitment. Have you considered the cost-benefit analysis? |
| s04_e21_c28_u001 | Monica | 0.68 | Monica | 0.44 | Monica | Person D mentioned he had a family emergency, I believe him. We should respect his decisio… |
| s02_e07_c11_u001 | Ross | 0.65 | Monica | 0.56 | Monica | I see. Well, I respect your decision. Let's just move forward. |
| s10_e17_c04_u000 | Ross | 0.47 | Monica | 0.29 | Monica | I slept okay, thanks for asking. How about you? |
| s01_e15_c10_u001 | Monica | 0.44 | Monica | 0.27 | Monica | I appreciate your offer, but I've made other arrangements for today. Thank you for your un… |
| s01_e05_c07_u001 | Ross | 0.44 | Monica | 0.44 | Monica | Yes, it was. But it's not a big deal. I'll just go get another one. Thanks for asking. |
| s08_e22_c07_u001 | Ross | 0.59 | Monica | 0.45 | Monica | I'm just curious, were you this chatty and full of opinions back then? |
| s03_e16_c06_u001 | Ross | 0.38 | Monica | 0.20 | Monica | Great to see you as well. I take it you've had a chance to review the proposal I sent over… |
| s08_e04_c07_u001 | Ross | 0.36 | Monica | 0.24 | Monica | I appreciate your perspective, but I've made up my mind. I'll destroy the tape. |
| s07_e14_c09_u001 | Ross | 0.68 | Monica | 0.20 | Monica | Maybe we should save the birthday celebration for when everyone can be here. It's not fair… |
| s01_e15_c10_u001 | Monica | 0.52 | Monica | 0.15 | Monica | I'm sorry to hear that. But I can't make promises for someone else. Good luck finding a re… |
| s05_e01_c08_u001 | Ross | 0.62 | Monica | 0.27 | Monica | I guess I'll just wait it out then. Let me know if there's anything I can do to help in th… |
| s05_e01_c08_u001 | Ross | 0.61 | Monica | 0.31 | Monica | Pretty soon what, exactly? I'd appreciate a bit more clarity. |
| s10_e04_c03_u000 | Monica | 0.53 | Monica | 0.59 | Monica | Really? I had no idea. Well, I'm glad you like it. Let's savor every bite. |
| s09_e08_c01_u000 | Ross | 0.76 | Monica | 0.15 | Monica | I understand your concerns, but I think it's important for them to have a good relationshi… |
| s05_e05_c06_u001 | Ross | 0.50 | Monica | 0.35 | Monica | Sure thing, go ahead. I'm here to listen. |
| s09_e04_c07_u000 | Monica | 0.24 | Monica | 0.20 | Monica | I see, but have you considered the possibility that there could be other explanations for … |
| s02_e10_c04_u001 | Ross | 0.68 | Monica | 0.59 | Monica | Person D, nice to meet you. How did you two cross paths? |
| s06_e09_c03_u001 | Monica | 0.73 | Monica | 0.22 | Monica | I hope you're right. I'll do my best. |
| s02_e09_c04_u001 | Ross | 0.82 | Monica | 0.32 | Monica | A list about you? Why would that make me feel better? I'm not sure I follow. Could you ple… |
| s02_e07_c11_u001 | Ross | 0.44 | Monica | 0.73 | Monica | You know what, [Other Person], maybe we both should have communicated better. Let's talk a… |
| s02_e04_c04_u001 | Ross | 0.52 | Monica | 0.24 | Monica | Well, everyone has their preferences and quirks in relationships. It's important to commun… |
| s01_e15_c01_u001 | Monica | 0.56 | Monica | 0.29 | Monica | Of course, happy to help. Enjoy your cider! |
| s02_e05_c07_u001 | Ross | 0.44 | Monica | 0.35 | Monica | Hey there! How can we help you today? |
| s07_e16_c10_u001 | Ross | 0.18 | Monica | 0.07 | Monica | I understand your concerns. I'll make sure to avoid teaching that particular game in the f… |
| s07_e22_c15_u001 | Ross | 0.38 | Monica | 0.18 | Monica | [laughs] I don't think it's Sergeant Sagittarius, but I do think it's worth having a conve… |
| s02_e08_c08_u001 | Ross | 0.65 | Monica | 0.41 | Monica | I'm not the one who ordered a coat. You might want to check with the person who did. |
| s03_e25_c05_u001 | Monica | 0.73 | Monica | 0.22 | Monica | That's not what's happening here. Let's clear this up before things get out of hand. |
| s05_e21_c04_u001 | Monica | 0.48 | Monica | 0.32 | Monica | My cat got out and we had a little tussle. Nothing serious. |
| s05_e01_c08_u001 | Ross | 0.55 | Monica | 0.29 | Monica | I believe in you, [Other Person]. It's a great opportunity. |
| s09_e07_c13_u000 | Ross | 0.27 | Monica | 0.13 | Monica | Let's focus on the task at hand, shall we? |
| s05_e05_c06_u001 | Ross | 0.78 | Monica | 0.50 | Monica | I see. Well, I'll respect your decision. Good luck with your marriage. |
| s09_e07_c13_u000 | Ross | 0.35 | Monica | 0.29 | Monica | That's good to hear. I was just curious. |
| s01_e04_c05_u001 | Monica | 0.41 | Monica | 0.47 | Monica | I'm here, I didn't go anywhere. Let me just check my account statement and see what's goin… |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.41 | Monica | Alright then, I'll start packing up my things. Let me know if there's anything specific yo… |
| s08_e14_c07_u001 | Ross | 0.53 | Monica | 0.61 | Monica | Mona went with you to the movies? I thought you said you were alone. |
| s09_e05_c12_u000 | Ross | 0.53 | Monica | 0.32 | Monica | Person E seems to be in need of attention. I'll be right here with you. Don't worry about … |
| s01_e04_c05_u001 | Monica | 0.76 | Monica | 0.32 | Monica | Alright, I'll call them back and explain the situation. Thank you for bringing this to my … |
| s03_e16_c06_u001 | Ross | 0.50 | Monica | 0.24 | Monica | I'll see you then. Goodnight. |
| s02_e08_c08_u001 | Ross | 0.65 | Monica | 0.22 | Monica | Really? I'd be happy to hear your constructive feedback and suggestions for improvement. L… |
| s07_e06_c01_u001 | Monica | 0.47 | Monica | 0.18 | Monica | That's an interesting solution. I'll have to think about it. |
| s02_e08_c08_u001 | Ross | 0.67 | Monica | 0.65 | Monica | You know what? I've had enough of this. I'm going to get that paper and read it myself. If… |
| s06_e13_c08_u001 | Ross | 0.62 | Monica | 0.20 | Monica | I'm glad you feel that way. Maybe you two will hit it off after all. Good luck! |
| s10_e09_c02_u000 | Ross | 0.80 | Monica | 0.27 | Monica | I'm not sure it's the best choice for you. It might be a bit too revealing for certain occ… |
| s05_e01_c08_u001 | Ross | 0.61 | Monica | 0.44 | Monica | Great decision, [Other Person]! I'll help you pack and make sure you have everything you n… |
| s07_e16_c12_u001 | Ross | 0.18 | Monica | 0.62 | Monica | Person D, I can't lie to you. I can't go through with this plan. I value our friendship to… |
| s10_e09_c05_u000 | Ross | 0.59 | Monica | 0.47 | Monica | Absolutely, [Other Person]. Trust me on this one. These clothes will make you irresistible… |
| s05_e04_c01_u001 | Monica | 0.59 | Monica | 0.27 | Monica | Well, I guess it's not my business then. But remember, communication is key in relationshi… |
| s03_e25_c05_u001 | Monica | 0.68 | Monica | 0.29 | Monica | Another person is joining us? Well, let me fill you in. We're trying to figure out what Pe… |
| s10_e17_c02_u000 | Ross | 0.61 | Monica | 0.17 | Monica | That's impressive. Keep it up. I have to go now though. Good night. |
| s09_e07_c04_u000 | Ross | 0.68 | Monica | 0.11 | Monica | Wow, that's amazing! I wish I could have been there to see it. Maybe next time, I'll make … |
| s03_e11_c11_u001 | Ross | 0.56 | Monica | 0.41 | Monica | Person D has a wild side, that's for sure. But I still think it's important to have a conv… |
| s02_e04_c06_u001 | Ross | 0.53 | Monica | 0.24 | Monica | You're welcome. I'm glad we could clear things up. |
| s03_e19_c06_u001 | Ross | 0.53 | Monica | 0.76 | Monica | [Other Person], I'm sorry, but I thought we agreed to split the things we bought during ou… |
| s05_e01_c08_u001 | Ross | 0.55 | Monica | 0.32 | Monica | You should. It's for the best. |
| s03_e21_c09_u001 | Ross | 0.53 | Monica | 0.44 | Monica | You know, you really need to watch where you're swinging that broom. Almost got me in the … |
| s02_e02_c08_u001 | Monica | 0.58 | Monica | 0.35 | Monica | I need some time to process this. Can we talk about it later? |
| s02_e01_c07_u001 | Ross | 0.42 | Monica | 0.41 | Monica | Well then, I'll just go handle the situation. Thanks for letting me know. |
| s02_e03_c06_u001 | Monica | 0.59 | Monica | 0.32 | Monica | Well then, let's make it clear who owns what. I suggest we draw up a contract. Just to avo… |
| s03_e12_c15_u001 | Ross | 0.78 | Monica | 0.12 | Monica | I'm not jealous, really. It's just that I've seen how she gets when she's around you, and … |
| s02_e04_c04_u001 | Ross | 0.53 | Monica | 0.53 | Monica | I mean it, I find it incredibly alluring when a man can resist the urge and keep things un… |
| s01_e21_c02_u001 | Monica | 0.62 | Monica | 0.22 | Monica | You know what? Let's not compare, let's create instead. I'll help you get started with you… |
| s01_e21_c02_u001 | Monica | 0.58 | Monica | 0.59 | Monica | [Other Person], I understand how you feel, but maybe it's time to focus on the present and… |
| s02_e10_c04_u001 | Monica | 0.71 | Monica | 0.38 | Monica | I see. Well, I'm here if you need to talk about it. But remember, it's important to give h… |
| s03_e21_c09_u001 | Ross | 0.34 | Monica | 0.27 | Monica | I appreciate the thought, but I'm comfortable with how I present myself. Thank you. |
| s10_e15_c12_u000 | Ross | 0.62 | Monica | 0.47 | Monica | I was at the grocery store, and I swore I saw myself in the mirror at the deli counter. It… |
| s03_e12_c15_u001 | Ross | 0.34 | Monica | 0.47 | Monica | Whoa, hold on a sec. You met someone last night and now you're taking her to a playdate wi… |
| s08_e22_c07_u001 | Ross | 0.67 | Monica | 0.39 | Monica | Alright, I'll keep quiet for now. But just so you know, I'll be here when the doctor comes… |
| s10_e15_c12_u000 | Ross | 0.68 | Monica | 0.27 | Monica | I'll think about it and get back to them with an answer soon. Thanks for listening. |
| s10_e09_c02_u000 | Ross | 0.68 | Monica | 0.38 | Monica | Of course! What kind of occasion are you dressing for? And what colors or styles do you pr… |
| s03_e19_c06_u001 | Ross | 0.41 | Monica | 0.09 | Monica | I appreciate your efforts, but I'd rather keep the mug as a reminder of our time together.… |
| s05_e10_c06_u001 | Monica | 0.59 | Monica | 0.47 | Monica | Hey there! Just catching up on some work. How about you? How's your day going? |
| s07_e06_c08_u001 | Ross | 0.83 | Monica | 0.29 | Monica | Wow, really? I wasn't expecting that. Alright, let me gather my thoughts for a moment. (pa… |
| s05_e04_c01_u001 | Monica | 0.78 | Monica | 0.38 | Monica | It's okay, no harm done. But maybe next time, try not to startle me like that. |
| s03_e16_c06_u001 | Ross | 0.71 | Monica | 0.17 | Monica | Great, so we're good then? I'm glad we could clear things up. Let's not let technology com… |
| s07_e04_c02_u001 | Monica | 0.56 | Monica | 0.35 | Monica | That's a great question, but unfortunately, no, the discount doesn't extend to wedding dre… |
| s08_e04_c07_u001 | Ross | 0.41 | Monica | 0.17 | Monica | I'm not going to hide your actions from the world. You'll have to face the consequences of… |
| s02_e15_c12_u001 | Ross | 0.65 | Monica | 0.22 | Monica | Alright, let's go then. But before we leave, can we talk about what just happened? I'd lik… |
| s05_e04_c01_u001 | Monica | 0.38 | Monica | 0.44 | Monica | Person E, huh? Well, I'll be. I'm glad you're happy, [Other Person]. Just remember, commun… |
| s10_e04_c03_u000 | Ross | 0.41 | Monica | 0.10 | Monica | I think we're missing an important angle here. Let's not forget about the cake. Person D's… |
| s02_e04_c11_u001 | Ross | 0.59 | Monica | 0.59 | Monica | Really? I mean, I think it's important to get some rest sometimes. What's keeping you up? |
| s10_e09_c05_u000 | Ross | 0.50 | Monica | 0.35 | Monica | I know it seems expensive, but just think about how often you'll wear it. And the quality … |
| s10_e15_c12_u000 | Ross | 0.59 | Monica | 0.41 | Monica | So, how have you been lately? Anything new and exciting happening in your world? |
| s10_e15_c12_u000 | Ross | 0.65 | Monica | 0.22 | Monica | I'll have to think about it. Thanks for the advice. |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.27 | Monica | I see your point, but it's not the same thing. Let's not get too technical about it. |
| s10_e12_c05_u000 | Ross | 0.56 | Monica | 0.24 | Monica | I'll think about it. But I can't make any promises. |
| s03_e11_c11_u001 | Ross | 0.88 | Monica | 0.17 | Monica | I know it might seem strange, but I trust that you believe in the authenticity of the situ… |
| s04_e21_c06_u001 | Ross | 0.59 | Monica | 0.24 | Monica | Go on then, spill the beans! I'm all ears. |
| s04_e23_c02_u001 | Ross | 0.87 | Monica | 0.24 | Monica | I'd love to, but I have some important projects right now. Maybe another time? |
| s02_e10_c04_u001 | Ross | 0.55 | Monica | 0.35 | Monica | Well, I suppose it's only fair that we both be honest with each other. But let's not make … |
| s04_e23_c02_u001 | Ross | 0.68 | Monica | 0.13 | Monica | I know it's tough, but sometimes things don't work out as planned. Maybe this experience w… |
| s02_e08_c01_u001 | Monica | 0.42 | Monica | 0.59 | Monica | I know, right? It was completely unexpected. But I didn't push him away. I guess I must ha… |
| s10_e04_c04_u000 | Ross | 0.83 | Monica | 0.20 | Monica | I suppose this is where I begin speaking, yes? |
| s06_e13_c08_u001 | Ross | 0.82 | Monica | 0.35 | Monica | Hey there! How can I help you today? |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.10 | Monica | It seems we're on the same page then. Let's focus on the bigger picture. |
| s07_e24_c05_u001 | Monica | 0.39 | Monica | 0.41 | Monica | I just wanted to say, I'm really happy for you. I know how much you've been looking forwar… |
| s02_e07_c11_u001 | Ross | 0.53 | Monica | 0.71 | Monica | Oh, I see. Well, if you ever change your mind, I'd be happy to help you find a good one.  … |
| s04_e04_c01_u001 | Monica | 0.58 | Monica | 0.38 | Monica | Hey there! How can I help you today? What's on your mind? |
| s03_e15_c04_u001 | Ross | 0.78 | Monica | 0.41 | Ross | Not much, just had a long day at work. How about you? [Other Person]: Same here. I've been… |
| s03_e11_c04_u001 | Monica | 0.59 | Monica | 0.53 | Monica | Thanks for listening. I just feel so trapped and unfulfilled. Maybe it's time for a change… |
| s06_e23_c06_u001 | Monica | 0.36 | Monica | 0.29 | Monica | (laughs) Well, I'd rather not go that route. But thanks for the suggestion. I think I just… |
| s03_e21_c08_u001 | Ross | 0.55 | Monica | 0.65 | Monica | I know, I know. But it's just a headache. I'll be fine in a bit. [Other Person]: Are you s… |
| s01_e21_c02_u001 | Monica | 0.76 | Monica | 0.47 | Monica | [Other Person], have you considered talking to this woman about collaborating on these act… |
| s03_e12_c15_u001 | Ross | 0.24 | Monica | 0.22 | Monica | I'm not jealous, I'm just saying... she could have other friends, you know? I'm not trying… |
| s10_e10_c05_u000 | Ross | 0.27 | Monica | 0.31 | Monica | He's a surgeon. |
| s02_e04_c04_u001 | Ross | 0.47 | Monica | 0.24 | Monica | Well, I can't really answer that question without knowing more about your situation. But I… |
| s02_e04_c11_u001 | Ross | 0.29 | Monica | 0.29 | Monica | Goodnight, have a great sleep. If you need anything, don't hesitate to ask. |
| s10_e15_c12_u000 | Ross | 0.68 | Monica | 0.47 | Monica | I can't believe I'm doing this. But you're right. I'll go to Paris. |
| s03_e05_c14_u001 | Ross | 0.50 | Monica | 0.47 | Monica | Well, if that's the case, I suppose we should consider all our options carefully before ma… |
| s09_e07_c09_u000 | Ross | 0.22 | Monica | 0.29 | Monica | Yes, I did. And it worked! She found it hilarious. It's an oldie but a goodie, isn't it? |
| s04_e23_c02_u001 | Ross | 0.29 | Monica | 0.27 | Monica | Where are we going? I need to know before I pack. |
| s03_e25_c05_u001 | Monica | 0.69 | Monica | 0.42 | Monica | That's not what's happening here. You've got it all wrong. We're just... helping him with … |
| s04_e15_c08_u001 | Monica | 0.42 | Monica | 0.32 | Monica | Really? Electrical plans? I thought for a moment he had a secret crush on me. [Other Perso… |
| s10_e04_c03_u000 | Ross | 0.41 | Monica | 0.24 | Monica | Thanks for the heads up about the ticket. I'll make sure to pay it as soon as possible. I … |
| s10_e04_c03_u000 | Ross | 0.53 | Monica | 0.27 | Monica | That's really cool! I've never seen anyone make a bunny cake before. I'm impressed. Thanks… |
| s02_e05_c07_u001 | Monica | 0.39 | Monica | 0.62 | Monica | Oh, really? How's he doing now? I haven't seen him in a while. |
| s03_e21_c08_u001 | Ross | 0.80 | Monica | 0.50 | Monica | Alright, alright. I'll go to the doctor. But I'm telling you, it's just a little thing. I … |
| s08_e22_c07_u001 | Ross | 0.48 | Monica | 0.38 | Monica | Did you notice anything unusual about Person D during that time? [Other Person]: Not that … |
| s02_e04_c11_u001 | Ross | 0.35 | Monica | 0.15 | Monica | Well, take your time and consider your approach. Communication is key in these situations.… |
| s05_e01_c08_u001 | Ross | 0.82 | Monica | 0.53 | Monica | Yes, what is it? I'm listening. |
| s05_e10_c06_u001 | Monica | 0.73 | Monica | 0.29 | Monica | That's rough, [Other Person]. I think I'll go talk to him about it. Maybe there's an expla… |
| s02_e08_c03_u001 | Ross | 0.29 | Monica | 0.27 | Monica | Person D is a part of your life now. It's natural to have feelings for past relationships,… |
| s08_e14_c07_u001 | Ross | 0.59 | Monica | 0.18 | Monica | Really? That's too bad. I was hoping we could have a serious conversation about this. But … |
| s06_e13_c08_u001 | Ross | 0.61 | Monica | 0.29 | Monica | That's interesting. Well, I'm glad you're open to the idea now. Let me see if I can set so… |
| s01_e01_c01_u001 | Monica | 0.78 | Ross | 0.29 | Monica | [laughs] I think it would be best if I explained the situation to everyone now. |
| s02_e04_c04_u001 | Ross | 0.53 | Monica | 0.34 | Monica | That's an unusual question. Why do you ask? |
| s02_e02_c08_u001 | Monica | 0.71 | Monica | 0.29 | Monica | I need some time to process this. Let's talk about it later when I can think more clearly. |
| s03_e19_c06_u001 | Ross | 0.58 | Monica | 0.18 | Monica | I know it was, but maybe it's time we donated it to a good cause or sold it and used the m… |
| s10_e04_c02_u000 | Ross | 0.39 | Monica | 0.47 | Monica | Person E is at the daycare center. I dropped him off before coming here. |
| s04_e01_c01_u001 | Ross | 0.55 | Monica | 0.27 | Monica | Well, if that's the case, maybe you could try communicating with her about your feelings? … |
| s02_e16_c14_u001 | Monica | 0.69 | Monica | 0.41 | Monica | In that case, I'll just leave it here for him. He can have a look when he gets back. |
| s04_e21_c14_u001 | Ross | 0.47 | Monica | 0.29 | Monica | Based on the examples provided, Person A tends to be observant, analytical, and direct in … |
| s02_e07_c04_u001 | Ross | 0.44 | Monica | 0.44 | Monica | That's exciting! I've always loved cats. What kind are you getting? |
| s05_e01_c08_u001 | Ross | 0.61 | Monica | 0.29 | Ross | I came to the lab early to run some tests. How about you? [Other Person]: Oh, I'm just her… |
| s02_e05_c07_u001 | Ross | 0.62 | Monica | 0.32 | Monica | It was good, thanks for asking. I had a great time at the party. How about yours? |
| s10_e10_c05_u000 | Monica | 0.62 | Monica | 0.17 | Monica | [laughs] Well, I guess I'll need to brush up on my transponding terminology then. Let's st… |
| s10_e13_c04_u000 | Ross | 0.56 | Monica | 0.55 | Monica | I see. Well, let me know if there's anything I can do to help. |
| s05_e05_c06_u001 | Ross | 0.76 | Monica | 0.29 | Monica | I see. Well, I can't stop you from making that decision, but I'll miss seeing you. Let's m… |
| s03_e21_c09_u001 | Ross | 0.31 | Monica | 0.24 | Monica | It's alright. Just be more careful next time. Remember, the lid is delicate. |
| s09_e12_c09_u000 | Monica | 0.58 | Monica | 0.73 | Monica | [Other Person], have you seen Person D around? I really don't want to run into him. |
| s10_e15_c01_u000 | Ross | 0.47 | Monica | 0.38 | Monica | Absolutely, I'm positive this is the right decision for us. |
| s10_e04_c03_u000 | Monica | 0.35 | Monica | 0.29 | Monica | Yes, I did! It's a replica of their favorite comic book character. |
| s03_e21_c09_u001 | Ross | 0.24 | Monica | 0.32 | Monica | I mean, just make sure the floor is level, we don't want any tripping hazards. |
| s01_e05_c07_u001 | Ross | 0.53 | Monica | 0.38 | Monica | I need to find out what she did with it. I can't do my laundry without it. |
| s08_e22_c07_u001 | Ross | 0.53 | Monica | 0.76 | Monica | I'm just preoccupied with a lot of things right now. Person E, the new baby, work, and oth… |
| s04_e21_c28_u001 | Monica | 0.68 | Monica | 0.22 | Monica | Well, then I'll need to find a way to get there. I can't let Phoebe down. She's counting o… |
| s05_e21_c04_u001 | Ross | 0.64 | Monica | 0.15 | Monica | That's impressive. Must be a good day for you. Keep it up! |
| s02_e08_c05_u001 | Monica | 0.32 | Monica | 0.61 | Monica | Well, then, what do you want? |
| s05_e01_c08_u001 | Ross | 0.50 | Monica | 0.38 | Ross | That's great to hear, [Other Person]. I'm here for you if you need anything. Take care and… |
| s02_e04_c04_u001 | Ross | 0.65 | Monica | 0.12 | Monica | Yes, I do. It shows courage and vulnerability, which are both attractive qualities. Plus, … |
| s09_e04_c07_u000 | Monica | 0.82 | Monica | 0.24 | Monica | I see, but have you considered that there could be other explanations for his behavior? It… |
| s07_e14_c09_u001 | Ross | 0.50 | Monica | 0.15 | Monica | Hey there! I'm feeling great, thanks for asking. It's nice to be back and surrounded by al… |
| s05_e05_c06_u001 | Ross | 0.50 | Monica | 0.38 | Monica | I know, I know. But sometimes a change of scenery is just what the doctor ordered. I'll be… |
| s02_e23_c13_u001 | Ross | 0.56 | Monica | 0.18 | Monica | Great, I'm glad we can make that happen. Let me know if there's anything else I can help w… |
| s02_e04_c04_u001 | Ross | 0.56 | Monica | 0.15 | Monica | Exactly. The anticipation, the build-up, the uncertainty. It's intoxicating. And when the … |
| s02_e04_c04_u001 | Ross | 0.41 | Monica | 0.15 | Monica | Absolutely, some women do. They want the thrill of the chase, the excitement of the forbid… |
| s02_e16_c14_u001 | Monica | 0.48 | Monica | 0.55 | Monica | I'm sorry, I must have missed that. Could you please repeat what you meant by "it"? |
| s02_e15_c12_u001 | Ross | 0.35 | Monica | 0.27 | Monica | Alright then, let's call it a night. I'll see you another time. |
| s03_e11_c11_u001 | Ross | 0.56 | Monica | 0.69 | Monica | Oh, I see. Well, I'll give him a call then. Thanks for letting me know. |
