# Final scoring: 535 conversations

Judges: Rachel voice = Qwen3-8B LoRA (Tinker); partner = TF-IDF + logistic regression (6 partners).

| | Real Rachel line | Generated line | Difference (95% CI) |
|---|---|---|---|
| Mean P(Rachel's voice) | 0.55 | 0.41 | +0.14 (+0.12 to +0.16) |
| Lines judged Rachel (P > 0.5) | 325/535 | 167/535 | |
| Ross vs Monica classified correctly | 0.31 | 0.30 | +0.01 (-0.01 to +0.02) |
| Mean P(true partner), 6-way | 0.16 | 0.16 | |

Ross vs Monica classification (rows = true partner):

| | Real: →Ross | Real: →Monica | Generated: →Ross | Generated: →Monica |
|---|---|---|---|---|
| Ross | 7 | 366 | 5 | 368 |
| Monica | 2 | 160 | 4 | 158 |

## Per conversation

| id | partner | real P(R) | real → | gen P(R) | gen → | generated line |
|---|---|---|---|---|---|---|
| s03_e12_c15_u001 | Ross | 0.36 | Monica | 0.44 | Monica | That's interesting. Well, have a good time! Let me know how it goes. |
| s03_e05_c11_u001 | Ross | 0.56 | Monica | 0.59 | Monica | Oh, I see. Well, in that case, no hard feelings then. |
| s09_e05_c12_u000 | Ross | 0.38 | Monica | 0.29 | Monica | I'm sorry, I meant Person C. She's been under the weather lately, and I don't want to be d… |
| s10_e17_c04_u000 | Ross | 0.28 | Monica | 0.31 | Monica | Hey. What's up? |
| s02_e03_c09_u001 | Monica | 0.58 | Monica | 0.21 | Monica | Hey, what game are we talking about? |
| s04_e15_c08_u001 | Monica | 0.45 | Monica | 0.35 | Monica | That's right! His heart was racing! I could feel it through the cufflinks! It was so excit… |
| s07_e16_c05_u001 | Ross | 0.53 | Monica | 0.44 | Monica | Well, I didn't teach him that specifically, but I did teach him to be playful and have a g… |
| s02_e03_c09_u001 | Monica | 0.62 | Monica | 0.41 | Monica | Coming! Try behind the curtains, try behind the curtains! |
| s03_e21_c08_u001 | Ross | 0.56 | Monica | 0.71 | Monica | Ow! That really hurts. You're leaving me alone like this? Fine, I'll manage. |
| s03_e11_c11_u001 | Ross | 0.44 | Monica | 0.48 | Monica | Whoa, really? Why didn't I get that message then? |
| s03_e15_c04_u001 | Ross | 0.80 | Monica | 0.80 | Monica | Oh, hi dear. How's your day going? |
| s10_e17_c02_u000 | Ross | 0.50 | Monica | 0.31 | Monica | Hey. What's up? |
| s05_e10_c06_u001 | Monica | 0.53 | Monica | 0.27 | Monica | Well, ultimately, I believe you're underestimating the situation here. I was making progre… |
| s03_e19_c06_u001 | Ross | 0.87 | Monica | 0.29 | Monica | I didn't mean to hurt you. I just found these things and thought you might want them back.… |
| s02_e02_c08_u001 | Monica | 0.76 | Monica | 0.53 | Monica | Hmm, that's strange. Did you check your account balance yet? Maybe there's a mistake. |
| s10_e04_c03_u000 | Ross | 0.82 | Monica | 0.35 | Monica | Excuse me, but could you please focus on making the bunny cake instead? I really need it f… |
| s04_e05_c12_u001 | Monica | 0.56 | Monica | 0.12 | Monica | Ah, no problem at all. Another door closing, another opportunity opening, right? Let's kee… |
| s10_e09_c05_u000 | Ross | 0.83 | Monica | 0.59 | Monica | Really? You're leaving already? But we just started talking. |
| s05_e01_c08_u001 | Ross | 0.47 | Monica | 0.47 | Monica | So umm, what time are you supposed to leave then? |
| s10_e09_c05_u000 | Ross | 0.89 | Monica | 0.15 | Monica | I understand your preferences. Let's find something that suits you perfectly. Maybe we can… |
| s02_e03_c06_u001 | Monica | 0.29 | Monica | 0.71 | Monica | Hmph. Well, I'll just keep it then. It's not like it takes up that much space. |
| s06_e23_c06_u001 | Monica | 0.73 | Monica | 0.27 | Monica | You got her again? Amazing! You're a lifesaver. |
| s03_e21_c09_u001 | Ross | 0.48 | Monica | 0.52 | Monica | All right! |
| s10_e04_c03_u000 | Ross | 0.77 | Monica | 0.68 | Monica | Oh, hello! I'm sorry, I didn't see you there. We're just heading home now. I wish we could… |
| s09_e07_c13_u000 | Ross | 0.44 | Monica | 0.21 | Monica | That's quite a vivid description! Must be quite the scene. |
| s09_e07_c13_u000 | Ross | 0.27 | Monica | 0.20 | Monica | Alrighty then, let's get this party started! |
| s03_e21_c09_u001 | Ross | 0.48 | Monica | 0.41 | Monica | Careful, please. Try not to poke me in the eye. Just sweep it gently across the lid. |
| s01_e05_c07_u001 | Ross | 0.44 | Monica | 0.32 | Monica | I'm not sure, I think I've done laundry before, but maybe not separated it like this. I'll… |
| s08_e03_c06_u001 | Ross | 0.69 | Monica | 0.32 | Monica | Nice to meet you! So, have you seen the new movie that just came out? |
| s09_e07_c09_u000 | Ross | 0.73 | Monica | 0.22 | Monica | Oh, I'm just having a little fun here, you know? Trying to lighten the mood. I hope you're… |
| s01_e15_c10_u001 | Monica | 0.50 | Monica | 0.50 | Monica | Person D, I know we had a deal, but sometimes circumstances change. Let's discuss this cal… |
| s05_e12_c13_u001 | Monica | 0.62 | Monica | 0.44 | Monica | Person D? Where are they? |
| s07_e24_c05_u001 | Monica | 0.32 | Monica | 0.15 | Ross | I've got some news. It's not good. I've been diagnosed with a serious health condition. Bu… |
| s10_e15_c12_u000 | Ross | 0.65 | Monica | 0.50 | Monica | Yeah, I think so too. It'll be good for me. |
| s06_e23_c06_u001 | Monica | 0.53 | Monica | 0.44 | Monica | I see. Well, if we're going down that road, let's make it worth his while. You know, reall… |
| s07_e16_c12_u001 | Ross | 0.31 | Monica | 0.68 | Monica | Hi there! How's your day going? |
| s01_e15_c01_u001 | Monica | 0.74 | Monica | 0.53 | Monica | What in the world? That's bizarre. Let me take a look. |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.24 | Monica | I know you're not, let's focus on finding a solution instead. |
| s09_e12_c09_u000 | Monica | 0.41 | Monica | 0.35 | Monica | Well, I guess it's my turn to ruin a good time then. I'll just go hide somewhere. |
| s10_e17_c04_u000 | Ross | 0.41 | Monica | 0.65 | Monica | I can't believe it. I mean, really, last night was just... amazing. |
| s03_e21_c08_u001 | Ross | 0.20 | Monica | 0.35 | Monica | Thanks for offering, but I think I can manage on my own tonight. I'll see you later. |
| s02_e04_c11_u001 | Ross | 0.53 | Monica | 0.31 | Monica | Alright then, good luck with that. Let me know how it goes. |
| s08_e03_c06_u001 | Ross | 0.48 | Monica | 0.32 | Monica | Oh, I see. Well, I'd be happy to discuss it here if that's okay with you. Let's make it a … |
| s03_e05_c14_u001 | Ross | 0.73 | Monica | 0.24 | Monica | [laughs] Well, there you have it. You're just full of surprises, aren't you? But hey, as l… |
| s07_e16_c12_u001 | Ross | 0.62 | Monica | 0.22 | Monica | Person D not here now? You better find them quick, OP. Time is ticking. |
| s06_e23_c06_u001 | Monica | 0.56 | Monica | 0.65 | Monica | You know what? I guess I could give that a try. But I'm still not a little girl, you know. |
| s03_e21_c08_u001 | Ross | 0.59 | Monica | 0.56 | Monica | Well, if you insist. But I'll just need a minute to put on a happy face. (laughs) Let's ju… |
| s09_e20_c01_u000 | Monica | 0.38 | Monica | 0.35 | Monica | Have you ever seen a shooting star? |
| s10_e10_c05_u000 | Ross | 0.73 | Monica | 0.18 | Monica | Well, I suppose it's not entirely impossible to change one's identity, but it's a rather d… |
| s02_e07_c11_u001 | Ross | 0.72 | Monica | 0.13 | Monica | I get it, but it's not that simple. We had something special, and I can't just forget abou… |
| s10_e04_c03_u000 | Ross | 0.65 | Monica | 0.52 | Monica | (chuckles) Well, you know what they say, "Misery loves company." |
| s02_e04_c11_u001 | Ross | 0.41 | Monica | 0.18 | Monica | I get it, I really do. It's a big moment, and you don't want to ruin it. But sometimes, ta… |
| s02_e15_c12_u001 | Ross | 0.76 | Monica | 0.48 | Monica | What? You're done already? That was quick. |
| s10_e15_c01_u000 | Ross | 0.15 | Monica | 0.53 | Monica | Hm-mmm, that does sound nice. Let's get it then. |
| s10_e04_c02_u000 | Ross | 0.47 | Monica | 0.24 | Monica | I believe so. They haven't responded in a while, though. |
| s03_e12_c15_u001 | Ross | 0.73 | Monica | 0.34 | Monica | Cool, have a great time! Let me know if you need any help with the play date. |
| s04_e21_c06_u001 | Ross | 0.56 | Monica | 0.62 | Monica | Hmmm... go on. |
| s06_e05_c04_u001 | Ross | 0.80 | Monica | 0.89 | Monica | I can't believe you did this to me again! I mean, seriously? Another failed marriage? I ca… |
| s02_e04_c04_u001 | Ross | 0.65 | Monica | 0.17 | Monica | Hey, no problem. Let me know if you change your mind. |
| s02_e08_c08_u001 | Ross | 0.39 | Monica | 0.32 | Monica | That sounds wonderful. Let's go. |
| s05_e01_c08_u001 | Ross | 0.62 | Monica | 0.38 | Monica | I'll wait. You go get your jacket. |
| s10_e15_c12_u000 | Ross | 0.65 | Monica | 0.53 | Monica | Well, you know, it's all good. I mean, I was excited about Paris, but things don't always … |
| s03_e12_c15_u001 | Ross | 0.36 | Monica | 0.62 | Monica | Uh-huh... right... but I can't believe you're going out with her after what she did to me!… |
| s10_e17_c02_u000 | Ross | 0.53 | Monica | 0.76 | Monica | Oh, really? Well, it seems to me if you'd read the right book, you wouldn't have to rely o… |
| s04_e24_c19_u001 | Ross | 0.59 | Monica | 0.41 | Monica | So, how's your day been going? |
| s06_e05_c04_u001 | Ross | 0.32 | Monica | 0.76 | Monica | I know, I know, but still! Why, though? That's what I don't get. |
| s02_e04_c11_u001 | Ross | 0.62 | Monica | 0.17 | Ross | Maybe you're right. Let's give it a try. (pauses) Surprise attack, here I come! (laughs) B… |
| s01_e04_c05_u001 | Monica | 0.56 | Monica | 0.53 | Monica | Hmm, I'm not really in the mood for something strong right now. Maybe just a coffee for me… |
| s03_e25_c05_u001 | Ross | 0.53 | Monica | 0.41 | Monica | Let me just double-check that rule again, just to make sure. |
| s02_e19_c11_u001 | Monica | 0.38 | Monica | 0.08 | Monica | Well, there's you bringing up the past again. But to answer your question, no, I don't rec… |
| s05_e01_c08_u001 | Ross | 0.80 | Monica | 0.73 | Monica | Oh, come on! I think it would be really good for you! |
| s05_e05_c06_u001 | Ross | 0.56 | Monica | 0.61 | Monica | Oh, I see. And what is it that she wants now? |
| s01_e24_c08_u001 | Monica | 0.71 | Monica | 0.62 | Monica | I've changed my mind, it's not worth it. I'll see you later, honey. Good luck with your fl… |
| s07_e16_c05_u001 | Ross | 0.41 | Monica | 0.20 | Monica | Hey. What seems to be the issue? |
| s04_e14_c09_u001 | Monica | 0.44 | Monica | 0.44 | Monica | Hmm, I see. Well, everyone has their preferences, I suppose. Person D is quite charming, i… |
| s03_e21_c08_u001 | Ross | 0.68 | Monica | 0.41 | Monica | Really? I had no idea. Must have been the placebo effect then. |
| s02_e16_c14_u001 | Ross | 0.59 | Monica | 0.59 | Ross | (laughs) Well, I'll let you be the judge of that. But I can tell you, it's not a dot. (pau… |
| s05_e01_c08_u001 | Ross | 0.55 | Monica | 0.47 | Monica | Uh-huh. (nodding in agreement)  (Note: Person A's communication style is generally brief, … |
| s06_e13_c08_u001 | Ross | 0.67 | Monica | 0.62 | Monica | Whoa, hold up a sec! I didn't ask my sister to ask you out! What are you talking about? |
| s10_e15_c12_u000 | Ross | 0.47 | Monica | 0.13 | Monica | Yeah, I'm pretty stoked about it. Can't wait to see what happens next. |
| s09_e08_c01_u000 | Ross | 0.12 | Monica | 0.15 | Monica | (laughs) I see what you did there, but let's focus on the good here. I'll talk to Person D… |
| s08_e03_c06_u001 | Ross | 0.62 | Monica | 0.44 | Monica | That's a tough call, [Other Person]. I mean, we did have some great times together, but ma… |
| s07_e06_c01_u001 | Monica | 0.53 | Monica | 0.65 | Monica | Oh, I adore you too. It's always such a pleasure to be around you. |
| s03_e15_c04_u001 | Ross | 0.85 | Monica | 0.80 | Monica | That would be great, honey. Thank you for offering. I really appreciate it. But I think I'… |
| s05_e01_c08_u001 | Ross | 0.68 | Monica | 0.39 | Monica | Alright then, take care. Let me know if there's anything else. |
| s09_e07_c04_u000 | Ross | 0.73 | Monica | 0.07 | Monica | (laughs) Well, I'll be. You're really going for it, aren't you? Rap music to our baby? And… |
| s02_e09_c04_u001 | Ross | 0.59 | Monica | 0.47 | Monica | Alright, alright. I'll make a list, but I'm warning you, it might not be pretty. Let's see… |
| s01_e01_c13_u001 | Monica | 0.48 | Monica | 0.27 | Monica | I've got it covered. Don't worry about it. |
| s03_e12_c15_u001 | Ross | 0.68 | Monica | 0.55 | Monica | I see. Well, that's good then. Let me know if there's anything else you need help with. |
| s09_e21_c02_u000 | Monica | 0.65 | Monica | 0.10 | Monica | (laughs) No, I don't want to go hunting. But seriously, Phoebe's disapproval doesn't mean … |
| s03_e19_c06_u001 | Ross | 0.62 | Monica | 0.32 | Monica | Why is that a surprise? Here's your stuff. |
| s02_e15_c12_u001 | Ross | 0.68 | Monica | 0.53 | Monica | Yes? How may I help you? |
| s02_e02_c08_u001 | Monica | 0.64 | Monica | 0.52 | Monica | Wait, you were shopping with her? That's it? Nothing more happened? |
| s07_e06_c01_u001 | Monica | 0.55 | Monica | 0.65 | Monica | Well, I mean, I understand. But I still believe it would be the best decision for you. Let… |
| s03_e21_c08_u001 | Ross | 0.59 | Monica | 0.71 | Monica | Ow! That's not funny. Stop it. |
| s02_e04_c11_u001 | Ross | 0.76 | Monica | 0.22 | Monica | Well, I suppose it's not all that tough after all. Maybe a little surprise here and there … |
| s09_e20_c01_u000 | Monica | 0.68 | Monica | 0.27 | Monica | Maybe, but it's not important right now. Let's focus on something else. |
| s01_e24_c08_u001 | Monica | 0.53 | Monica | 0.44 | Monica | It's been a while since I've received a new skirt as a gift. Can't really remember now. |
| s07_e16_c10_u001 | Ross | 0.48 | Monica | 0.29 | Ross | I'm glad you asked! It's Smith. Carol Smith. We go way back. |
| s07_e06_c01_u001 | Monica | 0.64 | Monica | 0.50 | Monica | Oh, dear. That's a tricky situation. Person D would make a wonderful maid of honor, but I'… |
| s07_e16_c10_u001 | Ross | 0.41 | Monica | 0.15 | Monica | I'm sorry, I didn't mean to make light of the situation. I'll make sure to avoid using Car… |
| s10_e04_c03_u000 | Ross | 0.73 | Monica | 0.20 | Monica | [sigh] I know, but still... It's her first birthday. I wanted to be there for her. [pauses… |
| s03_e25_c05_u001 | Monica | 0.65 | Monica | 0.53 | Monica | No, I'm not painting his toenails! I'm just applying some lotion. |
| s03_e25_c05_u001 | Ross | 0.65 | Monica | 0.29 | Monica | I'm sorry, [Other Person], but I can't let that be the last word. Let's find a way to reso… |
| s02_e08_c08_u001 | Ross | 0.44 | Monica | 0.65 | Monica | Really? Really?! |
| s01_e01_c13_u001 | Monica | 0.41 | Monica | 0.20 | Monica | My parents, I guess. But I'll pay them back. Eventually. Maybe. |
| s03_e11_c11_u001 | Ross | 0.78 | Monica | 0.22 | Monica | Cool, I'll give him a call then. Thanks for your support. |
| s01_e05_c07_u001 | Ross | 0.67 | Monica | 0.58 | Monica | Well, y'know, just a few things here and there. Got some plans for the weekend. |
| s03_e19_c06_u001 | Ross | 0.47 | Monica | 0.18 | Monica | I know what you're trying to do, but that T-shirt holds too much meaning for me. Let me be… |
| s02_e04_c04_u001 | Ross | 0.58 | Monica | 0.13 | Monica | Hey, no need to be so serious. Let's lighten up a bit. |
| s02_e15_c12_u001 | Ross | 0.39 | Monica | 0.32 | Monica | Alright then, if that's how you feel about it. Let's just call it a night, shall we? |
| s10_e15_c01_u000 | Ross | 0.69 | Monica | 0.13 | Monica | That's fantastic news! Let's celebrate with some champagne then. Cheers to new opportuniti… |
| s05_e01_c08_u001 | Ross | 0.56 | Monica | 0.50 | Monica | Uh-huh. That does sound nice, but I'm not sure I'm ready for that yet. I need some time to… |
| s02_e05_c07_u001 | Monica | 0.41 | Monica | 0.64 | Monica | Oh, are you okay? That must have been a tough fall. |
| s08_e03_c06_u001 | Ross | 0.35 | Ross | 0.38 | Monica | Well, I appreciate your perspective, but I'd rather not make any decisions right now. Let'… |
| s03_e21_c09_u001 | Ross | 0.62 | Monica | 0.56 | Monica | But I do, I do wear enough of this, don't I? Maybe I should check the label again? |
| s02_e16_c14_u001 | Ross | 0.27 | Monica | 0.68 | Monica | (laughs) Yes, I did! And it's not just a dot, it's a beautiful design. You should see it! … |
| s05_e01_c08_u001 | Ross | 0.52 | Monica | 0.27 | Monica | Yeah, I'd be happy to be a friend to you. Let's hang out sometime. |
| s01_e21_c02_u001 | Monica | 0.47 | Monica | 0.56 | Monica | Well, I mean, sure, you could try. But, you know, it's not that simple. And, I've been pra… |
| s04_e24_c19_u001 | Monica | 0.72 | Monica | 0.82 | Monica | Well, I guess it depends on how you felt about it, honey. Did it make you uncomfortable? |
| s04_e24_c19_u001 | Ross | 0.59 | Monica | 0.42 | Monica | Right. It was just a mistake. No harm intended. Let's move on. |
| s06_e14_c06_u001 | Monica | 0.50 | Monica | 0.20 | Monica | Do we can't or shouldn't not? What's the difference? Let's just watch it anyway. |
| s03_e11_c04_u001 | Monica | 0.88 | Monica | 0.22 | Monica | (sighs) I guess I'll keep at it for now. Thanks for the soup though, it really hits the sp… |
| s02_e02_c08_u001 | Monica | 0.55 | Monica | 0.59 | Monica | But! Don't you have to pay for Person E's meal too? |
| s09_e12_c09_u000 | Monica | 0.88 | Monica | 0.50 | Monica | (laughs) No, it's not like that. Person D and I have history. We don't get along. |
| s07_e16_c10_u001 | Ross | 0.27 | Monica | 0.38 | Monica | Whoa, hold on a sec! I was just passing through. No need to alarm me like that! |
| s04_e15_c11_u001 | Monica | 0.55 | Monica | 0.15 | Monica | That's not a wire in your head, it's just a loose connection. Let me help you fix it. |
| s01_e05_c12_u001 | Ross | 0.68 | Monica | 0.29 | Monica | Oh, really? You've got a laundry song? Let me hear it! I'll join in, I'm sure I can master… |
| s01_e24_c08_u001 | Monica | 0.76 | Monica | 0.47 | Monica | I appreciate your understanding, but I think it's best if I don't go out with him tonight.… |
| s07_e02_c10_u001 | Monica | 0.73 | Monica | 0.53 | Monica | Wow, that's amazing! I can't believe it. You're really going to have the wedding of your d… |
| s05_e20_c08_u001 | Monica | 0.56 | Monica | 0.50 | Monica | Oh, really? I wasn't expecting us to leave just yet. But I suppose we should get going if … |
| s01_e05_c12_u001 | Ross | 0.59 | Monica | 0.71 | Monica | Oh no, I'm so sorry about that. I'll make sure to separate my laundry next time. Let me se… |
| s10_e09_c05_u000 | Ross | 0.35 | Monica | 0.35 | Monica | Great choice! I'm glad you like it. Let's go try it on together. |
| s04_e14_c09_u001 | Monica | 0.56 | Monica | 0.32 | Monica | Yeah, I get it. Everyone has their type, I guess. But for me, it's always been Chantal. |
| s09_e04_c07_u000 | Monica | 0.41 | Monica | 0.20 | Monica | Uh-huh, I see. Well, every man has his quirks, right? Maybe your brother just has a thing … |
| s05_e01_c08_u001 | Ross | 0.53 | Monica | 0.13 | Monica | No, you're not an idiot. She may have her reasons. But I understand how you feel. It's tou… |
| s04_e21_c14_u001 | Ross | 0.61 | Monica | 0.64 | Monica | I see. Well, maybe you didn't want it to end? |
| s06_e09_c03_u001 | Monica | 0.50 | Monica | 0.32 | Monica | That's too bad. Must be boring for you. |
| s02_e07_c11_u001 | Ross | 0.58 | Monica | 0.35 | Monica | I'm sorry if I caused any confusion or discomfort. It was never my intention to upset you. |
| s03_e21_c09_u001 | Ross | 0.61 | Monica | 0.35 | Monica | All right, let's give it a go with both hands. |
| s02_e08_c08_u001 | Ross | 0.78 | Monica | 0.59 | Monica | Thank you, that's very kind of you. Let me just put on my shoes first. |
| s06_e05_c04_u001 | Ross | 0.48 | Monica | 0.53 | Monica | I appreciate your efforts, dear, but I'd like to handle this myself. You can focus on othe… |
| s04_e24_c19_u001 | Monica | 0.71 | Monica | 0.32 | Monica | Okay, you're right. I see your point. I'll back off and respect their relationship. |
| s08_e14_c07_u001 | Ross | 0.32 | Monica | 0.29 | Monica | That's all right. I just need to take care of something. I'll be back soon. |
| s10_e12_c05_u000 | Ross | 0.83 | Monica | 0.24 | Monica | Eh, I haven't really thought about it yet. Why, is there a problem? |
| s03_e21_c09_u001 | Ross | 0.41 | Monica | 0.44 | Monica | Ow, be careful with that! [Other Person]: I'm being careful. Person A: Good, good. [Other … |
| s09_e07_c13_u000 | Ross | 0.32 | Monica | 0.22 | Monica | And if it's a fine one, I bet she'll make you shake it with pride! |
| s02_e04_c04_u001 | Ross | 0.39 | Monica | 0.18 | Monica | I think it's normal to feel unsure or have questions when starting a new relationship, esp… |
| s04_e01_c01_u001 | Ross | 0.41 | Monica | 0.78 | Monica | Oh my God. I cannot keep having this same situation with you. Let's just go then. |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.32 | Monica | I know, I can be at times. But let's focus on finding a solution instead of dwelling on th… |
| s04_e05_c12_u001 | Ross | 0.47 | Monica | 0.80 | Monica | Aww, come on now, honey. Let's not get too worked up over this. It's just a small setback.… |
| s05_e01_c08_u001 | Ross | 0.55 | Monica | 0.15 | Monica | It's nice to hear that you're in need of a friend. I'll be here for you. |
| s02_e08_c08_u001 | Ross | 0.62 | Monica | 0.62 | Monica | Ish. I just don't think I can bear it anymore. |
| s03_e19_c06_u001 | Ross | 0.47 | Monica | 0.17 | Monica | I'll keep the mug, but I'd rather not part with the book or the T-shirt. They hold sentime… |
| s01_e24_c08_u001 | Monica | 0.61 | Monica | 0.52 | Monica | Mmm hmm, it is. Thanks! |
| s08_e18_c04_u001 | Ross | 0.69 | Monica | 0.38 | Monica | (laughs) Well, I guess anything's possible. But no, I'm just making sure every little deta… |
| s02_e08_c08_u001 | Ross | 0.76 | Monica | 0.56 | Monica | I know, I know, but I really need to see it. It's important to me. Can we please just let … |
| s02_e23_c13_u001 | Ross | 0.56 | Monica | 0.50 | Monica | Hmm, I hadn't thought about it, but sure, why not? |
| s02_e07_c11_u001 | Ross | 0.35 | Monica | 0.22 | Monica | That's impressive. But it's not something I'm interested in. |
| s09_e20_c01_u000 | Monica | 0.61 | Monica | 0.35 | Monica | Well, you know, I've heard stories... People do it all the time, but it's complicated. May… |
| s10_e10_c05_u000 | Monica | 0.41 | Monica | 0.27 | Monica | Hmm, transponding, you say? I'm not really following, but go ahead and explain it to me. I… |
| s02_e03_c06_u001 | Monica | 0.34 | Monica | 0.12 | Monica | (laughs) Well, isn't this a pickle. I guess we'll just have to agree to disagree on this o… |
| s04_e21_c06_u001 | Ross | 0.76 | Monica | 0.50 | Monica | Hmmm... go ahead and share what's been on your mind. I'm here to listen. |
| s03_e19_c06_u001 | Ross | 0.82 | Monica | 0.26 | Monica | Hey there. What's up? |
| s10_e15_c01_u000 | Ross | 0.56 | Monica | 0.44 | Monica | Oh, great. Let's make it happen then. |
| s09_e20_c01_u000 | Monica | 0.42 | Monica | 0.68 | Monica | Well-well, I don't know, maybe for some people it could be different? But I've heard it ca… |
| s02_e19_c11_u001 | Monica | 0.18 | Monica | 0.41 | Monica | Is everything okay? You seem a bit off. |
| s07_e16_c12_u001 | Ross | 0.71 | Ross | 0.76 | Monica | Person D, what's going on? Come here and tell us. |
| s07_e16_c10_u001 | Ross | 0.73 | Monica | 0.47 | Monica | Oh, that line? (laughs) It's just a little sun damage, you know. No big deal. |
| s01_e21_c02_u001 | Monica | 0.34 | Monica | 0.13 | Monica | Wow, that's quite an investment. But you know what they say, imitation is the sincerest fo… |
| s04_e15_c08_u001 | Monica | 0.68 | Monica | 0.71 | Monica | That's right! He asked me out! I mean, I never saw that coming. It was so unexpected! |
| s01_e05_c02_u001 | Ross | 0.47 | Monica | 0.13 | Monica | That's an interesting turn of events! Sure, why don't we make it a group laundry night the… |
| s02_e04_c04_u001 | Ross | 0.28 | Monica | 0.34 | Monica | Hey there! How's your day going? |
| s04_e21_c14_u001 | Ross | 0.76 | Monica | 0.56 | Monica | I see. Well, I guess that's that then. Good luck with her. |
| s01_e04_c05_u001 | Monica | 0.47 | Monica | 0.24 | Monica | Hey, Other Person! Oh, wow, a Tiki Death Punch? That sounds intriguing! Let me give it a t… |
| s02_e08_c08_u001 | Ross | 0.73 | Monica | 0.11 | Monica | I'm sorry, I must have misunderstood. You're not crazy about me, you're just a typo away f… |
| s01_e04_c05_u001 | Monica | 0.50 | Monica | 0.24 | Monica | What? Unusual activity? Ask them to explain. |
| s08_e04_c06_u001 | Ross | 0.67 | Monica | 0.71 | Monica | What do you mean, "Person A"? I'm right here. And no, I don't need anything at the moment,… |
| s02_e08_c05_u001 | Monica | 0.44 | Monica | 0.31 | Monica | Hey. What's up? |
| s10_e15_c12_u000 | Ross | 0.58 | Monica | 0.13 | Monica | I guess I'll give it a try. Maybe it'll be an adventure. |
| s07_e16_c05_u001 | Ross | 0.56 | Monica | 0.76 | Monica | Oh, really? Let me see! Show me what you mean, Person D. I'm all ears! |
| s10_e04_c03_u000 | Ross | 0.38 | Monica | 0.22 | Monica | Well, I guess accidents happen to the best of us. It's just a minor setback, right? But do… |
| s05_e04_c01_u001 | Monica | 0.41 | Monica | 0.69 | Monica | Oh, really? Well, I'm glad things are working out for you. Congratulations! |
| s03_e25_c05_u001 | Ross | 0.42 | Monica | 0.65 | Monica | Oh, no, not at all! Just making some more for myself. You can have one if you'd like! |
| s02_e07_c11_u001 | Ross | 0.42 | Monica | 0.44 | Monica | Oh, I see. Well, everyone has their own reasons for making decisions. It's not always abou… |
| s02_e08_c08_u001 | Ross | 0.68 | Monica | 0.62 | Monica | Oh, that's nice! How was it? |
| s05_e05_c06_u001 | Ross | 0.59 | Monica | 0.41 | Monica | I see. Well, I didn't mean for you to take it that way. I was just trying to offer some ad… |
| s03_e19_c06_u001 | Ross | 0.56 | Monica | 0.62 | Monica | I understand, [Other Person]. It's just that, well, I thought it was best for both of us t… |
| s03_e19_c06_u001 | Ross | 0.32 | Monica | 0.44 | Monica | Really? I didn't realize you were such a fan. Enjoy it then! |
| s05_e01_c08_u001 | Ross | 0.64 | Monica | 0.41 | Monica | Wait, wait, wait... I need to grab my jacket too. |
| s03_e25_c05_u001 | Ross | 0.53 | Monica | 0.27 | Monica | I understand where you're coming from, but let's give it a try. It might turn out to be an… |
| s04_e24_c19_u001 | Monica | 0.58 | Monica | 0.22 | Monica | Let's do the right thing then. |
| s05_e01_c08_u001 | Ross | 0.67 | Monica | 0.62 | Monica | What? Wait, what?  (Note: Person A's communication style is generally brief, affirmative, … |
| s03_e21_c09_u001 | Ross | 0.44 | Monica | 0.27 | Monica | That's good. Just be gentle and go slow. It's important not to press too hard. |
| s10_e09_c02_u000 | Ross | 0.82 | Monica | 0.82 | Monica | Hi! How have you been? |
| s10_e15_c12_u000 | Ross | 0.74 | Monica | 0.50 | Ross | I see. Well, I suppose it can't hurt to try something new. I'll give it some thought. But … |
| s10_e17_c04_u000 | Ross | 0.47 | Monica | 0.65 | Monica | Oh, good morning. So, what's new? |
| s07_e02_c10_u001 | Monica | 0.79 | Monica | 0.71 | Monica | Well, let me just clarify that for you. No, I'm not kidding. But, I'm not discussing that … |
| s03_e19_c06_u001 | Ross | 0.47 | Monica | 0.44 | Monica | Well, if you love it so much, then by all means, wear it. I'm just saying, it's not exactl… |
| s09_e07_c13_u000 | Ross | 0.13 | Monica | 0.18 | Monica | (laughs) Alright, alright, you got me there. But seriously, I think we both need a break f… |
| s03_e07_c14_u001 | Ross | 0.68 | Monica | 0.59 | Monica | Wait, don't go. Let me help you with that. I'll talk to him for you. Just give me a minute… |
| s02_e07_c11_u001 | Ross | 0.44 | Monica | 0.20 | Monica | I guess everyone has their ways, huh? It's just not my style, that's all. |
| s04_e01_c01_u001 | Ross | 0.68 | Monica | 0.50 | Monica | Wait, are you leaving now? |
| s02_e10_c04_u001 | Monica | 0.47 | Monica | 0.58 | Monica | Oh no, what's happened? |
| s05_e20_c08_u001 | Monica | 0.64 | Monica | 0.35 | Monica | No, no, we can't just leave it like this. Let's try to find a solution. |
| s02_e04_c04_u001 | Ross | 0.28 | Monica | 0.50 | Monica | Wait, where are you going? |
| s10_e17_c02_u000 | Ross | 0.22 | Monica | 0.11 | Monica | Thanks for the compliment. I'm glad you enjoyed it. Have a good night! |
| s02_e04_c04_u001 | Ross | 0.47 | Monica | 0.41 | Monica | Sure thing, go ahead and ask.  (Note: Person A's communication style is generally friendly… |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.47 | Monica | Yes, I did. What's on your mind? |
| s08_e03_c06_u001 | Ross | 0.73 | Monica | 0.41 | Monica | I don't know, I mean, we did have some great times together, but I think it's best if we j… |
| s05_e12_c13_u001 | Monica | 0.56 | Monica | 0.17 | Monica | Hey there! I'm glad to hear you've found a new source of income. That's awesome! Let me kn… |
| s01_e01_c01_u001 | Monica | 0.50 | Monica | 0.29 | Monica | Well, I guess you could say I'm a bit of a rebel, huh? But seriously, I couldn't help but … |
| s01_e09_c10_u001 | Monica | 0.24 | Monica | 0.47 | Monica | Oh no, I hope it's not burning! Let me check the oven temperature. |
| s10_e12_c05_u000 | Ross | 0.72 | Monica | 0.20 | Monica | Alright, alright. I'll pick you, you win. But no speeches or anything, okay? Just keep it … |
| s03_e21_c08_u001 | Ross | 0.29 | Monica | 0.68 | Monica | Ow, really? I didn't realize it was that bad. But I'll be alright, I promise. |
| s01_e05_c12_u001 | Ross | 0.48 | Monica | 0.44 | Monica | Wow, that's impressive! You did your own laundry? I'm proud of you. Keep up the good work! |
| s09_e21_c02_u000 | Monica | 0.32 | Monica | 0.24 | Monica | Huh. Except, I'm not the one giving the gift to Phoebe. You can hide it from her if you wa… |
| s01_e04_c05_u001 | Monica | 0.72 | Monica | 0.68 | Monica | Oh. (pauses) Yes, I'll be right there. (pauses) Just a moment, please. (pauses) I'll trans… |
| s10_e04_c03_u000 | Ross | 0.58 | Monica | 0.22 | Monica | I see. Well, it's a shame that things didn't go as planned. But you're right, she probably… |
| s07_e16_c10_u001 | Ross | 0.56 | Monica | 0.22 | Monica | Yes, we go way back. I've known Carol since college. |
| s04_e04_c01_u001 | Monica | 0.55 | Monica | 0.58 | Monica | Oooh, I see. Thanks for letting me know. I'll make sure to put the empty carton in the tra… |
| s04_e23_c02_u001 | Ross | 0.56 | Monica | 0.56 | Monica | Well-well, I'll think about it. |
| s05_e12_c13_u001 | Monica | 0.56 | Monica | 0.62 | Monica | Oh, I see. Well, I'll be on my way then. Nice running into you! |
| s01_e05_c12_u001 | Ross | 0.82 | Monica | 0.32 | Monica | Well, it's not the end of the world, is it? We can still use the pink clothes. And I'll be… |
| s10_e09_c05_u000 | Ross | 0.59 | Monica | 0.38 | Monica | Yes, I'll be right here when you get back. Trust me, you'll love it. |
| s02_e08_c08_u001 | Ross | 0.50 | Monica | 0.27 | Monica | (laughs) Well, I'm glad we're on the same page about your quirks. But seriously, I do appr… |
| s08_e20_c01_u001 | Monica | 0.47 | Monica | 0.50 | Monica | Oh no, not my mom! How could we have forgotten to invite her? This is a disaster! I can't … |
| s02_e04_c11_u001 | Ross | 0.50 | Monica | 0.35 | Monica | I see. Well, just remember, there's no pressure. Take it slow and see where things go. Goo… |
| s01_e24_c08_u001 | Monica | 0.88 | Monica | 0.59 | Monica | Right, I forgot about that. I'll go pick them up then. Thanks for reminding me. |
| s07_e24_c05_u001 | Monica | 0.50 | Monica | 0.68 | Ross | Oh, wow! Congratulations, Person B! I'm so happy for you! I wish you both a lifetime of ha… |
| s02_e02_c08_u001 | Monica | 0.52 | Monica | 0.65 | Monica | Oh no, that's terrible! Did you report it to the bank? You should call them right away. An… |
| s10_e04_c03_u000 | Ross | 0.35 | Monica | 0.15 | Monica | That's a great idea! Let's see what we can do with this cake. Maybe we can turn it into a … |
| s09_e21_c02_u000 | Monica | 0.58 | Monica | 0.29 | Monica | New thing? I'm not sure. Let me take a look. |
| s04_e23_c02_u001 | Ross | 0.68 | Monica | 0.53 | Monica | Well, I'd love to, but I have some things I need to take care of here. I hope you have an … |
| s04_e05_c12_u001 | Ross | 0.59 | Monica | 0.22 | Monica | Wait, ten bucks? That's it? But what about the love, the connection, the... never mind. Ke… |
| s10_e04_c04_u000 | Ross | 0.61 | Monica | 0.24 | Monica | Yes, I'm ready. Let's do this. |
| s02_e03_c06_u001 | Monica | 0.59 | Monica | 0.47 | Monica | But it'll add character to the room! And it's not even that expensive. Person A: Come on, … |
| s05_e12_c13_u001 | Monica | 0.59 | Monica | 0.62 | Monica | Oh, I see! That's really interesting. So you've started a new job and you're earning money… |
| s08_e18_c04_u001 | Ross | 0.18 | Monica | 0.29 | Monica | Oh, just checking some photos. Don't worry, I haven't forgotten the film. |
| s05_e01_c08_u001 | Ross | 0.59 | Monica | 0.56 | Monica | Yeah, I do. I think you should go, take some time for yourself, clear your head, it'll be … |
| s07_e06_c08_u001 | Ross | 0.59 | Ross | 0.47 | Monica | Well okay-Well don't ruin it! Just play along at least! (pauses) Congratulations, [Bride's… |
| s10_e10_c05_u000 | Ross | 0.80 | Monica | 0.41 | Monica | Person D is a pilot. |
| s03_e05_c14_u001 | Ross | 0.68 | Monica | 0.47 | Monica | Really? You'd actually do that? I mean, I'm not sure that's the best idea. Maybe consider … |
| s05_e22_c04_u001 | Monica | 0.36 | Monica | 0.50 | Monica | Whoa, really? That's quite something. But why would anyone need that? |
| s08_e04_c06_u001 | Ross | 0.52 | Monica | 0.76 | Monica | Hi there! No, I don't need anything at the moment, but thank you for offering. I'm good, j… |
| s07_e16_c12_u001 | Ross | 0.88 | Monica | 0.17 | Monica | Sure thing! I'd be happy to help out again. Let me know how long you'll be and I'll make s… |
| s02_e01_c07_u001 | Ross | 0.38 | Monica | 0.65 | Monica | Oh, really? That's interesting. So, when does he plan on making an appearance? |
| s06_e09_c03_u001 | Monica | 0.29 | Monica | 0.38 | Ross | Really? You trust me? Even after what happened? Person A: Yes, I do. I believe in us, and … |
| s10_e04_c03_u000 | Ross | 0.41 | Monica | 0.62 | Monica | Really? I had no idea. That's amazing! |
| s05_e05_c06_u001 | Ross | 0.71 | Ross | 0.07 | Monica | I'm here for you, [Other Person]. It's going to be okay. We'll find a way to make this wor… |
| s10_e16_c11_u000 | Ross | 0.58 | Monica | 0.27 | Monica | Whoa, hold on a sec. Let's not jump to conclusions here. Let me explain. [Or] Person A: He… |
| s10_e12_c05_u000 | Ross | 0.44 | Monica | 0.08 | Monica | Hey there, I understand your concern. Let's figure out a solution for the groomsman situat… |
| s09_e07_c04_u000 | Ross | 0.78 | Monica | 0.22 | Monica | Nice to meet you. What brings you here today? |
| s07_e24_c05_u001 | Monica | 0.76 | Monica | 0.22 | Monica | I tripped over a loose cobblestone. I'm fine, just a bit shaken up. |
| s02_e04_c11_u001 | Ross | 0.35 | Monica | 0.13 | Monica | It's not easy, I get it. But if you're ready, then go for it. I believe in you. |
| s05_e21_c04_u001 | Monica | 0.62 | Monica | 0.65 | Monica | Oh, that? I was just helping Person C move some heavy boxes. They were really awkwardly sh… |
| s07_e24_c05_u001 | Monica | 0.53 | Monica | 0.32 | Monica | Come on, it's not a big deal. We'll just grab something quick. We've got some time before … |
| s01_e05_c07_u001 | Ross | 0.82 | Monica | 0.38 | Monica | What do you mean, "those"? I'm not quite following. Could you please clarify? |
| s02_e04_c04_u001 | Ross | 0.65 | Monica | 0.53 | Monica | Oh, I see. Well, it's not easy being in a new relationship, especially after being with so… |
| s09_e07_c04_u000 | Ross | 0.38 | Monica | 0.56 | Monica | Oh, that's hilarious! I wish I could have seen that. Phoebe could use a good laugh right n… |
| s06_e05_c04_u001 | Ross | 0.59 | Monica | 0.83 | Monica | Oh, sweetie, thank you so much for taking care of that. I really appreciate it. You're alw… |
| s02_e04_c11_u001 | Ross | 0.35 | Monica | 0.44 | Monica | Well, I suppose that's one way to approach it. Good luck. |
| s10_e15_c12_u000 | Ross | 0.59 | Monica | 0.83 | Monica | Yeah, I know, it's crazy! I mean, I thought I was done with that job, but I guess they can… |
| s04_e05_c12_u001 | Monica | 0.62 | Monica | 0.20 | Monica | Sure thing, I'll be right back with those cough drops. But, uh, about Amanda, did she ment… |
| s09_e07_c09_u000 | Ross | 0.68 | Ross | 0.12 | Monica | I recited a rap for Emma, and it made her laugh. It's a classic, you know? "I like big but… |
| s02_e16_c14_u001 | Ross | 0.52 | Monica | 0.41 | Monica | (laughs) Oh, you're a bold one, aren't you? Well, let me just check and see... (pauses dra… |
| s08_e22_c07_u001 | Ross | 0.50 | Monica | 0.38 | Monica | What's going on with project X?  (Note: Person A's communication style is generally direct… |
| s02_e02_c08_u001 | Monica | 0.83 | Monica | 0.53 | Monica | Well, I'll give you that. You're pretty convincing. But I still think you wanted me to fin… |
| s06_e05_c04_u001 | Ross | 0.94 | Monica | 0.59 | Monica | Well, I guess I just don't get it then. I mean, I've only been married once. It's just not… |
| s05_e10_c06_u001 | Monica | 0.27 | Monica | 0.62 | Monica | What?! How could you say that? You're the one who set us up in the first place! |
| s05_e21_c04_u001 | Monica | 0.56 | Monica | 0.35 | Monica | I'm just saying, it seems like a lot of effort for not much gain.  (Note: Person A's commu… |
| s03_e16_c06_u001 | Ross | 0.82 | Monica | 0.59 | Monica | Hi there! I see you found me. How can I help you today? |
| s02_e07_c11_u001 | Ross | 0.53 | Monica | 0.71 | Monica | Well, I didn't, did I? I kept it to myself because I didn't want to ruin things between us… |
| s10_e15_c12_u000 | Ross | 0.45 | Monica | 0.56 | Monica | Well, you know, it's not that simple. But thanks for the encouragement. I'll think about i… |
| s05_e01_c08_u001 | Ross | 0.53 | Monica | 0.50 | Monica | You're welcome!  (Note: Person A's communication style is generally positive and affirmati… |
| s02_e04_c04_u001 | Ross | 0.44 | Monica | 0.17 | Monica | Yes, I would. Patience is a virtue, after all. |
| s02_e07_c04_u001 | Ross | 0.29 | Monica | 0.35 | Monica | That's nice. I've always liked cats. |
| s09_e20_c01_u000 | Monica | 0.41 | Monica | 0.29 | Monica | I don't know, maybe it could work under certain circumstances. It's just a thought. |
| s01_e09_c10_u001 | Monica | 0.53 | Monica | 0.22 | Monica | Okay, let's clear this up. You said, "I got the keys," which implies that you have them in… |
| s05_e01_c08_u001 | Ross | 0.71 | Ross | 0.35 | Monica | It's kind of sudden, but I guess I could give it some thought. I mean, I don't know you th… |
| s04_e15_c08_u001 | Monica | 0.50 | Monica | 0.17 | Monica | Wait a minute, electrical plans? What's going on here? Are we planning something? Should I… |
| s04_e24_c19_u001 | Monica | 0.62 | Monica | 0.24 | Monica | Hmm, I see. I'll give it some thought and try to do the right thing. Thanks for your advic… |
| s08_e20_c01_u001 | Monica | 0.50 | Monica | 0.50 | Monica | Oh, well that's too bad. Let's just make it a small gathering then. |
| s07_e24_c05_u001 | Monica | 0.62 | Monica | 0.24 | Monica | Good luck with the wedding today. I know how tough it can be. Take care. |
| s02_e07_c04_u001 | Ross | 0.35 | Monica | 0.38 | Monica | Hmm, interesting. I hadn't heard that before. Do you have a name picked out yet? |
| s03_e05_c11_u001 | Ross | 0.68 | Monica | 0.50 | Monica | Oh, I see. So it's just you then? |
| s05_e01_c08_u001 | Ross | 0.82 | Monica | 0.38 | Monica | Really? Two tickets? Let's go then! |
| s09_e07_c04_u000 | Ross | 0.76 | Monica | 0.29 | Monica | That's great to hear! I bet Person E really appreciated it. And Phoebe's going to do great… |
| s03_e16_c06_u001 | Ross | 0.38 | Monica | 0.35 | Monica | I understand, [Other Person]. I really do. But I can't keep living with this guilt. I want… |
| s07_e16_c05_u001 | Ross | 0.65 | Monica | 0.83 | Monica | Oh my goodness! Person D, that's hilarious! I've never heard of that one before. I bet it … |
| s02_e08_c08_u001 | Ross | 0.64 | Monica | 0.42 | Monica | That's interesting. What was the other thing? |
| s10_e04_c03_u000 | Ross | 0.78 | Monica | 0.35 | Monica | No science stuff, please. Just a regular birthday. |
| s03_e11_c11_u001 | Ross | 0.74 | Ross | 0.24 | Monica | Really? I've always thought high collars and baggy pants were more for a casual, laid-back… |
| s10_e10_c05_u000 | Ross | 0.71 | Monica | 0.05 | Monica | That's a tough one. I'll miss this place for sure. But new opportunities often come with a… |
| s05_e07_c09_u001 | Monica | 0.45 | Monica | 0.27 | Monica | I'll stall him for a bit. Just give me a sec. |
| s03_e16_c02_u001 | Ross | 0.44 | Monica | 0.32 | Monica | Hm? That's a new voice. Can't say I've met you before. |
| s08_e03_c06_u001 | Ross | 0.56 | Monica | 0.22 | Monica | Alright, let's go inside then. You go ahead and talk first. I'll listen. |
| s09_e08_c01_u000 | Ross | 0.44 | Monica | 0.38 | Monica | Yeah, that'll be fine. Let's go upstairs and talk. (using "yeah" and "that'll be fine" fro… |
| s03_e25_c05_u001 | Ross | 0.18 | Monica | 0.29 | Monica | Just this once, let's break the rules. |
| s07_e21_c03_u001 | Monica | 0.61 | Monica | 0.32 | Monica | Oh, no way! Don't worry, I'll help you out. Let's get started right away. What do you want… |
| s02_e04_c06_u001 | Ross | 0.56 | Monica | 0.68 | Monica | Oh, really? That's interesting. So you changed your mind? |
| s09_e22_c02_u000 | Ross | 0.65 | Monica | 0.85 | Monica | Oh, hi! We were just looking for some clothes. Did you find anything good? |
| s10_e04_c02_u000 | Monica | 0.50 | Monica | 0.24 | Monica | Mmm hmm, I understand. It's just hard for us to let go of these moments. But, let's make s… |
| s04_e15_c11_u001 | Monica | 0.47 | Monica | 0.65 | Monica | Really? Let me see! But be careful, I don't want anything to get damaged! |
| s01_e05_c02_u001 | Ross | 0.47 | Monica | 0.24 | Monica | Oh, that's unfortunate about the rats. But sure, sevenish it is. See you there. |
| s02_e02_c08_u001 | Monica | 0.39 | Monica | 0.19 | Monica | Hey, they might be out running errands or grabbing lunch. Let me check in with them. |
| s07_e06_c01_u001 | Monica | 0.50 | Monica | 0.20 | Monica | So you're trying to get out of doing something, huh? Well, I don't really care. You do wha… |
| s02_e19_c11_u001 | Monica | 0.38 | Monica | 0.18 | Monica | Really? Really?! Betray a goddess for a lightning bearer? I can't believe we're having thi… |
| s02_e02_c08_u001 | Monica | 0.68 | Monica | 0.41 | Monica | Oh, Julie and Person E, huh? I didn't know they were having lunch together. Did they invit… |
| s09_e07_c13_u000 | Ross | 0.32 | Monica | 0.29 | Monica | (laughs) Alright, alright, I get it! You're really into her, huh? Well, go on then, make h… |
| s01_e05_c12_u001 | Ross | 0.41 | Monica | 0.32 | Monica | That's cool, I get it. It's empowering to take care of yourself and build confidence. Good… |
| s04_e01_c01_u001 | Ross | 0.47 | Monica | 0.62 | Monica | Oh no, I'm sorry to hear that. Good luck with that. Let me know if you need anything from … |
| s01_e15_c10_u001 | Monica | 0.64 | Monica | 0.38 | Monica | Oh no, that's unfortunate. I'll see if I can help find a replacement. |
| s03_e12_c15_u001 | Ross | 0.53 | Monica | 0.56 | Monica | Huh. No, I'm not jealous. I just thought you were married to Person D. That's all. |
| s02_e02_c08_u001 | Monica | 0.64 | Monica | 0.15 | Monica | I'm not buying it. You're just trying to cover up your tracks. I knew you couldn't keep it… |
| s02_e07_c11_u001 | Ross | 0.50 | Monica | 0.58 | Monica | Well that works out good, because I'm not listening. |
| s06_e05_c10_u001 | Ross | 0.58 | Monica | 0.68 | Monica | Well, now, wait a minute. I may have threatened the judge, but you're the one who put me i… |
| s08_e03_c06_u001 | Ross | 0.58 | Monica | 0.20 | Monica | Shoot, I didn't see that coming. Alright, you go ahead and spill it out then. I'll listen. |
| s05_e21_c04_u001 | Ross | 0.28 | Monica | 0.29 | Monica | Hey there! How's it going? Is everything alright? |
| s10_e15_c12_u000 | Ross | 0.82 | Monica | 0.41 | Monica | Oh, absolutely! I can't wait to get started. It's a fantastic opportunity, and the financi… |
| s02_e02_c08_u001 | Monica | 0.62 | Monica | 0.35 | Monica | You know, it's important to take care of yourself too. I'm glad you had a nice lunch. Let … |
| s08_e20_c01_u001 | Monica | 0.58 | Monica | 0.62 | Monica | Ish. I just don't think I can bear it without my sisters. |
| s03_e07_c14_u001 | Ross | 0.59 | Monica | 0.59 | Monica | Oh no, what's wrong? You need some help or just need to vent? I'm here for you. |
| s04_e04_c01_u001 | Monica | 0.71 | Monica | 0.65 | Monica | Oh, I'm so sorry about that! I must have missed seeing that it was empty. Thank you for le… |
| s02_e03_c09_u001 | Monica | 0.42 | Monica | 0.10 | Monica | Hide the Lamp, huh? I'm not really in the mood for that game right now. But, hey, did you … |
| s01_e15_c10_u001 | Monica | 0.47 | Monica | 0.32 | Monica | I can't do it for that price. Sorry. |
| s10_e04_c03_u000 | Ross | 0.50 | Monica | 0.20 | Monica | Alrighty then, let me just double check that for you. That sequence number you mentioned, … |
| s01_e09_c10_u001 | Monica | 0.53 | Monica | 0.35 | Monica | Well, then who does? Let's find out and get this show on the road! |
| s02_e03_c06_u001 | Monica | 0.53 | Monica | 0.76 | Monica | Oh, come on, [Other Person]. It's not like we have a surplus of tacky lamps. This one is u… |
| s02_e10_c04_u001 | Ross | 0.58 | Monica | 0.55 | Monica | I see. Well, good luck with that. Let me know how it goes. I'll be here. |
| s08_e22_c07_u001 | Ross | 0.48 | Monica | 0.32 | Monica | Have you ever seen a really strange cloud formation before? |
| s07_e16_c05_u001 | Ross | 0.73 | Monica | 0.32 | Monica | Well, I'll just make sure to keep a roll of toilet paper handy from now on. Pranks or no p… |
| s02_e08_c08_u001 | Ross | 0.39 | Monica | 0.22 | Monica | Hey, do you guys have any recommendations for a good Italian restaurant in the area? I'd r… |
| s02_e08_c03_u001 | Ross | 0.45 | Monica | 0.24 | Monica | Oh, hey there. It's been a while. How have you been?  (Note: Person A's communication styl… |
| s08_e04_c07_u001 | Ross | 0.59 | Monica | 0.29 | Monica | Why not? Who's going to see it and why should I care? |
| s05_e20_c08_u001 | Monica | 0.59 | Ross | 0.41 | Monica | Hold on a sec. What's the rush? |
| s07_e16_c10_u001 | Ross | 0.45 | Monica | 0.39 | Monica | That's just a freckle. No big deal. |
| s02_e04_c11_u001 | Ross | 0.68 | Monica | 0.11 | Monica | Maybe you're right. It's just that I've seen how things can go wrong when we act on impuls… |
| s05_e12_c13_u001 | Monica | 0.65 | Monica | 0.32 | Monica | I was just passing by and thought I'd drop in. Is everything alright? |
| s02_e05_c07_u001 | Monica | 0.42 | Monica | 0.50 | Monica | Oh, you were at a party? That's where all the good things happen, isn't it? Just remember,… |
| s03_e16_c06_u001 | Ross | 0.38 | Monica | 0.24 | Monica | I'm glad you understand. I just want to make things clear. It's all a misunderstanding. |
| s02_e04_c04_u001 | Ross | 0.38 | Monica | 0.27 | Monica | I'd make him wait for it. And believe me, he'll be begging for it by the end of it. Trust … |
| s03_e16_c02_u001 | Ross | 0.85 | Monica | 0.47 | Monica | Nobody, it's not Person D. |
| s03_e21_c09_u001 | Ross | 0.44 | Monica | 0.17 | Monica | Sure thing! Let's get this done together. |
| s02_e02_c08_u001 | Monica | 0.71 | Monica | 0.22 | Monica | That's cool. I hope you had a nice time. Let me know if you want to join us at the park la… |
| s10_e17_c04_u000 | Ross | 0.59 | Monica | 0.22 | Monica | That's just lovely to hear. I'm so glad we had that experience together. It's moments like… |
| s01_e05_c07_u001 | Ross | 0.68 | Monica | 0.59 | Monica | Oh, thank you so much for explaining that to me! I really appreciate it. I guess I'll just… |
| s07_e16_c10_u001 | Ross | 0.24 | Monica | 0.32 | Monica | Oh, I see where you're coming from. But sometimes, you just have to let kids be kids, you … |
| s03_e21_c09_u001 | Ross | 0.36 | Monica | 0.78 | Monica | Well, I hope this is going to be good. Since when do you think I don't wear enough of this… |
| s09_e08_c01_u000 | Ross | 0.65 | Monica | 0.17 | Monica | I understand your concerns, but I believe it's important for Person D and Person E to conn… |
| s01_e05_c02_u001 | Ross | 0.44 | Monica | 0.65 | Monica | Well, I was planning on staying in and catching up on some work. Why do you ask? |
| s08_e04_c07_u001 | Ross | 0.24 | Monica | 0.17 | Monica | Why not? Just to make sure it's really being destroyed. I mean, I trust you, but I'd feel … |
| s08_e14_c07_u001 | Ross | 0.50 | Monica | 0.35 | Monica | I left my phone in the theater. I have to go back and get it. |
| s02_e10_c04_u001 | Ross | 0.65 | Monica | 0.65 | Monica | Oh, I see. Well, I guess we weren't on the same page then. It's fine, I suppose. Let me kn… |
| s04_e24_c19_u001 | Ross | 0.50 | Monica | 0.65 | Monica | Yeah, I guess so. It's just been a rough week, you know? But I'll get through it. Thanks f… |
| s05_e12_c13_u001 | Monica | 0.64 | Monica | 0.41 | Monica | Oh, cool! That's great. I didn't know that. Keep up the good work! |
| s03_e05_c14_u001 | Ross | 0.56 | Monica | 0.73 | Monica | [Other Person], you're forgetting that I was the one who kept our secret all these years. |
| s04_e15_c11_u001 | Monica | 0.58 | Monica | 0.44 | Monica | So.... how's it going? |
| s10_e16_c11_u000 | Ross | 0.62 | Monica | 0.27 | Monica | I'm sorry, I didn't mean to overlook your goodbye. I guess I was caught off guard by the s… |
| s04_e04_c01_u001 | Monica | 0.62 | Monica | 0.22 | Monica | I guess not. I'll make sure to do it next time. Sorry for the inconvenience. |
| s03_e21_c08_u001 | Ross | 0.53 | Monica | 0.65 | Monica | Argh! I can't believe this is happening to me again! But I can't miss the dinner, it's so … |
| s10_e04_c03_u000 | Ross | 0.52 | Monica | 0.10 | Monica | I see what you mean, but sometimes the little things matter the most. It's not just about … |
| s02_e07_c11_u001 | Ross | 0.41 | Monica | 0.24 | Monica | I'm sorry, I didn't mean to cause any distress. I value our friendship and I didn't realiz… |
| s07_e22_c15_u001 | Ross | 0.59 | Monica | 0.56 | Monica | I don't know, maybe he's just not used to being ignored. It's not like I was doing anythin… |
| s02_e16_c14_u001 | Ross | 0.68 | Monica | 0.41 | Monica | (sighs) Alright, fine. But don't say I didn't warn you. (pauses) Here it is. (reveals smal… |
| s07_e16_c12_u001 | Ross | 0.71 | Monica | 0.56 | Monica | I know, I know. But something came up. I can't leave him in that situation. We need to hel… |
| s02_e02_c08_u001 | Monica | 0.48 | Monica | 0.59 | Monica | What? Julie and Person F? That's unexpected. |
| s01_e05_c02_u001 | Ross | 0.55 | Monica | 0.11 | Monica | Person B? Just kidding! That would be too easy. Let me guess, it's Person C, right? Or may… |
| s05_e07_c09_u001 | Monica | 0.41 | Monica | 0.38 | Monica | That's not her name. |
| s02_e09_c04_u001 | Ross | 0.85 | Monica | 0.47 | Monica | Well, I suppose that's one way to spend our time together. But I'd rather focus on the goo… |
| s05_e05_c06_u001 | Ross | 0.47 | Monica | 0.20 | Monica | I'll help you out, my dear. Just give me a moment to think this through. (Pauses) I've got… |
| s06_e14_c06_u001 | Monica | 0.35 | Monica | 0.53 | Monica | I can't. Please, you do it for me. |
| s02_e07_c11_u001 | Ross | 0.21 | Monica | 0.15 | Monica | I get it, it's tough. But sometimes, things just don't work out the way we want them to. A… |
| s04_e01_c01_u001 | Ross | 0.65 | Monica | 0.65 | Monica | Well, all right then. Good luck with that. Let me know if you need anything before you go. |
| s10_e09_c02_u000 | Ross | 0.53 | Monica | 0.35 | Monica | It's stunning on you! What color is it? I'd be happy to help you accessorize it. |
| s04_e24_c19_u001 | Monica | 0.71 | Monica | 0.29 | Monica | Yes, now if that's alright with you. I need your advice on something important. |
| s07_e02_c10_u001 | Monica | 0.78 | Monica | 0.24 | Monica | Wow, eight scenarios? That's quite a lot! How much is scenario eight going to cost me? |
| s04_e21_c28_u001 | Monica | 0.71 | Monica | 0.38 | Monica | I'm sorry, I have other plans. |
| s02_e07_c11_u001 | Ross | 0.65 | Monica | 0.32 | Monica | Well, I see where you're coming from, but let's not dwell on the past, shall we? There's n… |
| s10_e17_c04_u000 | Ross | 0.47 | Monica | 0.44 | Monica | Oh, I slept alright, thanks for asking. How about you? |
| s01_e15_c10_u001 | Monica | 0.44 | Monica | 0.47 | Monica | I'm sorry, but I can't afford that right now. Let's find another solution. |
| s01_e05_c07_u001 | Ross | 0.44 | Monica | 0.44 | Monica | Yeah, she took my basket too. Just great. |
| s08_e22_c07_u001 | Ross | 0.59 | Monica | 0.50 | Monica | What do you mean, "Wow!"? Were you being irritating back then too? |
| s03_e16_c06_u001 | Ross | 0.38 | Monica | 0.41 | Monica | Great to see you too! What's the plan for today? |
| s08_e04_c07_u001 | Ross | 0.36 | Monica | 0.29 | Monica | I understand. But I still feel bad about it. It's just that, I thought she really wanted t… |
| s07_e14_c09_u001 | Ross | 0.68 | Monica | 0.50 | Monica | Oh, don't worry about me, I'm just fine. But let's not make this about me, shall we? Let's… |
| s01_e15_c10_u001 | Monica | 0.52 | Monica | 0.41 | Monica | I'm sorry, I can't help you with that. I didn't make a promise to Person D. Good luck find… |
| s05_e01_c08_u001 | Ross | 0.62 | Monica | 0.17 | Monica | Hey there! Long time no see. How have you been? I've been on Standby for a flight home for… |
| s05_e01_c08_u001 | Ross | 0.61 | Monica | 0.53 | Monica | Hm, what do you mean "pretty soon"? Is something happening? |
| s10_e04_c03_u000 | Monica | 0.53 | Monica | 0.71 | Monica | Oh wow, really? I had no idea. It's such a great bakery, isn't it? I'm so glad you like it… |
| s09_e08_c01_u000 | Ross | 0.76 | Monica | 0.53 | Monica | Well, I mean, sure, of course. But I'll make sure to set some boundaries. We don't want an… |
| s05_e05_c06_u001 | Ross | 0.50 | Monica | 0.17 | Monica | Oh, hey! No worries, take your time. I'm here for you. Go ahead and tell me what's on your… |
| s09_e04_c07_u000 | Monica | 0.24 | Monica | 0.13 | Monica | Hmm, really? I guess I didn't notice that. But sharks are fascinating creatures, aren't th… |
| s02_e10_c04_u001 | Ross | 0.68 | Monica | 0.62 | Monica | Oh really? And who might Person D be? I bet they're quite the character! |
| s06_e09_c03_u001 | Monica | 0.73 | Monica | 0.22 | Monica | I hope not, I'll try my best. But if I do, can I have some ice cream to make it better? |
| s02_e09_c04_u001 | Ross | 0.82 | Monica | 0.24 | Monica | A list about you? Uhh, I'm not sure I follow. Could you please clarify? |
| s02_e07_c11_u001 | Ross | 0.44 | Monica | 0.27 | Monica | You think it's easy for me too, huh? But when should I have said something? And why didn't… |
| s02_e04_c04_u001 | Ross | 0.52 | Monica | 0.35 | Monica | Well y'know, everyone's different. Maybe it's just not her thing yet. Or maybe they're sav… |
| s01_e15_c01_u001 | Monica | 0.56 | Monica | 0.20 | Monica | Sure thing. Here you go. Enjoy your cider. |
| s02_e05_c07_u001 | Ross | 0.44 | Monica | 0.26 | Monica | Hey there. What's up? |
| s07_e16_c10_u001 | Ross | 0.18 | Monica | 0.09 | Monica | I'm sorry if my jokes caused any discomfort. I'll make sure to be more mindful in the futu… |
| s07_e22_c15_u001 | Ross | 0.38 | Monica | 0.32 | Monica | I don't know. Maybe he's just confused. Or maybe he's trying to make things more complicat… |
| s02_e08_c08_u001 | Ross | 0.65 | Monica | 0.53 | Monica | Hmm, let me check. (pauses to look at phone or surrounding area) No, I didn't order a coat… |
| s03_e25_c05_u001 | Monica | 0.73 | Monica | 0.41 | Ross | I don't believe this... I mean, I guess it's flattering, but I didn't sign up for this. I'… |
| s05_e21_c04_u001 | Monica | 0.48 | Monica | 0.53 | Monica | Oh, my cat again? I didn't mean to startle you. He's just playful. |
| s05_e01_c08_u001 | Ross | 0.55 | Monica | 0.48 | Monica | Right! You're making the right decision. Good for you. |
| s09_e07_c13_u000 | Ross | 0.27 | Monica | 0.50 | Monica | Well, well, you're really getting into the spirit of things, aren't you? |
| s05_e05_c06_u001 | Ross | 0.78 | Monica | 0.35 | Monica | Oh no, I see. I didn't realize it was that serious. I'm sorry for giving you advice that m… |
| s09_e07_c13_u000 | Ross | 0.35 | Monica | 0.31 | Monica | And if it's a good one, you know, you might just have to share it with the rest of us. |
| s01_e04_c05_u001 | Monica | 0.41 | Monica | 0.41 | Monica | Yeah, I'm good. They can be told I'm okay. |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.65 | Monica | I see. Well, alright then. Let's pack up your things, shall we? |
| s08_e14_c07_u001 | Ross | 0.53 | Monica | 0.59 | Monica | Oh, Mona's with you? That's great! What movie did you guys go see? |
| s09_e05_c12_u000 | Ross | 0.53 | Monica | 0.41 | Monica | I'm just checking on Person D, don't want to worry about her while we're here. She spit up… |
| s01_e04_c05_u001 | Monica | 0.76 | Monica | 0.73 | Monica | Really? Well, I've been fine, I swear. Just give them the okay then. |
| s03_e16_c06_u001 | Ross | 0.50 | Monica | 0.18 | Monica | I'll make sure to be up by then. And don't worry, I'll try to make it worth your while. |
| s02_e08_c08_u001 | Ross | 0.65 | Monica | 0.05 | Monica | Eh, I guess that's true. But writing's not my thing anyway. I'll leave it to the pros. |
| s07_e06_c01_u001 | Monica | 0.47 | Monica | 0.35 | Monica | That's an interesting idea. But I'm not sure if Phoebe would be okay with that. We should … |
| s02_e08_c08_u001 | Ross | 0.67 | Monica | 0.15 | Monica | I don't see it... but I want to. I need to understand what's on that paper. If you won't l… |
| s06_e13_c08_u001 | Ross | 0.62 | Monica | 0.38 | Monica | Really? I thought you two would make a great couple. You know, you have a lot in common. P… |
| s10_e09_c02_u000 | Ross | 0.80 | Monica | 0.35 | Monica | Well, it's a bold choice. But if you're feeling confident, then go for it! |
| s05_e01_c08_u001 | Ross | 0.61 | Monica | 0.20 | Monica | Great! I'm glad you're considering it. Take your time and make sure you're ready when you … |
| s07_e16_c12_u001 | Ross | 0.18 | Monica | 0.59 | Monica | I'm sorry, Person D. I can't make it to the club opening tonight. I have a prior commitmen… |
| s10_e09_c05_u000 | Ross | 0.59 | Monica | 0.41 | Monica | Absolutely, my dear! Go try on those pants and I'll pick out the perfect shirt to match. T… |
| s05_e04_c01_u001 | Monica | 0.59 | Monica | 0.78 | Monica | Wow, Mon, I had no idea! Congratulations on the new relationship! That's so exciting! I'm … |
| s03_e25_c05_u001 | Monica | 0.68 | Monica | 0.62 | Monica | Person C and I are moving out, and everything is changing around here. |
| s10_e17_c02_u000 | Ross | 0.61 | Monica | 0.27 | Monica | I'm glad you had a good time. I'll see you soon. Good night. |
| s09_e07_c04_u000 | Ross | 0.68 | Monica | 0.32 | Monica | Wow, that's amazing! I wish I could have seen it. Phoebe could use a good laugh right now.… |
| s03_e11_c11_u001 | Ross | 0.56 | Monica | 0.47 | Monica | Really? What's Person D up to now? I'm always curious about their antics. |
| s02_e04_c06_u001 | Ross | 0.53 | Monica | 0.59 | Monica | Hmph, is that so? Well, I'm glad I could provide some entertainment for you then. |
| s03_e19_c06_u001 | Ross | 0.53 | Monica | 0.44 | Monica | I see. Well, keep the mug then. But return the book and the T-shirt please. |
| s05_e01_c08_u001 | Ross | 0.55 | Monica | 0.34 | Monica | Go on then. It's for the best. |
| s03_e21_c09_u001 | Ross | 0.53 | Monica | 0.35 | Monica | Be more careful next time, please. |
| s02_e02_c08_u001 | Monica | 0.58 | Monica | 0.53 | Monica | I see. Well, I'm not going to judge you for that. But, you really need to tell your brothe… |
| s02_e01_c07_u001 | Ross | 0.42 | Monica | 0.24 | Monica | Good. Then let's just carry on as usual, shall we? |
| s02_e03_c06_u001 | Monica | 0.59 | Monica | 0.73 | Monica | Well, I'll tell you what, if I'm just renting a room, then why don't you just kick me out … |
| s03_e12_c15_u001 | Ross | 0.78 | Monica | 0.24 | Monica | I guess I just don't understand why she needs to involve you in her life like that. It's n… |
| s02_e04_c04_u001 | Ross | 0.53 | Monica | 0.59 | Monica | Really? I find it incredibly alluring when a man is in control of his desires and isn't pr… |
| s01_e21_c02_u001 | Monica | 0.62 | Monica | 0.68 | Monica | Well, you know what? Let's not compare, let's create! We can make something together. What… |
| s01_e21_c02_u001 | Monica | 0.58 | Monica | 0.41 | Monica | I mean, I know it's hard, but we can't keep dwelling on the past. It's time to move forwar… |
| s02_e10_c04_u001 | Monica | 0.71 | Monica | 0.50 | Monica | I see. Well, I guess it's good to know that he's sober then. But why did you say he was fu… |
| s03_e21_c09_u001 | Ross | 0.34 | Monica | 0.65 | Monica | Well, I hope this will make me more sophisticated, but since when do you think I don't wea… |
| s10_e15_c12_u000 | Ross | 0.62 | Monica | 0.62 | Monica | I got offered a job interview at Bloomingdale's! |
| s03_e12_c15_u001 | Ross | 0.34 | Monica | 0.41 | Monica | Whoa, you're really going for it, aren't you? Good luck with that! |
| s08_e22_c07_u001 | Ross | 0.67 | Monica | 0.35 | Monica | Fine, we'll not speak. But I'll be here, just in case you need someone to irritate. |
| s10_e15_c12_u000 | Ross | 0.68 | Monica | 0.18 | Monica | I'm still going. It's a good offer, but I can't go back now. I've moved on. |
| s10_e09_c02_u000 | Ross | 0.68 | Monica | 0.32 | Monica | Absolutely! I'd be happy to help. What's the occasion and what colors or styles do you pre… |
| s03_e19_c06_u001 | Ross | 0.41 | Monica | 0.44 | Monica | I understand, but those were my favorite things. I'd really like to have them back. |
| s05_e10_c06_u001 | Monica | 0.59 | Monica | 0.65 | Monica | Oh, just a little caught up with some things. How about you? How's it going? |
| s07_e06_c08_u001 | Ross | 0.83 | Monica | 0.74 | Monica | Well okay-Well don't ruin it! Just play along at least! |
| s05_e04_c01_u001 | Monica | 0.78 | Monica | 0.53 | Monica | Oh, it's okay. I didn't mean to startle you. I was just surprised to see you awake. |
| s03_e16_c06_u001 | Ross | 0.71 | Monica | 0.44 | Monica | Really? I mean, I thought we were done with all of this. But, I'm glad we're on the same p… |
| s07_e04_c02_u001 | Monica | 0.56 | Monica | 0.41 | Monica | Ahh, that's wonderful news! But, I'm not entirely sure about the perks that come with the … |
| s08_e04_c07_u001 | Ross | 0.41 | Monica | 0.22 | Monica | You think they'll see you as weak if they see us together? That's what you're really worri… |
| s02_e15_c12_u001 | Ross | 0.65 | Monica | 0.35 | Monica | Alright, let's move on then. |
| s05_e04_c01_u001 | Monica | 0.38 | Monica | 0.53 | Monica | Oh, a new guy huh? Well, I'm happy for you! But just give me a sec to gather myself here. … |
| s10_e04_c03_u000 | Ross | 0.41 | Monica | 0.41 | Monica | Oh, good. I hope it's not melting. That cake was a labor of love. |
| s02_e04_c11_u001 | Ross | 0.59 | Monica | 0.53 | Monica | Really? Alright then, I'll see you later. Have a good one! |
| s10_e09_c05_u000 | Ross | 0.50 | Monica | 0.32 | Monica | I know it seems expensive, but just think about how often you'll wear it and how much joy … |
| s10_e15_c12_u000 | Ross | 0.59 | Monica | 0.31 | Monica | Hey there! How's it going? |
| s10_e15_c12_u000 | Ross | 0.65 | Monica | 0.22 | Monica | But I don't want to leave you in a bind, you know. Let me see if there's a way we can work… |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.65 | Monica | Oh, I see. Well, it's still a nice thing to have, isn't it? |
| s10_e12_c05_u000 | Ross | 0.56 | Monica | 0.07 | Monica | (sighs) Alright, you've convinced me. I'll make Person D very happy and pick you as a groo… |
| s03_e11_c11_u001 | Ross | 0.88 | Monica | 0.50 | Monica | I know, right? But he seemed sincere. I'll let you know how it goes. |
| s04_e21_c06_u001 | Ross | 0.59 | Monica | 0.44 | Monica | Wow, you've really given this a lot of thought, haven't you? Tell me more about it. |
| s04_e23_c02_u001 | Ross | 0.87 | Monica | 0.68 | Monica | What?! I'd love to, but I really can't right now. I've got a lot on my plate. |
| s02_e10_c04_u001 | Ross | 0.55 | Monica | 0.38 | Monica | I see. Well, I guess it's only fair that we both explore new relationships then. Good luck… |
| s04_e23_c02_u001 | Ross | 0.68 | Monica | 0.29 | Monica | I'm sorry I can't make it. I've got some things coming up. But have a great time! |
| s02_e08_c01_u001 | Monica | 0.42 | Monica | 0.58 | Monica | I know, right? It was quite a surprise. |
| s10_e04_c04_u000 | Ross | 0.83 | Monica | 0.34 | Monica | Alright, let's get started. |
| s06_e13_c08_u001 | Ross | 0.82 | Monica | 0.31 | Monica | Hey there! How's it going? |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.44 | Monica | Really? You think so? Person A: I see what you mean. Person A: It's not a big deal, though… |
| s07_e24_c05_u001 | Monica | 0.39 | Monica | 0.32 | Monica | Can I just say, you look beautiful today. Good luck with your new life. I'll be here when … |
| s02_e07_c11_u001 | Ross | 0.53 | Monica | 0.62 | Monica | Oh. I see. That's too bad. Let me know if there's anything I can do to help. |
| s04_e04_c01_u001 | Monica | 0.58 | Monica | 0.32 | Monica | Hey there! How can I help you out? |
| s03_e15_c04_u001 | Ross | 0.78 | Monica | 0.41 | Monica | Not much, just here and there. How about you? |
| s03_e11_c04_u001 | Monica | 0.59 | Monica | 0.76 | Monica | Oh, I know right? It's just so draining. But I guess we all have to do what we have to do … |
| s06_e23_c06_u001 | Monica | 0.36 | Monica | 0.22 | Monica | (laughs) Well, I think I've got a better idea. Let's make him laugh instead. (pauses) Sand… |
| s03_e21_c08_u001 | Ross | 0.55 | Monica | 0.41 | Monica | Ow, really? I didn't know you were a doctor now. I'll have to remember that for next time.… |
| s01_e21_c02_u001 | Monica | 0.76 | Monica | 0.35 | Monica | Well, I mean, sure, but have you considered asking her to let you use her supplies or tick… |
| s03_e12_c15_u001 | Ross | 0.24 | Monica | 0.56 | Monica | Oh, I'm not jealous, I'm just saying, y'know, she could have other friends who aren't you.… |
| s10_e10_c05_u000 | Ross | 0.27 | Monica | 0.38 | Monica | Doctor. |
| s02_e04_c04_u001 | Ross | 0.47 | Monica | 0.72 | Monica | Well y'know, we did other things too. It's not just about that. |
| s02_e04_c11_u001 | Ross | 0.29 | Monica | 0.53 | Monica | Okay. Goodnight. |
| s10_e15_c12_u000 | Ross | 0.68 | Monica | 0.47 | Monica | Good for you! I'm sure it will be an amazing experience. |
| s03_e05_c14_u001 | Ross | 0.50 | Monica | 0.73 | Monica | Well, let me just check that real quick. But, you know, it might take a bit of time to dou… |
| s09_e07_c09_u000 | Ross | 0.22 | Monica | 0.27 | Monica | Yes, I did! And she loved it! It was worth the embarrassment. But shhh, don't tell anyone,… |
| s04_e23_c02_u001 | Ross | 0.29 | Monica | 0.39 | Monica | Alright then, see you later. |
| s03_e25_c05_u001 | Monica | 0.69 | Monica | 0.32 | Monica | That's none of your business! Person A: He wanted it, I'm just helping him out. Person A: … |
| s04_e15_c08_u001 | Monica | 0.42 | Monica | 0.24 | Monica | Oh wow, electrical plans huh? Fascinating stuff. But no, Person D didn't ask me out. I was… |
| s10_e04_c03_u000 | Ross | 0.41 | Monica | 0.78 | Monica | Oh, I see. Well, I guess I'll be on my way then. Let me just make sure Emma is settled bef… |
| s10_e04_c03_u000 | Ross | 0.53 | Monica | 0.32 | Monica | That's so cool! I've always wanted to try making a bunny cake. You're really talented! |
| s02_e05_c07_u001 | Monica | 0.39 | Monica | 0.64 | Monica | Oh, really? What was he up to? It's been a while since I last saw him. |
| s03_e21_c08_u001 | Ross | 0.80 | Monica | 0.50 | Monica | Yeah, I'll think about it. But I'm really fine. |
| s08_e22_c07_u001 | Ross | 0.48 | Monica | 0.56 | Monica | Oh, um, I was just thinking about that time. Was it around, um, December or so? |
| s02_e04_c11_u001 | Ross | 0.35 | Monica | 0.50 | Monica | Well, maybe you should give it some thought beforehand. It's a big step, you know? |
| s05_e01_c08_u001 | Ross | 0.82 | Monica | 0.47 | Ross | Yes?  (Note: Person A's communication style is generally direct and often uses exclamation… |
| s05_e10_c06_u001 | Monica | 0.73 | Monica | 0.13 | Monica | That's rough, I guess we'll just have to find someone new to crush on then, huh? (laughs s… |
| s02_e08_c03_u001 | Ross | 0.29 | Monica | 0.17 | Monica | I see. It's complicated, isn't it? But we all have our desires and dreams. It's not easy t… |
| s08_e14_c07_u001 | Ross | 0.59 | Monica | 0.29 | Monica | Hmm, I see. Well, at least we both have our shared love for movies. And concession stand s… |
| s06_e13_c08_u001 | Ross | 0.61 | Monica | 0.18 | Monica | I'm glad you feel that way. Let me know when you two plan to go out, and I'll make sure to… |
| s01_e01_c01_u001 | Monica | 0.78 | Ross | 0.48 | Monica | Uh... I'll tell you later. Just give me a sec. |
| s02_e04_c04_u001 | Ross | 0.53 | Monica | 0.53 | Monica | Well, that's an interesting question. Let me think for a moment. It's not something I've k… |
| s02_e02_c08_u001 | Monica | 0.71 | Monica | 0.62 | Monica | I can't believe you did that. How could you even think about it when we were together? Tha… |
| s03_e19_c06_u001 | Ross | 0.58 | Monica | 0.73 | Monica | Oh, wow! I hadn't noticed that before. Thank you so much! I appreciate it. |
| s10_e04_c02_u000 | Ross | 0.39 | Monica | 0.50 | Monica | Person E is in the garden. I saw them watering the plants. |
| s04_e01_c01_u001 | Ross | 0.55 | Monica | 0.47 | Monica | Hmm, I see. Well, have you tried communicating with her about how you feel? Maybe she does… |
| s02_e16_c14_u001 | Monica | 0.69 | Monica | 0.56 | Monica | Whoa, did he forget to tell me? I thought we were meeting up. I'll wait for him then. |
| s04_e21_c14_u001 | Ross | 0.47 | Monica | 0.65 | Monica | Well, I mean, you seemed pretty invested in getting to know her better. And from what I sa… |
| s02_e07_c04_u001 | Ross | 0.44 | Monica | 0.56 | Monica | Oh, cool! That's exciting. I've always loved cats. |
| s05_e01_c08_u001 | Ross | 0.61 | Monica | 0.35 | Monica | I was just passing by and thought I'd stop in. How have you been? |
| s02_e05_c07_u001 | Ross | 0.62 | Monica | 0.27 | Monica | It was quite enjoyable, actually. The food was delicious and the company was great. How ab… |
| s10_e10_c05_u000 | Monica | 0.62 | Monica | 0.44 | Monica | Well, well, well, look who's trying to be fancy now! Transponding, huh? I've got a transpo… |
| s10_e13_c04_u000 | Ross | 0.56 | Monica | 0.67 | Monica | Oh, I see. Well, take care then. |
| s05_e05_c06_u001 | Ross | 0.76 | Monica | 0.68 | Monica | Oh no, not again. I can't believe this is happening. But I understand, I really do. It's j… |
| s03_e21_c09_u001 | Ross | 0.31 | Monica | 0.17 | Monica | It's alright. Keep going gently. Just remember to be light with it. |
| s09_e12_c09_u000 | Monica | 0.58 | Monica | 0.50 | Monica | Yes, we had a falling out a while back. I don't think he'd want to be seen with me. |
| s10_e15_c01_u000 | Ross | 0.47 | Monica | 0.44 | Monica | Yes, I'm sure. But this is all so unexpected, it's making me a bit uneasy. |
| s10_e04_c03_u000 | Monica | 0.35 | Monica | 0.32 | Monica | Absolutely! I did a cake for Person E's birthday last year. It was a replica of their favo… |
| s03_e21_c09_u001 | Ross | 0.24 | Monica | 0.29 | Monica | Right. Now, let's even it out. We don't want any bumps or uneven spots, right? |
| s01_e05_c07_u001 | Ross | 0.53 | Monica | 0.41 | Monica | Well, I guess she must have needed it more than I did. Or maybe it was just a mix-up. Anyw… |
| s08_e22_c07_u001 | Ross | 0.53 | Monica | 0.56 | Monica | I'm not short with you! You're just imagining things! Now let's drop this topic, shall we? |
| s04_e21_c28_u001 | Monica | 0.68 | Monica | 0.35 | Monica | Well y'know, it's a bit complicated. I'll figure something out. Maybe I can borrow a car o… |
| s05_e21_c04_u001 | Ross | 0.64 | Monica | 0.24 | Monica | That's impressive! Keep it up. |
| s02_e08_c05_u001 | Monica | 0.32 | Monica | 0.59 | Monica | Oh. Alright then. Let me know if there's anything else. |
| s05_e01_c08_u001 | Ross | 0.50 | Monica | 0.41 | Monica | Great! I'm glad you've made up your mind. Have a wonderful time and take care. |
| s02_e04_c04_u001 | Ross | 0.65 | Monica | 0.50 | Monica | Oh, absolutely! I mean, the mystery and the intrigue, it's all so alluring. You know, like… |
| s09_e04_c07_u000 | Monica | 0.82 | Monica | 0.04 | Monica | Uh-huh, I get it. But still, man sharks, you know? Something's not right there. |
| s07_e14_c09_u001 | Ross | 0.50 | Monica | 0.53 | Monica | Mmm hmm, feeling great, thanks for asking! How was your day? |
| s05_e05_c06_u001 | Ross | 0.50 | Monica | 0.44 | Monica | Oh, I see. Well, in that case, I'll just make myself at home then. (laughs nervously) |
| s02_e23_c13_u001 | Ross | 0.56 | Monica | 0.52 | Monica | Great, thank you! I really appreciate it. |
| s02_e04_c04_u001 | Ross | 0.56 | Monica | 0.44 | Monica | Exactly. I'd make him wait and want me even more. It's the ultimate power move. |
| s02_e04_c04_u001 | Ross | 0.41 | Monica | 0.20 | Monica | Absolutely, some women do. It's all about control and power in the end. They want to make … |
| s02_e16_c14_u001 | Monica | 0.48 | Monica | 0.47 | Monica | What do you mean, "it"? I'm not sure what you're asking about. |
| s02_e15_c12_u001 | Ross | 0.35 | Monica | 0.35 | Monica | Alright, well if we can't do it tonight, I'll make sure to plan something fun for another … |
| s03_e11_c11_u001 | Ross | 0.56 | Monica | 0.35 | Monica | Who's Person E? Did Person D ask me to tell him something from Person E? |
