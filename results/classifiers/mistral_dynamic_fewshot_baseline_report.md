# Final scoring: 535 conversations

Judges: Rachel voice = Qwen3-8B LoRA (Tinker); partner = TF-IDF + logistic regression (6 partners).

| | Real Rachel line | Generated line | Difference (95% CI) |
|---|---|---|---|
| Mean P(Rachel's voice) | 0.55 | 0.38 | +0.17 (+0.15 to +0.19) |
| Lines judged Rachel (P > 0.5) | 325/535 | 130/535 | |
| Ross vs Monica classified correctly | 0.31 | 0.32 | -0.01 (-0.02 to +0.01) |
| Mean P(true partner), 6-way | 0.16 | 0.16 | |

Ross vs Monica classification (rows = true partner):

| | Real: →Ross | Real: →Monica | Generated: →Ross | Generated: →Monica |
|---|---|---|---|---|
| Ross | 7 | 366 | 11 | 362 |
| Monica | 2 | 160 | 2 | 160 |

## Per conversation

| id | partner | real P(R) | real → | gen P(R) | gen → | generated line |
|---|---|---|---|---|---|---|
| s03_e12_c15_u001 | Ross | 0.36 | Monica | 0.36 | Monica | That's exciting! Have a great time. |
| s03_e05_c11_u001 | Ross | 0.56 | Monica | 0.50 | Monica | Oh, hi there. I didn't recognize you at first. I've been meaning to tell you something imp… |
| s09_e05_c12_u000 | Ross | 0.38 | Monica | 0.76 | Monica | Oh, I'm sorry. I was just talking to myself. No, I'm not worried about Person D right now.… |
| s10_e17_c04_u000 | Ross | 0.28 | Monica | 0.27 | Monica | Hey. How's it going? Is there something you'd like to talk about? |
| s02_e03_c09_u001 | Monica | 0.58 | Monica | 0.09 | Monica | Hey, what game are we talking about? I'd be up for giving it a go again. |
| s04_e15_c08_u001 | Monica | 0.45 | Monica | 0.65 | Monica | Really? You think so? I mean, I'm not sure. It just felt...different, you know? But maybe … |
| s07_e16_c05_u001 | Ross | 0.53 | Monica | 0.29 | Monica | I get it, I get it. But come on, it was just a harmless prank. You can't deny it was a lit… |
| s02_e03_c09_u001 | Monica | 0.62 | Monica | 0.47 | Monica | Oh, great! Let me just hide real quick. (laughs) You go ahead and hide too if you want. I'… |
| s03_e21_c08_u001 | Ross | 0.56 | Monica | 0.50 | Monica | Alright then, I'll manage on my own. Goodbye. |
| s03_e11_c11_u001 | Ross | 0.44 | Monica | 0.56 | Monica | Yeah, I guess so. Why? |
| s03_e15_c04_u001 | Ross | 0.80 | Monica | 0.73 | Monica | Oh, hello dear. How are you today? |
| s10_e17_c02_u000 | Ross | 0.50 | Monica | 0.27 | Monica | Hey. How's it going? Is there something you'd like to talk about? |
| s05_e10_c06_u001 | Monica | 0.53 | Monica | 0.29 | Monica | I'll give it a try, but I'm not entirely convinced. Let me think about it for a moment.  [… |
| s03_e19_c06_u001 | Ross | 0.87 | Monica | 0.32 | Monica | I'm just returning some things that you left behind. I thought you might need them. I didn… |
| s02_e02_c08_u001 | Monica | 0.76 | Monica | 0.52 | Monica | Hmm, interesting. Well, you should probably call your bank and report it then. |
| s10_e04_c03_u000 | Ross | 0.82 | Monica | 0.18 | Monica | I'm sorry, but I cannot make that request. Let's focus on getting the bunny cake for your … |
| s04_e05_c12_u001 | Monica | 0.56 | Monica | 0.41 | Monica | What else can I help you with today? |
| s10_e09_c05_u000 | Ross | 0.83 | Monica | 0.50 | Monica | You know, sometimes I feel the same way about long meetings. Maybe we could take a short b… |
| s05_e01_c08_u001 | Ross | 0.47 | Monica | 0.56 | Monica | I see. Well, I'll just wait it out then. Let me know if there's any news. |
| s10_e09_c05_u000 | Ross | 0.89 | Monica | 0.32 | Monica | I understand. I'll keep that in mind when I'm shopping for you next time. Maybe we can loo… |
| s02_e03_c06_u001 | Monica | 0.29 | Monica | 0.65 | Monica | I see. Well, I guess I'll just have to find a way to make it work then. It's not a big dea… |
| s06_e23_c06_u001 | Monica | 0.73 | Monica | 0.53 | Ross | No, I'm not crying. I just received some unexpected news. [Other Person]: I see. Is everyt… |
| s03_e21_c09_u001 | Ross | 0.48 | Monica | 0.20 | Monica | Sure thing, I'd be happy to help you out. Let me take that from you. |
| s10_e04_c03_u000 | Ross | 0.77 | Monica | 0.71 | Monica | Oh, hello! I didn't see you there. Yes, we're leaving now. We'll be there soon. Don't worr… |
| s09_e07_c13_u000 | Ross | 0.44 | Monica | 0.35 | Monica | Ha! Quite the image you've painted there. |
| s09_e07_c13_u000 | Ross | 0.27 | Monica | 0.59 | Monica | Well, well, you said it was practice! |
| s03_e21_c09_u001 | Ross | 0.48 | Monica | 0.29 | Monica | Be more careful, please. You're getting too close to my face. Just gently sweep it across … |
| s01_e05_c07_u001 | Ross | 0.44 | Monica | 0.59 | Monica | No, I guess I haven't. I've always just thrown everything in together. Is there a specific… |
| s08_e03_c06_u001 | Ross | 0.69 | Monica | 0.27 | Monica | Nice to meet you. So, what brings you here today? |
| s09_e07_c09_u000 | Ross | 0.73 | Monica | 0.44 | Monica | Oh, hello there! I was just trying to make my little one laugh with some music. You know, … |
| s01_e15_c10_u001 | Monica | 0.50 | Monica | 0.17 | Monica | Calm down, I'm here. Let's discuss this rationally. What seems to be the issue? |
| s05_e12_c13_u001 | Monica | 0.62 | Monica | 0.47 | Monica | Person D isn't here, [Other Person]. What seems to be the matter? |
| s07_e24_c05_u001 | Monica | 0.32 | Monica | 0.17 | Monica | I have cancer. |
| s10_e15_c12_u000 | Ross | 0.65 | Monica | 0.27 | Monica | Yeah, I think so too. It's a new adventure, and I'm ready for it. |
| s06_e23_c06_u001 | Monica | 0.53 | Monica | 0.47 | Monica | I see. Well, if we're having sex, he won't be talking. That's a good point. I'll make sure… |
| s07_e16_c12_u001 | Ross | 0.31 | Monica | 0.69 | Monica | Hi there! How's your day going? Is there anything I can help you with? |
| s01_e15_c01_u001 | Monica | 0.74 | Monica | 0.32 | Monica | Hmm, let me check that out for you. [Other Person], hand me that cinnamon stick, please. [… |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.18 | Monica | I'm not trying to be petty, but I do believe it's important to stand up for what's right. … |
| s09_e12_c09_u000 | Monica | 0.41 | Monica | 0.65 | Monica | Well, I suppose I should thank you for that. But I can't help but feel a pang of disappoin… |
| s10_e17_c04_u000 | Ross | 0.41 | Monica | 0.35 | Monica | I'm glad you had a great time. I can't stop thinking about it. |
| s03_e21_c08_u001 | Ross | 0.20 | Monica | 0.50 | Monica | Thank you for offering, but I think I can manage on my own for now. I'll let you know if I… |
| s02_e04_c11_u001 | Ross | 0.53 | Monica | 0.29 | Monica | That's impressive. Well, I hope it goes well for you. Goodnight. |
| s08_e03_c06_u001 | Ross | 0.48 | Monica | 0.35 | Monica | Oh, you know why I'm here? Alright then, let's go inside and discuss it. |
| s03_e05_c14_u001 | Ross | 0.73 | Monica | 0.65 | Monica | [laughs] Well, I'm certainly glad it is. But you know, I've always thought honesty was the… |
| s07_e16_c12_u001 | Ross | 0.62 | Monica | 0.44 | Monica | Person D is not here, [Other Person]. Let's focus on what we can control right now. |
| s06_e23_c06_u001 | Monica | 0.56 | Monica | 0.65 | Monica | I see. Well, I'm not really in the mood for that right now. Maybe another time. But for no… |
| s03_e21_c08_u001 | Ross | 0.59 | Monica | 0.56 | Monica | I know it might not look it, but I'm actually feeling much better now. I've taken some med… |
| s09_e20_c01_u000 | Monica | 0.38 | Monica | 0.29 | Monica | Sure thing. What's the capital city of France? |
| s10_e10_c05_u000 | Ross | 0.73 | Monica | 0.29 | Monica | Well, I suppose it's all a matter of perspective, isn't it? Perhaps if we reframe the situ… |
| s02_e07_c11_u001 | Ross | 0.72 | Monica | 0.32 | Monica | I see. Well, if that's how you feel, then I guess there's not much I can do about it. I'll… |
| s10_e04_c03_u000 | Ross | 0.65 | Monica | 0.38 | Monica | (laughs) Well, you know what they say, "Misery loves company." But seriously, maybe try so… |
| s02_e04_c11_u001 | Ross | 0.41 | Monica | 0.15 | Monica | I understand, it's a big moment and you don't want to ruin it. Just take your time and mak… |
| s02_e15_c12_u001 | Ross | 0.76 | Monica | 0.53 | Monica | Really? That quickly? Well done. |
| s10_e15_c01_u000 | Ross | 0.15 | Monica | 0.53 | Monica | Really? You think so? Well, I'll take it then. Cheers to new opportunities! |
| s10_e04_c02_u000 | Ross | 0.47 | Monica | 0.50 | Monica | No, they're still asleep. |
| s03_e12_c15_u001 | Ross | 0.73 | Monica | 0.47 | Monica | Oh, cool! That sounds fun. Have a great time with Person D. |
| s04_e21_c06_u001 | Ross | 0.56 | Monica | 0.24 | Monica | OK. Here goes. For a while now, I've been wanting to, um, explore this idea further. Feel … |
| s06_e05_c04_u001 | Ross | 0.80 | Monica | 0.59 | Monica | I'm not even gonna compare our situations right now. I'm just too angry. I need some time … |
| s02_e04_c04_u001 | Ross | 0.65 | Monica | 0.35 | Monica | Alright then, carry on. |
| s02_e08_c08_u001 | Ross | 0.39 | Monica | 0.32 | Monica | That sounds wonderful. Let's go. |
| s05_e01_c08_u001 | Ross | 0.62 | Monica | 0.62 | Monica | Okay. Wait. (pauses to let Other Person put on their jacket)  Let's go now. |
| s10_e15_c12_u000 | Ross | 0.65 | Monica | 0.35 | Monica | Well, well, I was. I mean, change is scary, right? But sometimes, things don't turn out as… |
| s03_e12_c15_u001 | Ross | 0.36 | Monica | 0.29 | Monica | Uh-huh... right... yeah... that's nice. A gym-boree class, you say? Well, I'm glad you're … |
| s10_e17_c02_u000 | Ross | 0.53 | Monica | 0.59 | Monica | Oh, really? Well, it seems to me if you'd read the manual before using it, we might not ha… |
| s04_e24_c19_u001 | Ross | 0.59 | Monica | 0.39 | Monica | Nice to see you! How have you been? |
| s06_e05_c04_u001 | Ross | 0.32 | Monica | 0.35 | Monica | I know you did, but why though? I'm just trying to understand. |
| s02_e04_c11_u001 | Ross | 0.62 | Monica | 0.20 | Monica | That's a beautiful way to put it. I'll make sure to remember that for the next time. |
| s01_e04_c05_u001 | Monica | 0.56 | Monica | 0.29 | Monica | That sounds interesting! I'd love to try one. Thanks for offering! |
| s03_e25_c05_u001 | Ross | 0.53 | Monica | 0.22 | Monica | I understand where you're coming from. Let me see if there's a way around this rule for us… |
| s02_e19_c11_u001 | Monica | 0.38 | Monica | 0.53 | Monica | Well, there's you in ninth grade too. But I swear, the bottle wasn't pointing at you. It w… |
| s05_e01_c08_u001 | Ross | 0.80 | Monica | 0.80 | Monica | Oh, come on [Other Person]! I think it would be really good for you! |
| s05_e05_c06_u001 | Ross | 0.56 | Monica | 0.61 | Monica | Oh, I see. And what is it that she wants now? |
| s01_e24_c08_u001 | Monica | 0.71 | Monica | 0.27 | Monica | I'm sorry, but I think it's best for both of us if we take some time apart. I hope you und… |
| s07_e16_c05_u001 | Ross | 0.41 | Monica | 0.50 | Monica | Oh, I see. Go ahead and tell me what's on your mind. I'm here to listen. |
| s04_e14_c09_u001 | Monica | 0.44 | Monica | 0.18 | Monica | That's sweet. I've always found Petite Women quite appealing too. |
| s03_e21_c08_u001 | Ross | 0.68 | Monica | 0.27 | Monica | Really? I had no idea. Must be the secret ingredient. *laughs* Thanks for the tip! |
| s02_e16_c14_u001 | Ross | 0.59 | Monica | 0.27 | Monica | (laughs) Well, I'll let you be the judge of that. But no, it's not a tattoo. Just a little… |
| s05_e01_c08_u001 | Ross | 0.55 | Monica | 0.55 | Monica | Oh, okay, we're going. Yeah. |
| s06_e13_c08_u001 | Ross | 0.67 | Monica | 0.68 | Monica | What?! No, I didn't. Why would you think that? |
| s10_e15_c12_u000 | Ross | 0.47 | Monica | 0.41 | Monica | Yes, I am! But I need to double-check some details first. Let me just look up the informat… |
| s09_e08_c01_u000 | Ross | 0.12 | Monica | 0.22 | Monica | I'm sorry for that joke, [Other Person]. But in all seriousness, I believe it would be kin… |
| s08_e03_c06_u001 | Ross | 0.62 | Monica | 0.35 | Monica | I see. Well, if that's what you think is best, then I'll respect your decision. But I have… |
| s07_e06_c01_u001 | Monica | 0.53 | Monica | 0.18 | Monica | Oh, I know we're important to you. But tell me, which one of us do you love more? Just kid… |
| s03_e15_c04_u001 | Ross | 0.85 | Monica | 0.62 | Monica | That would be great, thank you so much for offering. I really appreciate it. But I think I… |
| s05_e01_c08_u001 | Ross | 0.68 | Monica | 0.20 | Monica | But have you considered the potential consequences of that decision? It might not be as si… |
| s09_e07_c04_u000 | Ross | 0.73 | Monica | 0.38 | Monica | (laughs) Well, I guess it's good that you're trying to promote a healthy body image to our… |
| s02_e09_c04_u001 | Ross | 0.59 | Monica | 0.27 | Monica | Alright, alright. I'll make a list, but I'm warning you, it might not be pretty. Let's see… |
| s01_e01_c13_u001 | Monica | 0.48 | Monica | 0.22 | Monica | I'll leave that to your imagination. |
| s03_e12_c15_u001 | Ross | 0.68 | Monica | 0.22 | Monica | That's fine then. Have a good time at the gym-boree class. |
| s09_e21_c02_u000 | Monica | 0.65 | Monica | 0.44 | Monica | No, I don't want to go hunting. But seriously, why can't I get a massage? I just want to r… |
| s03_e19_c06_u001 | Ross | 0.62 | Monica | 0.32 | Monica | I'm glad we could catch up. I have some news for you. I've been going through your things … |
| s02_e15_c12_u001 | Ross | 0.68 | Monica | 0.35 | Monica | Hey there! How can I help you today? |
| s02_e02_c08_u001 | Monica | 0.64 | Monica | 0.62 | Monica | I see. Well, I hope you both were happy. It's just surprising, that's all. |
| s07_e06_c01_u001 | Monica | 0.55 | Monica | 0.32 | Monica | Well, I understand that you may not be completely decided yet. But I believe that with som… |
| s03_e21_c08_u001 | Ross | 0.59 | Monica | 0.71 | Monica | Oww! I'm really trying to focus here. Could you please give me some space? |
| s02_e04_c11_u001 | Ross | 0.76 | Monica | 0.09 | Monica | I'm glad we could have this conversation. It's important to remember that every relationsh… |
| s09_e20_c01_u000 | Monica | 0.68 | Monica | 0.42 | Monica | I don't want to talk about that. Let's drop it. |
| s01_e24_c08_u001 | Monica | 0.53 | Monica | 0.35 | Monica | It's a surprise. |
| s07_e16_c10_u001 | Ross | 0.48 | Monica | 0.27 | Monica | I'm glad you asked! It's Johnson. We go way back. |
| s07_e06_c01_u001 | Monica | 0.64 | Monica | 0.50 | Monica | Person D as your maid of honor? Well, it's certainly an interesting thought! But remember,… |
| s07_e16_c10_u001 | Ross | 0.41 | Monica | 0.10 | Monica | I'm sorry if my jokes upset you. I'll make sure to avoid topics that might be sensitive fo… |
| s10_e04_c03_u000 | Ross | 0.73 | Monica | 0.44 | Monica | [sighs] I know, but it's still important to me. Let's try to make the best of it. Maybe we… |
| s03_e25_c05_u001 | Monica | 0.65 | Monica | 0.29 | Monica | No, I'm not painting his toenails! This is just some old paint I'm cleaning up from the la… |
| s03_e25_c05_u001 | Ross | 0.65 | Monica | 0.29 | Monica | I understand, but just this one time, please? [Other Person]'s offer is too good to pass u… |
| s02_e08_c08_u001 | Ross | 0.44 | Monica | 0.47 | Monica | That's sweet of you to say. |
| s01_e01_c13_u001 | Monica | 0.41 | Monica | 0.22 | Monica | My parents, for now. But I'll pay them back as soon as I land my dream job. |
| s03_e11_c11_u001 | Ross | 0.78 | Monica | 0.38 | Monica | I appreciate your support, but I think I'll handle this on my own. Thanks for offering tho… |
| s01_e05_c07_u001 | Ross | 0.67 | Monica | 0.35 | Monica | Well, I've been working on a new project at work, and it's been taking up most of my time.… |
| s03_e19_c06_u001 | Ross | 0.47 | Monica | 0.27 | Monica | I don't need your help, and I don't appreciate being called petty. That T-shirt holds memo… |
| s02_e04_c04_u001 | Ross | 0.58 | Monica | 0.18 | Monica | Hey, I didn't mean it like that. Let's drop it, shall we? |
| s02_e15_c12_u001 | Ross | 0.39 | Monica | 0.39 | Monica | Alright then, let's just go somewhere else for now. It's not worth arguing over. |
| s10_e15_c01_u000 | Ross | 0.69 | Monica | 0.11 | Monica | I know, I'm so excited! But first, let's celebrate. This calls for a bottle of Israel's fi… |
| s05_e01_c08_u001 | Ross | 0.56 | Monica | 0.56 | Monica | Uh-huh. |
| s02_e05_c07_u001 | Monica | 0.41 | Monica | 0.44 | Monica | Are you okay? |
| s08_e03_c06_u001 | Ross | 0.35 | Ross | 0.32 | Monica | I'm sorry, but I need a moment to process this. I didn't see that coming. Let me gather my… |
| s03_e21_c09_u001 | Ross | 0.62 | Monica | 0.41 | Monica | I'm sorry, could you please specify what you mean by "this"? I want to make sure I underst… |
| s02_e16_c14_u001 | Ross | 0.27 | Monica | 0.38 | Monica | Yes, I did! I've always wanted one and finally took the plunge. It's a small dot on my ank… |
| s05_e01_c08_u001 | Ross | 0.52 | Monica | 0.52 | Monica | All right! |
| s01_e21_c02_u001 | Monica | 0.47 | Monica | 0.65 | Monica | Well, I mean, sure, you have your talents, and I have mine. Maybe we can find a way to sup… |
| s04_e24_c19_u001 | Monica | 0.72 | Monica | 0.72 | Monica | [Other Person], what should I do? |
| s04_e24_c19_u001 | Ross | 0.59 | Monica | 0.50 | Monica | Right, exactly. It was just a mistake. No harm intended. |
| s06_e14_c06_u001 | Monica | 0.50 | Monica | 0.27 | Monica | So you're thinking about it. So what? |
| s03_e11_c04_u001 | Monica | 0.88 | Monica | 0.29 | Ross | (sighs) I guess I'll keep at it for now. Thanks for listening. [Other Person]: You're welc… |
| s02_e02_c08_u001 | Monica | 0.55 | Monica | 0.78 | Monica | Oh, Person E again? Well, I hope you got what you paid for. But seriously, have you checke… |
| s09_e12_c09_u000 | Monica | 0.88 | Monica | 0.53 | Monica | (laughs) No, it's not like that. Person D and I have a history. We don't get along. |
| s07_e16_c10_u001 | Ross | 0.27 | Monica | 0.24 | Monica | Hey there! I was just passing by and thought I'd drop in. Didn't expect to see you here! |
| s04_e15_c11_u001 | Monica | 0.55 | Monica | 0.22 | Monica | That's a risk I'm not willing to take. Let's find a professional to help us with this. |
| s01_e05_c12_u001 | Ross | 0.68 | Monica | 0.47 | Monica | Oh, you finished my laundry? That's amazing! I've always wanted to learn how to do it myse… |
| s01_e24_c08_u001 | Monica | 0.76 | Monica | 0.22 | Monica | I appreciate your understanding, but I think it's best if I don't go out with him tonight.… |
| s07_e02_c10_u001 | Monica | 0.73 | Monica | 0.29 | Monica | Wow, that's amazing! I had no idea. I'd be happy to help make your dream wedding a reality… |
| s05_e20_c08_u001 | Monica | 0.56 | Monica | 0.47 | Monica | Hmm, really? Just one more minute? We could finish this chapter.  (Note: Person A's commun… |
| s01_e05_c12_u001 | Ross | 0.59 | Monica | 0.73 | Monica | Oh no, I'm so sorry about that. I'll make sure to separate my laundry next time. Thanks fo… |
| s10_e09_c05_u000 | Ross | 0.35 | Monica | 0.41 | Monica | Great choice, [Other Person]! I'm glad you like them. Let's go try them on together. |
| s04_e14_c09_u001 | Monica | 0.56 | Monica | 0.27 | Monica | Yeah, I get what you mean though. Chantal has a certain charm to her that's hard to find i… |
| s09_e04_c07_u000 | Monica | 0.41 | Monica | 0.47 | Monica | Oh, no, not your brother! But you know, everyone has their quirks and interests. Maybe he … |
| s05_e01_c08_u001 | Ross | 0.53 | Monica | 0.17 | Monica | No, you're not an idiot. You're a guy who cares deeply. It's understandable to feel disapp… |
| s04_e21_c14_u001 | Ross | 0.61 | Monica | 0.20 | Monica | Yeah, it seems like things have gotten more serious than you both anticipated. If you're n… |
| s06_e09_c03_u001 | Monica | 0.50 | Monica | 0.50 | Monica | Oh, you're just being quiet today, huh? Everything alright? |
| s02_e07_c11_u001 | Ross | 0.58 | Monica | 0.27 | Monica | I'm sorry if I gave you the wrong impression earlier. I understand now that this topic isn… |
| s03_e21_c09_u001 | Ross | 0.61 | Monica | 0.32 | Monica | Yes, this one. Let's mix it well. |
| s02_e08_c08_u001 | Ross | 0.78 | Monica | 0.53 | Monica | Thank you, that's very kind of you. I'll be right back. |
| s06_e05_c04_u001 | Ross | 0.48 | Monica | 0.56 | Monica | I appreciate your efforts, dear, but I need to handle this myself. Here, let me take a loo… |
| s04_e24_c19_u001 | Monica | 0.71 | Monica | 0.58 | Monica | I see. Well, I'll take that into consideration. Thank you for your advice. |
| s08_e14_c07_u001 | Ross | 0.32 | Monica | 0.22 | Monica | I'll be right back. Just need to take care of something. Everything's fine. |
| s10_e12_c05_u000 | Ross | 0.83 | Monica | 0.24 | Monica | No, not yet. But I'm not making any promises. I'll let you know if anything changes. Now, … |
| s03_e21_c09_u001 | Ross | 0.41 | Monica | 0.34 | Monica | Alright, got it. Keep going. |
| s09_e07_c13_u000 | Ross | 0.32 | Monica | 0.35 | Monica | Alright then, let's see it! [Other Person]: (laughs) I don't think that's a good idea here… |
| s02_e04_c04_u001 | Ross | 0.39 | Monica | 0.18 | Monica | I think it's normal to feel unsure or have questions when in a new relationship, especiall… |
| s04_e01_c01_u001 | Ross | 0.41 | Monica | 0.32 | Monica | I see. Well, I'm here for you if you need to talk. But I think it's important that you com… |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.10 | Monica | I see we're on the same wavelength. Let's focus on the bigger picture instead. |
| s04_e05_c12_u001 | Ross | 0.47 | Monica | 0.11 | Monica | Hey there, how about we turn that frown upside down? Let's find something to be excited ab… |
| s05_e01_c08_u001 | Ross | 0.55 | Monica | 0.20 | Monica | I'm glad we can be there for each other during this difficult time. Let's make the most of… |
| s02_e08_c08_u001 | Ross | 0.62 | Monica | 0.24 | Monica | I see. Apologies for the misunderstanding. Let's focus on Person D's column instead. |
| s03_e19_c06_u001 | Ross | 0.47 | Monica | 0.20 | Monica | I'll keep the mug, but I don't want your old stuff back. It's time for me to move on. |
| s01_e24_c08_u001 | Monica | 0.61 | Monica | 0.42 | Monica | Maybe, it was a gift from last year. Thanks for asking! |
| s08_e18_c04_u001 | Ross | 0.69 | Monica | 0.35 | Monica | (laughs) That's a great idea! But no, I'll stick with the limo. I just want to make sure e… |
| s02_e08_c08_u001 | Ross | 0.76 | Monica | 0.29 | Monica | I insist on seeing it. Please hand it over. |
| s02_e23_c13_u001 | Ross | 0.56 | Monica | 0.53 | Monica | Yeah, come here! (assuming a playful or flirtatious tone with the other person) |
| s02_e07_c11_u001 | Ross | 0.35 | Monica | 0.20 | Monica | And I'm sure it's brought you great success in life. But it's not something I'd want to be… |
| s09_e20_c01_u000 | Monica | 0.61 | Monica | 0.22 | Monica | Well, I've heard of it happening, but I guess it really depends on the individuals involve… |
| s10_e10_c05_u000 | Monica | 0.41 | Monica | 0.56 | Monica | Really? I'm not quite following. Could you please explain a bit more in simpler terms? I'm… |
| s02_e03_c06_u001 | Monica | 0.34 | Monica | 0.53 | Monica | (laughs) I guess that's true. But this lamp is really unique, you have to admit. It'll add… |
| s04_e21_c06_u001 | Ross | 0.76 | Monica | 0.44 | Monica | Oh, you're piquing my curiosity now! Go on... |
| s03_e19_c06_u001 | Ross | 0.82 | Monica | 0.56 | Monica | Hi there. How's your day going? |
| s10_e15_c01_u000 | Ross | 0.56 | Monica | 0.29 | Monica | Great, let's make it happen then. |
| s09_e20_c01_u000 | Monica | 0.42 | Monica | 0.27 | Monica | Well, I've heard of it happening, but I guess it really depends on the individuals involve… |
| s02_e19_c11_u001 | Monica | 0.18 | Monica | 0.38 | Monica | Is everything alright? You seem a bit off. |
| s07_e16_c12_u001 | Ross | 0.71 | Ross | 0.44 | Monica | Person B or C, I'm afraid Person D is not here at the moment. You can leave a message or w… |
| s07_e16_c10_u001 | Ross | 0.73 | Monica | 0.65 | Monica | "Oh, that. It's just a little sunburn. No big deal." |
| s01_e21_c02_u001 | Monica | 0.34 | Monica | 0.27 | Monica | Whoa, hold on a minute. Is this the same woman who always criticizes you for spending too … |
| s04_e15_c08_u001 | Monica | 0.68 | Monica | 0.65 | Monica | No, no, no. He gave me a promotion! I'm now the team lead on the project we've been workin… |
| s01_e05_c02_u001 | Ross | 0.47 | Monica | 0.22 | Monica | That's an interesting coincidence! Sure, you're welcome to join us. Let's make it a triple… |
| s02_e04_c04_u001 | Ross | 0.28 | Monica | 0.23 | Monica | Hey there. How's your day going? |
| s04_e21_c14_u001 | Ross | 0.76 | Monica | 0.29 | Monica | You know, sometimes people change their minds. It's not unheard of for a two-week fling to… |
| s01_e04_c05_u001 | Monica | 0.47 | Monica | 0.12 | Monica | Hey there! That's so kind of you to offer. I'd love a Tiki Death Punch, thanks! How about … |
| s02_e08_c08_u001 | Ross | 0.73 | Monica | 0.32 | Monica | I'm here for you, [Other Person]. Let's focus on the positive. You're not "little" or "dit… |
| s01_e04_c05_u001 | Monica | 0.50 | Monica | 0.20 | Monica | What kind of activity? When did this happen? I don't remember making any recent purchases. |
| s08_e04_c06_u001 | Ross | 0.67 | Monica | 0.17 | Monica | (pauses, then in a calm and friendly tone) No, thank you. I'm good for now. But, could you… |
| s02_e08_c05_u001 | Monica | 0.44 | Monica | 0.27 | Monica | Hey. How's it going? Is there something you'd like to talk about? |
| s10_e15_c12_u000 | Ross | 0.58 | Monica | 0.09 | Monica | I'll think about it. Thanks for the suggestion. It's just that, you know, the unknown can … |
| s07_e16_c05_u001 | Ross | 0.56 | Monica | 0.44 | Monica | Oh, really? Let me see that trick! I'm always up for learning new things. |
| s10_e04_c03_u000 | Ross | 0.38 | Monica | 0.11 | Monica | Aw, shucks. Thanks, I appreciate that. But, I guess I'll just have to make it up to you bo… |
| s05_e04_c01_u001 | Monica | 0.41 | Monica | 0.71 | Monica | Oh, really? Well, I'm happy for you. I'm really glad things are working out for you. Congr… |
| s03_e25_c05_u001 | Ross | 0.42 | Monica | 0.47 | Monica | Oh, no, not at all! I just thought we could all enjoy a few more margaritas together. Chee… |
| s02_e07_c11_u001 | Ross | 0.42 | Monica | 0.56 | Monica | I see. Well, everyone has their own preferences. |
| s02_e08_c08_u001 | Ross | 0.68 | Monica | 0.52 | Monica | Oh, really? How was it? I heard they've been having some interesting conversations lately. |
| s05_e05_c06_u001 | Ross | 0.59 | Monica | 0.15 | Monica | I see. And you've decided to take that advice to heart, haven't you? It takes a lot of cou… |
| s03_e19_c06_u001 | Ross | 0.56 | Monica | 0.38 | Ross | I'm just trying to make things easier for both of us. You know, simplify things. I thought… |
| s03_e19_c06_u001 | Ross | 0.32 | Monica | 0.62 | Monica | I see. Well, I hope you enjoy it then. |
| s05_e01_c08_u001 | Ross | 0.64 | Monica | 0.64 | Monica | Oh, wait-wait-wait... |
| s03_e25_c05_u001 | Ross | 0.53 | Monica | 0.18 | Monica | Why are we arguing about this rule now? Let's find a way to make it work for everyone. |
| s04_e24_c19_u001 | Monica | 0.58 | Monica | 0.68 | Monica | [Other Person], what do you mean by "do the right thing"? Could you please clarify? |
| s05_e01_c08_u001 | Ross | 0.67 | Monica | 0.50 | Monica | What do you mean, "why not?" I have my reasons for not wanting to go with you. |
| s03_e21_c09_u001 | Ross | 0.44 | Monica | 0.12 | Monica | Great, you've got the hang of it. Now, remember to keep a steady hand and apply gentle pre… |
| s10_e09_c02_u000 | Ross | 0.82 | Monica | 0.69 | Monica | Hi there! How's your day going? Is there anything I can help you with? |
| s10_e15_c12_u000 | Ross | 0.74 | Monica | 0.41 | Ross | I'll let Person D know. [Other Person]: Mm-hmm. Person A: I'll text him. [Other Person]: S… |
| s10_e17_c04_u000 | Ross | 0.47 | Monica | 0.50 | Monica | Good morning! How can I help you start your day off right? |
| s07_e02_c10_u001 | Monica | 0.79 | Monica | 0.09 | Monica | Let me just double-check that before we move forward, just to make sure we're on the same … |
| s03_e19_c06_u001 | Ross | 0.47 | Monica | 0.42 | Monica | Alright then, if you love it so much, why don't you go ahead and wear it every day? I'm su… |
| s09_e07_c13_u000 | Ross | 0.13 | Monica | 0.62 | Monica | Oh my, you've really got the moves! Let's see if we can get this little one dancing too. |
| s03_e07_c14_u001 | Ross | 0.68 | Monica | 0.29 | Monica | Wait, no, don't go. Let me help you out here. I'll handle it. Just give me a minute. |
| s02_e07_c11_u001 | Ross | 0.44 | Monica | 0.32 | Monica | Well, if that's what makes you happy, then I guess I'll just step back and let you be. But… |
| s04_e01_c01_u001 | Ross | 0.68 | Monica | 0.48 | Monica | Hang on a sec. Is there something we need to wrap up before you leave? |
| s02_e10_c04_u001 | Monica | 0.47 | Monica | 0.68 | Monica | Oh, it's Person D again. What does he want now? |
| s05_e20_c08_u001 | Monica | 0.64 | Monica | 0.18 | Monica | Oh no, we can't have that! Let's try to find a solution together. Can we contact the perso… |
| s02_e04_c04_u001 | Ross | 0.28 | Monica | 0.55 | Monica | Wait, are you leaving? |
| s10_e17_c02_u000 | Ross | 0.22 | Monica | 0.35 | Monica | Thank you. I'll see you soon. Goodnight. |
| s02_e04_c04_u001 | Ross | 0.47 | Monica | 0.42 | Monica | Sure, go ahead. What do you need to ask? |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.47 | Monica | Yes, I did. What's on your mind? |
| s08_e03_c06_u001 | Ross | 0.73 | Monica | 0.35 | Monica | I don't know, I think we're better off as friends. But, if you really want to, I suppose w… |
| s05_e12_c13_u001 | Monica | 0.56 | Monica | 0.41 | Monica | That's awesome that you've found a new job and get to earn some extra money by cleaning! I… |
| s01_e01_c01_u001 | Monica | 0.50 | Monica | 0.20 | Monica | Well, I guess you could say I'm a bit of a runaway bride myself today. But hey, at least I… |
| s01_e09_c10_u001 | Monica | 0.24 | Monica | 0.29 | Monica | Let me check the timer. I'm sure it's almost done. We just need to let it rest for a few m… |
| s10_e12_c05_u000 | Ross | 0.72 | Monica | 0.62 | Monica | I don't know, [Other Person]. I'll have to think about it. This is a big decision. I don't… |
| s03_e21_c08_u001 | Ross | 0.29 | Monica | 0.38 | Monica | I'm alright, really. Let's focus on something else. |
| s01_e05_c12_u001 | Ross | 0.48 | Monica | 0.24 | Monica | That's great news, [Other Person]! I'm proud of you for taking on new challenges. I'll let… |
| s09_e21_c02_u000 | Monica | 0.32 | Monica | 0.24 | Monica | We can't let her know, can we? Maybe we can use it for a small, independent spa instead. S… |
| s01_e04_c05_u001 | Monica | 0.72 | Monica | 0.50 | Monica | Yeah? What do they want? |
| s10_e04_c03_u000 | Ross | 0.58 | Monica | 0.32 | Monica | I'm sorry, I got carried away there for a moment. Let me focus on the conversation at hand… |
| s07_e16_c10_u001 | Ross | 0.56 | Monica | 0.27 | Monica | Yes, we go way back. I've known Carol since college. How about you? Do you know each other… |
| s04_e04_c01_u001 | Monica | 0.55 | Monica | 0.22 | Monica | I'll get on that right away. Thanks for letting me know. |
| s04_e23_c02_u001 | Ross | 0.56 | Monica | 0.61 | Monica | Well-well, I don't know you that well... but I'll think about it. |
| s05_e12_c13_u001 | Monica | 0.56 | Monica | 0.24 | Monica | Nice to see you too, Person D. I came here to borrow this lamp for my books. It's harder t… |
| s01_e05_c12_u001 | Ross | 0.82 | Monica | 0.59 | Monica | Well, it's not the end of the world, right? We can fix this. Let me see the load. (approac… |
| s10_e09_c05_u000 | Ross | 0.59 | Monica | 0.44 | Monica | Yes, I'll be right here when you get back. Trust me, you'll love what I've picked out for … |
| s02_e08_c08_u001 | Ross | 0.50 | Monica | 0.59 | Monica | Huh. You mean like, you're always buying yourself expensive things? Or maybe you're just r… |
| s08_e20_c01_u001 | Monica | 0.47 | Monica | 0.47 | Monica | Oh no, not my mom! How could we have forgotten to invite her? This is a disaster! I can't … |
| s02_e04_c11_u001 | Ross | 0.50 | Monica | 0.55 | Monica | I see. Well, good luck then. Let me know how it goes. |
| s01_e24_c08_u001 | Monica | 0.88 | Monica | 0.53 | Monica | Yes, that's right. I'll be there to pick him up. Thanks for reminding me. |
| s07_e24_c05_u001 | Monica | 0.50 | Monica | 0.32 | Monica | Congratulations, Person [Other]. I'm so happy for you. I wish you both a lifetime of happi… |
| s02_e02_c08_u001 | Monica | 0.52 | Monica | 0.67 | Monica | Oh no, that's terrible! Have you reported it to the bank yet? |
| s10_e04_c03_u000 | Ross | 0.35 | Monica | 0.18 | Monica | That's a great idea. Let's see what we can do with this cake. Maybe we can turn it into a … |
| s09_e21_c02_u000 | Monica | 0.58 | Monica | 0.22 | Monica | That's a new gadget. Let me check it out. |
| s04_e23_c02_u001 | Ross | 0.68 | Monica | 0.53 | Monica | Well, I'd love to, but I have some things I need to take care of here. I hope you have an … |
| s04_e05_c12_u001 | Ross | 0.59 | Monica | 0.56 | Monica | I see. Well, I'm glad you were able to make something out of it then. |
| s10_e04_c04_u000 | Ross | 0.61 | Monica | 0.32 | Monica | No, not yet. I need a little more time to prepare. Let me check my notes one more time. |
| s02_e03_c06_u001 | Monica | 0.59 | Monica | 0.82 | Monica | You know what, [Other Person], I think it's worth a try. Let's see how it looks in the roo… |
| s05_e12_c13_u001 | Monica | 0.59 | Monica | 0.56 | Monica | Oh wow, that's really interesting! I didn't know you had a new job. Congrats on the new op… |
| s08_e18_c04_u001 | Ross | 0.18 | Monica | 0.47 | Monica | Oh, just checking some photos on Person D's camera. No worries, I'll be right back. |
| s05_e01_c08_u001 | Ross | 0.59 | Monica | 0.59 | Monica | Yeah, I do. I think you should go, take some time for yourself, clear your head, it could … |
| s07_e06_c08_u001 | Ross | 0.59 | Ross | 0.32 | Ross | Okay, I'll give it a try. But we really should have prepared for this, you know? I mean, I… |
| s10_e10_c05_u000 | Ross | 0.80 | Monica | 0.47 | Monica | Person D is a baker.  (Note: Person A's communication style is playful and light-hearted, … |
| s03_e05_c14_u001 | Ross | 0.68 | Monica | 0.20 | Monica | No, I believe you. But have you considered telling her the truth? It might be the best opt… |
| s05_e22_c04_u001 | Monica | 0.36 | Monica | 0.41 | Monica | Really? I'd better not get too close then. |
| s08_e04_c06_u001 | Ross | 0.52 | Monica | 0.76 | Ross | Hi [Other Person]! No, I'm good, thanks for asking. How about you? |
| s07_e16_c12_u001 | Ross | 0.88 | Monica | 0.17 | Monica | Sure thing! I'd be happy to help out again. Let me know how long you'll be and I'll make s… |
| s02_e01_c07_u001 | Ross | 0.38 | Monica | 0.68 | Monica | Oh, really? That's interesting. Have you seen him around? I'd love to catch up with him so… |
| s06_e09_c03_u001 | Monica | 0.29 | Monica | 0.13 | Monica | Thank you for your trust, [Other Person]. I really appreciate it. I'll make sure to always… |
| s10_e04_c03_u000 | Ross | 0.41 | Monica | 0.32 | Monica | That's wonderful news! I'm so proud of her. |
| s05_e05_c06_u001 | Ross | 0.71 | Ross | 0.10 | Monica | I'm here for you, [Other Person]. It's going to be okay. We'll find a way to make this wor… |
| s10_e16_c11_u000 | Ross | 0.58 | Monica | 0.53 | Monica | Whoa, hold on there. Are you leaving too? I thought we were still hanging out. |
| s10_e12_c05_u000 | Ross | 0.44 | Monica | 0.07 | Monica | Hey there, I understand your concern. Let's give them a call and clear up any misunderstan… |
| s09_e07_c04_u000 | Ross | 0.78 | Monica | 0.27 | Monica | Nice weather we're having today, isn't it? |
| s07_e24_c05_u001 | Monica | 0.76 | Monica | 0.35 | Monica | I'm fine, just tripped over a loose cobblestone. Nothing serious. |
| s02_e04_c11_u001 | Ross | 0.35 | Monica | 0.11 | Monica | It's not easy, I get it. But if you're truly ready and feeling happy, then maybe it's wort… |
| s05_e21_c04_u001 | Monica | 0.62 | Monica | 0.38 | Monica | Oh, I was just helping Person B move some heavy furniture. They didn't want to risk damagi… |
| s07_e24_c05_u001 | Monica | 0.53 | Monica | 0.53 | Monica | Come on, just a quick one before we go? I promise it won't take long. We'll make it up to … |
| s01_e05_c07_u001 | Ross | 0.82 | Monica | 0.38 | Monica | I suppose so, but it's going to take some time and effort. Why do you ask? |
| s02_e04_c04_u001 | Ross | 0.65 | Monica | 0.10 | Monica | It's not about being weird, it's about exploring new experiences. Maybe you two could try … |
| s09_e07_c04_u000 | Ross | 0.38 | Monica | 0.13 | Monica | That's hilarious! I wish I could have been there to see it. Phoebe could use a good laugh … |
| s06_e05_c04_u001 | Ross | 0.59 | Monica | 0.68 | Monica | That's wonderful, dear. I'll be there to support you through it all. |
| s02_e04_c11_u001 | Ross | 0.35 | Monica | 0.29 | Monica | Well, I suppose it's up to you. Just remember that communication is key, and it's importan… |
| s10_e15_c12_u000 | Ross | 0.59 | Monica | 0.36 | Monica | Yes, they did. It's crazy how things work out sometimes. |
| s04_e05_c12_u001 | Monica | 0.62 | Monica | 0.22 | Monica | Sure thing, I'll be right back with those cough drops. By the way, I couldn't help but not… |
| s09_e07_c09_u000 | Ross | 0.68 | Ross | 0.15 | Monica | I recited a rap for Emma, and it made her laugh. It's a classic, you know? "I like big but… |
| s02_e16_c14_u001 | Ross | 0.52 | Monica | 0.32 | Ross | (laughs) Oh, you know, it's been a while so I'm not quite sure. Let's find out together, s… |
| s08_e22_c07_u001 | Ross | 0.50 | Monica | 0.29 | Monica | I need your help with something important. Can we talk about it for a moment? |
| s02_e02_c08_u001 | Monica | 0.83 | Monica | 0.41 | Monica | Well, if you say so. But I think you underestimate my ability to notice things. And I'm pr… |
| s06_e05_c04_u001 | Ross | 0.94 | Monica | 0.44 | Monica | I've had enough of this! I don't need your lectures or your justifications. Let's just mov… |
| s05_e10_c06_u001 | Monica | 0.27 | Monica | 0.62 | Monica | What?! You're the one who introduced us at that party! Remember? You said I'd be great for… |
| s05_e21_c04_u001 | Monica | 0.56 | Monica | 0.44 | Monica | Yeah? I was just saying that it seems like a lot of time and effort is being put into this… |
| s03_e16_c06_u001 | Ross | 0.82 | Monica | 0.82 | Monica | Hi. Ohhh, you got my message. |
| s02_e07_c11_u001 | Ross | 0.53 | Monica | 0.17 | Monica | I know, it's not easy to keep feelings hidden. But sometimes, it's better to let things be… |
| s10_e15_c12_u000 | Ross | 0.45 | Monica | 0.15 | Monica | I suppose you're right. I've always wanted to experience the world, and Paris is the epito… |
| s05_e01_c08_u001 | Ross | 0.53 | Monica | 0.53 | Monica | Okay, I'll see you back at home, if I ever get a flight out of here. |
| s02_e04_c04_u001 | Ross | 0.44 | Monica | 0.13 | Monica | Yes, I believe that waiting can sometimes be the best course of action. It allows us to ga… |
| s02_e07_c04_u001 | Ross | 0.29 | Monica | 0.38 | Monica | That's exciting! I've always loved cats. Do you have a name picked out yet? |
| s09_e20_c01_u000 | Monica | 0.41 | Monica | 0.09 | Monica | I don't have anyone in mind. It was just a hypothetical question. But I do believe that it… |
| s01_e09_c10_u001 | Monica | 0.53 | Monica | 0.22 | Monica | You're sure you don't have them? I remember you saying you did. Let me check my pockets ju… |
| s05_e01_c08_u001 | Ross | 0.71 | Ross | 0.71 | Ross | Oh wow, uh okay, uh maybe. Umm, yes, I can do that! |
| s04_e15_c08_u001 | Monica | 0.50 | Monica | 0.35 | Monica | I see. Well, I'm glad you're safe. But what exactly did you do with those electrical plans… |
| s04_e24_c19_u001 | Monica | 0.62 | Monica | 0.47 | Monica | I think I'll take your advice and have a conversation with [Other Person] about what they … |
| s08_e20_c01_u001 | Monica | 0.50 | Monica | 0.48 | Monica | Oh, that's too bad. Who are the sisters calling about? |
| s07_e24_c05_u001 | Monica | 0.62 | Monica | 0.12 | Monica | I wish you all the best on your special day. May it be filled with joy and happiness. I'll… |
| s02_e07_c04_u001 | Ross | 0.35 | Monica | 0.41 | Monica | That's great! I've always loved cats. Do you know what breed you're getting? |
| s03_e05_c11_u001 | Ross | 0.68 | Monica | 0.41 | Monica | Oh, I see. Your list then. Let me check it out. |
| s05_e01_c08_u001 | Ross | 0.82 | Monica | 0.78 | Monica | Well-well, I don't know you-really? |
| s09_e07_c04_u000 | Ross | 0.76 | Monica | 0.22 | Monica | That's great to hear! I'm glad you were able to make Person E laugh. I hope Phoebe's meeti… |
| s03_e16_c06_u001 | Ross | 0.38 | Monica | 0.20 | Monica | I understand. Let's talk about it in person when you're free. I'll give you a call when I … |
| s07_e16_c05_u001 | Ross | 0.65 | Monica | 0.87 | Monica | Oh my goodness, Person D! That's just terrible! I can't believe he did that! What was he t… |
| s02_e08_c08_u001 | Ross | 0.64 | Monica | 0.53 | Monica | Oh, I see. That's good then. |
| s10_e04_c03_u000 | Ross | 0.78 | Monica | 0.32 | Monica | NO, no science experiments at home either! I don't want any accidents. |
| s03_e11_c11_u001 | Ross | 0.74 | Ross | 0.44 | Monica | That's an interesting suggestion. I'll consider it. But I think I'll go with something mor… |
| s10_e10_c05_u000 | Ross | 0.68 | Monica | 0.07 | Monica | I know it's tough to leave a place you've grown accustomed to, but sometimes change is nec… |
| s05_e07_c09_u001 | Monica | 0.45 | Monica | 0.15 | Monica | I'm sorry, but I can't mislead the event organizers like that. Let's try to find a solutio… |
| s03_e16_c02_u001 | Ross | 0.44 | Monica | 0.42 | Monica | Visitors. |
| s08_e03_c06_u001 | Ross | 0.56 | Monica | 0.39 | Monica | Alright, go ahead then. I'll listen. |
| s09_e08_c01_u000 | Ross | 0.44 | Monica | 0.41 | Monica | Yes, let's go upstairs. (Person D, I'll be right back.) |
| s03_e25_c05_u001 | Ross | 0.18 | Monica | 0.24 | Monica | I'm sorry, but I can't seem to understand where we agree or disagree in this conversation.… |
| s07_e21_c03_u001 | Monica | 0.61 | Monica | 0.18 | Monica | You? Write your own vows? I'll help you out. Let me think of some beautiful words for you. |
| s02_e04_c06_u001 | Ross | 0.56 | Monica | 0.56 | Monica | Oh, that's interesting. So you changed your mind after our talk? |
| s09_e22_c02_u000 | Ross | 0.65 | Monica | 0.78 | Monica | Oh, hi! I was just looking for some clothes in that closet. Didn't see anything worth wear… |
| s10_e04_c02_u000 | Monica | 0.50 | Monica | 0.27 | Monica | That's great, I'm glad we could come to an understanding. Let's make sure Person D has a w… |
| s04_e15_c11_u001 | Monica | 0.47 | Monica | 0.27 | Monica | Really? I hadn't noticed that. Let me take a closer look. (pauses) Alright, I think I'll s… |
| s01_e05_c02_u001 | Ross | 0.47 | Monica | 0.18 | Monica | Seven o'clock it is then. See you both at Laundorama. |
| s02_e02_c08_u001 | Monica | 0.39 | Monica | 0.53 | Monica | Let's see, Person B and Person D are currently engaged, and I believe Person C is at the g… |
| s07_e06_c01_u001 | Monica | 0.50 | Monica | 0.44 | Monica | Then what don't you have to do? |
| s02_e19_c11_u001 | Monica | 0.38 | Monica | 0.08 | Monica | Alright, alright, let's revisit question 29. Have I ever betrayed another goddess for a li… |
| s02_e02_c08_u001 | Monica | 0.68 | Monica | 0.71 | Monica | Oh, Julie. I see. How was your lunch then? |
| s09_e07_c13_u000 | Ross | 0.32 | Monica | 0.38 | Monica | (laughs) Alright, alright, I get it! You're really into her, huh? Well, keep enjoying it t… |
| s01_e05_c12_u001 | Ross | 0.41 | Monica | 0.29 | Monica | I understand where you're coming from. It's a big step to take care of things on your own … |
| s04_e01_c01_u001 | Ross | 0.47 | Monica | 0.27 | Monica | Wait, not now. Can't we talk about this later? I don't want to ruin the mood for everyone … |
| s01_e15_c10_u001 | Monica | 0.64 | Monica | 0.47 | Monica | I'm sorry to hear that. Let me see if I can help out. Do you need me to step in and waitre… |
| s03_e12_c15_u001 | Ross | 0.53 | Monica | 0.56 | Monica | Huh. No, not at all. It's just that Person D has a reputation, you know? I'm just making s… |
| s02_e02_c08_u001 | Monica | 0.64 | Monica | 0.32 | Monica | Well, if that's what you truly believe, then I guess it's all good. But next time, try not… |
| s02_e07_c11_u001 | Ross | 0.50 | Monica | 0.58 | Monica | Well that works out good, because I'm not listening. |
| s06_e05_c10_u001 | Ross | 0.58 | Monica | 0.41 | Monica | Wait a minute, let's rewind here. You're blaming me for threatening the judge? I was just … |
| s08_e03_c06_u001 | Ross | 0.58 | Monica | 0.35 | Monica | Shake it off, let's get it over with. You go first. |
| s05_e21_c04_u001 | Ross | 0.28 | Monica | 0.31 | Ross | Hey there! How's it going? Is there something specific you'd like to talk about? |
| s10_e15_c12_u000 | Ross | 0.82 | Monica | 0.35 | Monica | Yeah, I'm really looking forward to it. The ease of it all is definitely appealing. |
| s02_e02_c08_u001 | Monica | 0.62 | Monica | 0.18 | Monica | You're welcome for the jacket. Enjoy your day. Let me know if you need anything else. |
| s08_e20_c01_u001 | Monica | 0.58 | Monica | 0.35 | Monica | I see. Well, that's unfortunate. But as long as my mom is there, I'll be fine. |
| s03_e07_c14_u001 | Ross | 0.59 | Monica | 0.44 | Monica | Really? You can't take it anymore? What's going on? I'm here for you. |
| s04_e04_c01_u001 | Monica | 0.71 | Monica | 0.62 | Monica | Oh, I'm so sorry about that. I must have missed seeing that it was empty. Thank you for le… |
| s02_e03_c09_u001 | Monica | 0.42 | Monica | 0.07 | Monica | Hide the Lamp, huh? I'm game if you are. But before we start, I have to ask, did you know … |
| s01_e15_c10_u001 | Monica | 0.47 | Monica | 0.17 | Monica | I'd be happy to help out for the original ten dollars an hour. Let's make this work! |
| s10_e04_c03_u000 | Ross | 0.50 | Monica | 0.20 | Monica | Really? I thought it was quite convincing. Let me see if we can tweak a few things for the… |
| s01_e09_c10_u001 | Monica | 0.53 | Monica | 0.53 | Monica | Well, then, why don't you go find them? I'm sure they're around here somewhere. Or, you kn… |
| s02_e03_c06_u001 | Monica | 0.53 | Monica | 0.56 | Monica | Oh, come on, [Other Person]. This one is different. It's not like we have a collection or … |
| s02_e10_c04_u001 | Ross | 0.58 | Monica | 0.41 | Monica | You know what? I think I'll go check out that museum exhibit you mentioned. It sounds fasc… |
| s08_e22_c07_u001 | Ross | 0.48 | Monica | 0.29 | Monica | Sure thing. What's the question? |
| s07_e16_c05_u001 | Ross | 0.73 | Monica | 0.32 | Monica | I see. Well, I'd suggest having a talk with Person D about the importance of respect and c… |
| s02_e08_c08_u001 | Ross | 0.39 | Monica | 0.71 | Monica | Oh, hello! I was just wondering if you have any recommendations for a good book to read. |
| s02_e08_c03_u001 | Ross | 0.45 | Monica | 0.09 | Monica | I'm good. It's interesting how our minds work, isn't it? Dreaming about different scenario… |
| s08_e04_c07_u001 | Ross | 0.59 | Monica | 0.56 | Monica | Oh, I see. Well, if it's for my sake, then I suppose I have no choice. But please, try to … |
| s05_e20_c08_u001 | Monica | 0.59 | Ross | 0.41 | Monica | Why do we always have to rush? Can't we take a few more minutes here? |
| s07_e16_c10_u001 | Ross | 0.45 | Monica | 0.41 | Monica | That's a freckle. It's nothing.  (Note: In this response, Person A is being friendly and l… |
| s02_e04_c11_u001 | Ross | 0.68 | Monica | 0.29 | Monica | Maybe you're right. Let's give it a try and see where it goes. |
| s05_e12_c13_u001 | Monica | 0.65 | Monica | 0.29 | Monica | Hey there! I was just passing by and thought I'd stop in. No harm intended! How have you b… |
| s02_e05_c07_u001 | Monica | 0.42 | Monica | 0.38 | Monica | Oh, really? At a party? I bet it was someone's birthday. You know how it is, all those bir… |
| s03_e16_c06_u001 | Ross | 0.38 | Monica | 0.18 | Monica | I'm glad you understand, [Other Person]. I just wanted to clear the air and put an end to … |
| s02_e04_c04_u001 | Ross | 0.38 | Monica | 0.18 | Monica | I'd make him wait for it. Make him crave it. Make him beg for it. That's the real turn-on. |
| s03_e16_c02_u001 | Ross | 0.85 | Monica | 0.56 | Monica | No, it's not Person D. It's nobody. |
| s03_e21_c09_u001 | Ross | 0.44 | Monica | 0.24 | Monica | Sure thing. Let's get started then. |
| s02_e02_c08_u001 | Monica | 0.71 | Monica | 0.17 | Monica | That's alright. Enjoy your lunch and the quality time. I'll catch up with everyone when th… |
| s10_e17_c04_u000 | Ross | 0.59 | Monica | 0.13 | Monica | That's amazing. I'm so glad we both had such a fantastic experience. It's moments like the… |
| s01_e05_c07_u001 | Ross | 0.68 | Monica | 0.68 | Monica | Oh, thank you so much for explaining that to me! I really appreciate it. I'll make sure to… |
| s07_e16_c10_u001 | Ross | 0.24 | Monica | 0.38 | Monica | I see your point, but maybe we could find a middle ground? Like, how about we let the kids… |
| s03_e21_c09_u001 | Ross | 0.36 | Monica | 0.24 | Monica | Well, I hope this experiment is leading somewhere good. But since when do I not wear enoug… |
| s09_e08_c01_u000 | Ross | 0.65 | Monica | 0.11 | Monica | I understand your concerns, but I believe it's important for Person E and Person D to conn… |
| s01_e05_c02_u001 | Ross | 0.44 | Monica | 0.12 | Monica | Why, I'm off to the symphony, my dear! The new season opener, you know. It's going to be a… |
| s08_e04_c07_u001 | Ross | 0.24 | Monica | 0.41 | Monica | I'm sorry, I need to see it for myself before we can make that decision. Can we please arr… |
| s08_e14_c07_u001 | Ross | 0.50 | Monica | 0.73 | Monica | Mona, I thought you were someone else for a moment. I'm sorry, I didn't mean to cause any … |
| s02_e10_c04_u001 | Ross | 0.65 | Monica | 0.67 | Monica | Oh, I see. Well, I guess things have changed then. |
| s04_e24_c19_u001 | Ross | 0.50 | Monica | 0.35 | Monica | Yeah, I guess so. It's just a rough patch, you know? But we'll get through it. Thanks for … |
| s05_e12_c13_u001 | Monica | 0.64 | Monica | 0.59 | Monica | Oh, that's nice! I didn't know you did that. I bet it looks great in there now. |
| s03_e05_c14_u001 | Ross | 0.56 | Monica | 0.78 | Monica | You know what, [Other Person], let's not involve others in our disagreements. Let's focus … |
| s04_e15_c11_u001 | Monica | 0.58 | Monica | 0.39 | Monica | Nice to see you! How have you been? |
| s10_e16_c11_u000 | Ross | 0.62 | Monica | 0.22 | Monica | I'm sorry, it seems there's been a misunderstanding. I'd be happy to give you a goodbye an… |
| s04_e04_c01_u001 | Monica | 0.62 | Monica | 0.18 | Monica | I'll take care of it next time. Sorry for the inconvenience. |
| s03_e21_c08_u001 | Ross | 0.53 | Monica | 0.17 | Monica | I'm really sorry, but I can't let you down at this important event. I'll go to the hospita… |
| s10_e04_c03_u000 | Ross | 0.52 | Monica | 0.20 | Monica | I know, it's just hard to see the moment pass by so quickly. But you're right, she won't r… |
| s02_e07_c11_u001 | Ross | 0.41 | Monica | 0.44 | Monica | Hey, I was doing great before I found out about you too. You think it's easy for me to see… |
| s07_e22_c15_u001 | Ross | 0.59 | Monica | 0.53 | Monica | I don't know, but he seems really insistent. It's just weird, you weren't even in the same… |
| s02_e16_c14_u001 | Ross | 0.68 | Monica | 0.13 | Monica | (laughs) I'm afraid you'll have to take my word for it. It's not really something I can sh… |
| s07_e16_c12_u001 | Ross | 0.71 | Monica | 0.29 | Monica | I know, I know. But things have changed since then. We need to reconsider our plan. Let's … |
| s02_e02_c08_u001 | Monica | 0.48 | Monica | 0.71 | Monica | What?! Julie brought Person F to lunch? That's unexpected. |
| s01_e05_c02_u001 | Ross | 0.55 | Monica | 0.44 | Monica | Person C? That's quite a coincidence. Let's go say hi then. |
| s05_e07_c09_u001 | Monica | 0.41 | Monica | 0.44 | Monica | Person D? I thought we were discussing Person E. |
| s02_e09_c04_u001 | Ross | 0.85 | Monica | 0.11 | Monica | I suppose making a list is one way to express my thoughts, but it's not something I'd will… |
| s05_e05_c06_u001 | Ross | 0.47 | Monica | 0.09 | Monica | I'll help you break the news to her. Trust me, I've had a lot of practice. Just let me han… |
| s06_e14_c06_u001 | Monica | 0.35 | Monica | 0.32 | Monica | I'm sorry, but I can't allow that. It's not a good idea for us to watch it. |
| s02_e07_c11_u001 | Ross | 0.21 | Monica | 0.12 | Monica | I see. It's not easy for me to process this information, but I understand that things can … |
| s04_e01_c01_u001 | Ross | 0.65 | Monica | 0.22 | Monica | Wait, hold on a sec. You can't just leave like that. Let me help you out. Let me talk to h… |
| s10_e09_c02_u000 | Ross | 0.53 | Monica | 0.29 | Monica | That's a lovely outfit on you! The colors really bring out your eyes. What occasion are yo… |
| s04_e24_c19_u001 | Monica | 0.71 | Monica | 0.18 | Monica | I know it's late, but I can't help but wonder, what do you think about my new project idea… |
| s07_e02_c10_u001 | Monica | 0.78 | Monica | 0.48 | Monica | Wow, that's quite a lot. What all does it include? |
| s04_e21_c28_u001 | Monica | 0.71 | Monica | 0.38 | Monica | I'm sorry, I have other plans. |
| s02_e07_c11_u001 | Ross | 0.65 | Monica | 0.47 | Monica | Well, I didn't realize things were that complicated back then. And I guess it's true that … |
| s10_e17_c04_u000 | Ross | 0.47 | Monica | 0.27 | Monica | I slept alright, thanks for asking. How about you? |
| s01_e15_c10_u001 | Monica | 0.44 | Monica | 0.27 | Monica | I'm sorry, but I can't afford that right now. Let's find another solution. Maybe we can wo… |
| s01_e05_c07_u001 | Ross | 0.44 | Monica | 0.27 | Monica | Yes, unfortunately. I guess I'll have to find another way to carry my things. But hey, at … |
| s08_e22_c07_u001 | Ross | 0.59 | Monica | 0.59 | Monica | Really? I didn't realize that. (Person A tries to change the subject or show interest in t… |
| s03_e16_c06_u001 | Ross | 0.38 | Monica | 0.20 | Monica | So what do you say? Can we discuss my proposal now? |
| s08_e04_c07_u001 | Ross | 0.36 | Monica | 0.12 | Monica | I understand. But I still feel bad about it. Maybe we could try to find a way to salvage i… |
| s07_e14_c09_u001 | Ross | 0.68 | Monica | 0.20 | Monica | Oh, don't worry about me, I'm just fine. But you know, there are others here who might be … |
| s01_e15_c10_u001 | Monica | 0.52 | Monica | 0.29 | Monica | I'm sorry, I can't make that promise right now. I have other commitments. Good luck findin… |
| s05_e01_c08_u001 | Ross | 0.62 | Monica | 0.44 | Monica | Have you heard from the airline about when my flight might be leaving? I'm getting a bit r… |
| s05_e01_c08_u001 | Ross | 0.61 | Monica | 0.61 | Monica | I see, well, I hope it all works out for you then. |
| s10_e04_c03_u000 | Monica | 0.53 | Monica | 0.35 | Monica | Really? I had no idea! It's such a hidden gem. I'll have to try their other pastries next … |
| s09_e08_c01_u000 | Ross | 0.76 | Monica | 0.13 | Monica | I understand your concerns, but I believe that inviting Person E to Thanksgiving could be … |
| s05_e05_c06_u001 | Ross | 0.50 | Monica | 0.18 | Monica | Hey there, what's on your mind? I'm here to listen. |
| s09_e04_c07_u000 | Monica | 0.24 | Monica | 0.27 | Monica | I see. Well, I guess everyone has their quirks. But jumping up like that during a shark at… |
| s02_e10_c04_u001 | Ross | 0.68 | Monica | 0.50 | Monica | That's great! What was he like? I've heard so many good things about him. |
| s06_e09_c03_u001 | Monica | 0.73 | Monica | 0.22 | Monica | I hope not, I'll try my best. But if I do, can I have some ice cream to make it better? |
| s02_e09_c04_u001 | Ross | 0.82 | Monica | 0.44 | Monica | A: A list about you? Why would that make me feel better? |
| s02_e07_c11_u001 | Ross | 0.44 | Monica | 0.22 | Monica | I see your point, but it's not that simple. Let's talk about it more and figure out a way … |
| s02_e04_c04_u001 | Ross | 0.52 | Monica | 0.35 | Monica | Really? Well, everyone has their preferences and paces. It's not just about sex, you know.… |
| s01_e15_c01_u001 | Monica | 0.56 | Monica | 0.50 | Monica | Yes, of course. Here you go. Enjoy your cider. |
| s02_e05_c07_u001 | Ross | 0.44 | Monica | 0.27 | Monica | Hey there. What's new? |
| s07_e16_c10_u001 | Ross | 0.18 | Monica | 0.18 | Monica | I understand. I'll make sure to avoid sharing those jokes with your son from now on. I'm h… |
| s07_e22_c15_u001 | Ross | 0.38 | Monica | 0.35 | Monica | Maybe you should be more careful next time, just to be safe. |
| s02_e08_c08_u001 | Ross | 0.65 | Monica | 0.50 | Monica | Hmm, not me. Do you want me to check for you? |
| s03_e25_c05_u001 | Monica | 0.73 | Monica | 0.62 | Monica | I don't believe it. I mean, really? Toenail painting? That's his idea of flirting? I guess… |
| s05_e21_c04_u001 | Monica | 0.48 | Monica | 0.22 | Monica | My cat scratched me while I was trying to feed it. I guess I got a little too close to the… |
| s05_e01_c08_u001 | Ross | 0.55 | Monica | 0.32 | Monica | Right! You're making a bold move. I'm here to support you. Good luck! |
| s09_e07_c13_u000 | Ross | 0.27 | Monica | 0.52 | Monica | Well, well, you know what they say about hot cars and their engines, right? |
| s05_e05_c06_u001 | Ross | 0.78 | Monica | 0.29 | Monica | I see. Well, that's definitely not what I had in mind when I gave you that advice. I'm sor… |
| s09_e07_c13_u000 | Ross | 0.35 | Monica | 0.18 | Monica | That's great to hear! Mine's not too bad either. Let's compare notes sometime. |
| s01_e04_c05_u001 | Monica | 0.41 | Monica | 0.47 | Monica | I'm fine, really. Just a lot on my mind. Let them know I'm okay. |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.35 | Monica | Alright then, I'll start packing up my things. It's for the best, isn't it? |
| s08_e14_c07_u001 | Ross | 0.53 | Monica | 0.59 | Monica | Oh, Mona's here too? That's great! I didn't see her earlier. What movie are you guys watch… |
| s09_e05_c12_u000 | Ross | 0.53 | Monica | 0.20 | Monica | I'm just checking on Person E. Everything okay? [Other Person]: Yes, she's fine. Person A:… |
| s01_e04_c05_u001 | Monica | 0.76 | Monica | 0.62 | Monica | Really? I'm fine, I promise. I haven't used the card at all recently. Let me check my stat… |
| s03_e16_c06_u001 | Ross | 0.50 | Monica | 0.29 | Ross | I'll see you at 8:30 tomorrow then. Goodnight. |
| s02_e08_c08_u001 | Ross | 0.65 | Monica | 0.24 | Monica | Well, that's your opinion. I think I'm just being authentic and true to my style. But if y… |
| s07_e06_c01_u001 | Monica | 0.47 | Monica | 0.24 | Monica | That's an interesting idea. I'll have to run it by Phoebe and see what she thinks. |
| s02_e08_c08_u001 | Ross | 0.67 | Monica | 0.27 | Monica | I'm not a child. I want to see what's on that paper. If you're not going to let me, then I… |
| s06_e13_c08_u001 | Ross | 0.62 | Monica | 0.47 | Monica | I see. Well, I thought you might like each other. You two have a lot in common. But if you… |
| s10_e09_c02_u000 | Ross | 0.80 | Monica | 0.38 | Monica | Well, I hope the ends of this conversation are good. But seriously, if it's a little low, … |
| s05_e01_c08_u001 | Ross | 0.61 | Monica | 0.24 | Monica | Great decision! I'm here if you need any help or support while you're away. Take care and … |
| s07_e16_c12_u001 | Ross | 0.18 | Monica | 0.59 | Monica | I'm sorry, Person D. I can't make it to the club opening tonight. I have a prior commitmen… |
| s10_e09_c05_u000 | Ross | 0.59 | Monica | 0.50 | Monica | Absolutely, [Other Person]! Trust me on this one. These pants will definitely help you mak… |
| s05_e04_c01_u001 | Monica | 0.59 | Monica | 0.59 | Monica | Wow, I had no idea! Congratulations on the new relationship! I'm so happy for you. I bet h… |
| s03_e25_c05_u001 | Monica | 0.68 | Monica | 0.50 | Monica | Person C and I are moving out of this place, and I have to find a new home. It's a bit of … |
| s10_e17_c02_u000 | Ross | 0.61 | Monica | 0.15 | Ross | It's great that you found it enjoyable. I'll see you around, [Other Person]. Take care. |
| s09_e07_c04_u000 | Ross | 0.68 | Monica | 0.27 | Monica | That's wonderful! I'm so glad you were able to make Person E laugh. I wish I could have be… |
| s03_e11_c11_u001 | Ross | 0.56 | Monica | 0.53 | Monica | Really? You think so? I've always found him to be quite unpredictable. |
| s02_e04_c06_u001 | Ross | 0.53 | Monica | 0.38 | Monica | Oh, no problem at all. Glad I could help. |
| s03_e19_c06_u001 | Ross | 0.53 | Monica | 0.44 | Monica | I see. Well, if you'd like to keep the mug, I suppose that's fine. But I'd also appreciate… |
| s05_e01_c08_u001 | Ross | 0.55 | Monica | 0.17 | Monica | Absolutely, let's make that decision together. We've got this! |
| s03_e21_c09_u001 | Ross | 0.53 | Monica | 0.18 | Monica | That's better. Thanks for being more careful. Let me finish up here. |
| s02_e02_c08_u001 | Monica | 0.58 | Monica | 0.44 | Monica | I see. Well, I'm not in a position to judge. But, you really need to tell your brother abo… |
| s02_e01_c07_u001 | Ross | 0.42 | Monica | 0.27 | Monica | Good. Then let's focus on moving forward. |
| s02_e03_c06_u001 | Monica | 0.59 | Monica | 0.35 | Monica | I see. Well, if it's not my apartment, then what is it? A temporary shelter? A place to st… |
| s03_e12_c15_u001 | Ross | 0.78 | Monica | 0.20 | Monica | I'm not jealous, I just don't understand why she needs to spend so much time with you. It'… |
| s02_e04_c04_u001 | Ross | 0.53 | Monica | 0.29 | Monica | Yes, really. It's a powerful turn-on. Makes me feel desired and wanted in a different way.… |
| s01_e21_c02_u001 | Monica | 0.62 | Monica | 0.13 | Monica | Well, you're quite the adventurer aren't you? I'll admit, I'm a bit envious. But hey, mayb… |
| s01_e21_c02_u001 | Monica | 0.58 | Monica | 0.50 | Monica | It is? Really? That's not how it's supposed to be. We need to talk about this. |
| s02_e10_c04_u001 | Monica | 0.71 | Monica | 0.62 | Monica | Huh, I see. Well, I guess it's good to know that even if he's not around, there's still a … |
| s03_e21_c09_u001 | Ross | 0.34 | Monica | 0.73 | Monica | Okay, then y'know what? I'll wear as much of it as I want. I don't need your approval. |
| s10_e15_c12_u000 | Ross | 0.62 | Monica | 0.62 | Monica | I got offered a job interview at a fashion department store! |
| s03_e12_c15_u001 | Ross | 0.34 | Monica | 0.50 | Monica | (laughs) Well, I guess you know how to make things interesting. Good luck with that! |
| s08_e22_c07_u001 | Ross | 0.67 | Monica | 0.22 | Monica | Alright, I'll keep quiet until the doctor comes. But just so you know, I'll be keeping tra… |
| s10_e15_c12_u000 | Ross | 0.68 | Monica | 0.27 | Monica | I'm still going to Paris. But this offer is really tempting. I'll have to think about it. |
| s10_e09_c02_u000 | Ross | 0.68 | Monica | 0.59 | Monica | Of course! I'd be happy to help. What kind of fashion advice do you need? |
| s03_e19_c06_u001 | Ross | 0.41 | Monica | 0.13 | Monica | I appreciate your help, but I'd rather keep the mug as a reminder of our time at the museu… |
| s05_e10_c06_u001 | Monica | 0.59 | Monica | 0.29 | Monica | Hey there! Just enjoying the day, you know, taking it easy. How about you? What's new? |
| s07_e06_c08_u001 | Ross | 0.83 | Monica | 0.27 | Monica | Well, okay. I'll give it a shot. But don't expect any eloquence or grand gestures from me.… |
| s05_e04_c01_u001 | Monica | 0.78 | Monica | 0.53 | Monica | Oh, it's okay. I didn't mean to startle you. I was just surprised to see you awake. |
| s03_e16_c06_u001 | Ross | 0.71 | Monica | 0.20 | Monica | I'm glad we're on the same page now. Let's talk about something else to take our minds off… |
| s07_e04_c02_u001 | Monica | 0.56 | Monica | 0.32 | Monica | Absolutely, Person D mentioned that as a perk! But I'll have to focus on my new role now. … |
| s08_e04_c07_u001 | Ross | 0.41 | Monica | 0.27 | Monica | You think they'll see you as weak if they see us together? Is that it?  (Note: Person A's … |
| s02_e15_c12_u001 | Ross | 0.65 | Monica | 0.24 | Monica | Sure thing. Let's go find a new spot. |
| s05_e04_c01_u001 | Monica | 0.38 | Monica | 0.38 | Monica | Hmm, a guy from work? That's interesting. I'll be on my way then. Let me know how it goes.… |
| s10_e04_c03_u000 | Ross | 0.41 | Monica | 0.17 | Monica | Alright then, let's move on to the next scene. Person D's cake, here we come! |
| s02_e04_c11_u001 | Ross | 0.59 | Monica | 0.18 | Monica | Wow, that's dedication. Alright then, carry on. I'll see you later. Goodnight. |
| s10_e09_c05_u000 | Ross | 0.50 | Monica | 0.38 | Monica | Yes, it's an investment piece. You'll love it, I promise. It's so comfortable and the colo… |
| s10_e15_c12_u000 | Ross | 0.59 | Monica | 0.34 | Monica | Hey there! How's your day going? |
| s10_e15_c12_u000 | Ross | 0.65 | Monica | 0.56 | Monica | But I don't want to leave Person D without a word. I'll try to explain to them and see if … |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.65 | Monica | Oh, I see. Well, it's still a thoughtful gesture on your part. |
| s10_e12_c05_u000 | Ross | 0.56 | Monica | 0.20 | Monica | I'll think about it, but I can't make any promises. I don't want to disappoint either of y… |
| s03_e11_c11_u001 | Ross | 0.88 | Monica | 0.59 | Ross | I swear it's the truth! He's a really nice guy. And you don't mind if I call him, right? Y… |
| s04_e21_c06_u001 | Ross | 0.59 | Monica | 0.56 | Monica | Oh, I see! That's an interesting thought. Please go on. |
| s04_e23_c02_u001 | Ross | 0.87 | Monica | 0.22 | Monica | I wish I could, but I have some important deadlines coming up. Maybe another time? |
| s02_e10_c04_u001 | Ross | 0.55 | Monica | 0.50 | Monica | I see. Well, as long as we're both clear about our current status, then it's all good. But… |
| s04_e23_c02_u001 | Ross | 0.68 | Monica | 0.27 | Monica | I know, it's unfortunate that I can't make it this time. But I'll be thinking of you and h… |
| s02_e08_c01_u001 | Monica | 0.42 | Monica | 0.41 | Monica | That's nice. Congratulations. |
| s10_e04_c04_u000 | Ross | 0.83 | Monica | 0.29 | Monica | Alright, let's get started then. |
| s06_e13_c08_u001 | Ross | 0.82 | Monica | 0.31 | Monica | Hey there! How's it going? |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.13 | Monica | It seems we're on the same page then. Small and petty, huh? |
| s07_e24_c05_u001 | Monica | 0.39 | Monica | 0.32 | Monica | I understand. I truly do. But could we maybe reschedule the wedding for a later date? I kn… |
| s02_e07_c11_u001 | Ross | 0.53 | Monica | 0.47 | Monica | Oh, I see. That's too bad. Let me know if there's anything I can do to help. |
| s04_e04_c01_u001 | Monica | 0.58 | Monica | 0.32 | Monica | Hey there! How can I help you out? |
| s03_e15_c04_u001 | Ross | 0.78 | Monica | 0.35 | Monica | Not much, just passing by. How about you? |
| s03_e11_c04_u001 | Monica | 0.59 | Monica | 0.53 | Monica | I know right? It's just so soul-crushing and unfulfilling. I feel like I'm wasting my life… |
| s06_e23_c06_u001 | Monica | 0.36 | Monica | 0.56 | Monica | (pauses, then laughs) You know what? Let's give that a try. |
| s03_e21_c08_u001 | Ross | 0.55 | Monica | 0.59 | Monica | Ow, really? This conversation is making my head hurt. But I'm fine, I'm fine. |
| s01_e21_c02_u001 | Monica | 0.76 | Monica | 0.47 | Monica | Well, I mean, sure, but have you considered asking her to let you tag along? Or perhaps yo… |
| s03_e12_c15_u001 | Ross | 0.24 | Monica | 0.41 | Monica | I'm not jealous, I'm just saying she doesn't need to involve you in her life like that. It… |
| s10_e10_c05_u000 | Ross | 0.27 | Monica | 0.38 | Monica | Doctor.  [Note: Person A's communication style is generally brief and to the point, but th… |
| s02_e04_c04_u001 | Ross | 0.47 | Monica | 0.50 | Monica | Well, it's not really any of my business, but if you're asking about me and a past relatio… |
| s02_e04_c11_u001 | Ross | 0.29 | Monica | 0.44 | Monica | Goodnight.  [End of response] |
| s10_e15_c12_u000 | Ross | 0.68 | Monica | 0.11 | Monica | Great decision! I'm sure it will be an amazing experience for you. Bon voyage! |
| s03_e05_c14_u001 | Ross | 0.50 | Monica | 0.50 | Monica | I see. Well, let me double-check that information before we move forward. |
| s09_e07_c09_u000 | Ross | 0.22 | Monica | 0.35 | Monica | Yes, I did! And it worked! She had a great laugh. It's amazing how a little humor can brig… |
| s04_e23_c02_u001 | Ross | 0.29 | Monica | 0.55 | Monica | Alright then, have a great day! I've got some emails to catch up on. |
| s03_e25_c05_u001 | Monica | 0.69 | Monica | 0.20 | Monica | That's not it at all! We're just...discussing some important matters. Important matters, I… |
| s04_e15_c08_u001 | Monica | 0.42 | Monica | 0.22 | Monica | Oh, I see. Well, I guess that explains the sudden interest in my cufflinks then. I'll have… |
| s10_e04_c03_u000 | Ross | 0.41 | Monica | 0.15 | Monica | I'll be home as soon as I can, Emma needs me. Thanks for understanding. |
| s10_e04_c03_u000 | Ross | 0.53 | Monica | 0.35 | Monica | That's so cool! I've always wanted to try making a bunny cake. You're really talented. I b… |
| s02_e05_c07_u001 | Monica | 0.39 | Monica | 0.61 | Monica | Oh, really? How is he doing these days? I haven't seen him in a while. |
| s03_e21_c08_u001 | Ross | 0.80 | Monica | 0.12 | Monica | I appreciate your concern, but I'm really okay. Let's focus on something else, shall we? M… |
| s08_e22_c07_u001 | Ross | 0.48 | Monica | 0.48 | Monica | Did they have a baby shower? |
| s02_e04_c11_u001 | Ross | 0.35 | Monica | 0.10 | Monica | It's understandable to feel nervous, especially for the first time. Have you considered di… |
| s05_e01_c08_u001 | Ross | 0.82 | Monica | 0.53 | Monica | Hello there! How can I help you today? |
| s05_e10_c06_u001 | Monica | 0.73 | Monica | 0.44 | Monica | That's rough. I guess I'll just give him some space for now. Thanks for listening. |
| s02_e08_c03_u001 | Ross | 0.29 | Monica | 0.22 | Monica | I see. It's complicated, isn't it? But I understand. We all have our desires and our reali… |
| s08_e14_c07_u001 | Ross | 0.59 | Monica | 0.20 | Monica | That's too bad. I was just trying to reach out and see if you wanted to grab some popcorn … |
| s06_e13_c08_u001 | Ross | 0.61 | Monica | 0.35 | Monica | That's interesting. Well, I'm glad you're open to the idea now. Let me see if I can get he… |
| s01_e01_c01_u001 | Monica | 0.78 | Ross | 0.22 | Monica | Uh, I'd rather not discuss it now, but thanks for asking. Let's focus on the ceremony inst… |
| s02_e04_c04_u001 | Ross | 0.53 | Monica | 0.47 | Monica | Well, I've had some long-term relationships, but I don't really remember the exact length … |
| s02_e02_c08_u001 | Monica | 0.71 | Monica | 0.24 | Monica | I see. It's complicated, isn't it? But I trust you. Just make sure it doesn't happen again… |
| s03_e19_c06_u001 | Ross | 0.58 | Monica | 0.47 | Ross | Oh, I see. Well, I guess it's time then. Let's make this transition as smooth as possible. |
| s10_e04_c02_u000 | Ross | 0.39 | Monica | 0.56 | Monica | Person E is probably still in the shower. They take their time with their morning routine. |
| s04_e01_c01_u001 | Ross | 0.55 | Monica | 0.38 | Monica | I see. Well, have you considered just being honest with her about how you feel? It might b… |
| s02_e16_c14_u001 | Monica | 0.69 | Monica | 0.65 | Monica | Oh, I see. Tell him I'll be here when he gets back. |
| s04_e21_c14_u001 | Ross | 0.47 | Monica | 0.48 | Monica | Yeah, you got like 14 hours until she has to be at the airport. |
| s02_e07_c04_u001 | Ross | 0.44 | Monica | 0.38 | Monica | That's exciting! I've always loved cats. Do you have a name picked out yet? |
| s05_e01_c08_u001 | Ross | 0.61 | Monica | 0.47 | Monica | I was actually just passing by and saw you. I thought I'd stop for a quick chat. How have … |
| s02_e05_c07_u001 | Ross | 0.62 | Monica | 0.38 | Monica | It was great, thanks for asking. We had a lovely dinner and then went for a long walk unde… |
| s10_e10_c05_u000 | Monica | 0.62 | Monica | 0.32 | Monica | Whoa, hold on a sec! Did we just time travel or something? That was unexpected! |
| s10_e13_c04_u000 | Ross | 0.56 | Monica | 0.65 | Monica | I see. Well, I hope he wakes up soon and is alright. Let me know if there's anything I can… |
| s05_e05_c06_u001 | Ross | 0.76 | Monica | 0.15 | Monica | I know it's tough, but we can't go against her wishes. It's important for you to prioritiz… |
| s03_e21_c09_u001 | Ross | 0.31 | Monica | 0.27 | Monica | It's alright. No worries. Just be gentle, that's all. |
| s09_e12_c09_u000 | Monica | 0.58 | Monica | 0.71 | Monica | Yeah, we had a falling out a while back. I don't think he even wants to be around me. But … |
| s10_e15_c01_u000 | Ross | 0.47 | Monica | 0.27 | Monica | Yes, I'm sure. But I'm a little worried about the logistics. How long do you think it will… |
| s10_e04_c03_u000 | Monica | 0.35 | Monica | 0.44 | Monica | Yes, I did! It's a surprise for their birthday. They'll be thrilled! |
| s03_e21_c09_u001 | Ross | 0.24 | Monica | 0.29 | Monica | Right. Now, let's even it out. We don't want any bumps or uneven spots, right? |
| s01_e05_c07_u001 | Ross | 0.53 | Monica | 0.38 | Monica | I need my machine to do my job. I can't work without it. [Other Person]: Oh, I see. Well, … |
| s08_e22_c07_u001 | Ross | 0.53 | Monica | 0.71 | Monica | Oh, I'm not irritated with you. I was just lost in thought. Sorry if I came across as shor… |
| s04_e21_c28_u001 | Monica | 0.68 | Monica | 0.68 | Monica | Well, I guess that's true. But someone needs to be there for Phoebe. Maybe I can ask [Name… |
| s05_e21_c04_u001 | Ross | 0.64 | Monica | 0.38 | Monica | That's impressive! What is it that you've managed to keep up for 3 hours without dropping … |
| s02_e08_c05_u001 | Monica | 0.32 | Monica | 0.62 | Monica | Oh. Is everything okay? |
| s05_e01_c08_u001 | Ross | 0.50 | Monica | 0.50 | Monica | Good! |
| s02_e04_c04_u001 | Ross | 0.65 | Monica | 0.20 | Monica | Yes, I do. Your past experiences, your honesty, it all adds to your allure. It's intriguin… |
| s09_e04_c07_u000 | Monica | 0.82 | Monica | 0.20 | Monica | You're right, I remember now. He did seem a bit off when we were watching the shark docume… |
| s07_e14_c09_u001 | Ross | 0.50 | Monica | 0.12 | Monica | Hey there! I'm feeling great, thanks for asking. It's always nice to be surrounded by frie… |
| s05_e05_c06_u001 | Ross | 0.50 | Monica | 0.56 | Monica | Oh, I see. Well, in that case, I'll just take a rain check on the nightmare then. Bye! |
| s02_e23_c13_u001 | Ross | 0.56 | Monica | 0.41 | Monica | Great, I'll wait here then. Thank you. |
| s02_e04_c04_u001 | Ross | 0.56 | Monica | 0.15 | Monica | Exactly. The longer the wait, the more desire builds up. It's a powerful thing. And when t… |
| s02_e04_c04_u001 | Ross | 0.41 | Monica | 0.08 | Monica | Absolutely, they do. It's all part of the game, isn't it? The chase, the desire, the antic… |
| s02_e16_c14_u001 | Monica | 0.48 | Monica | 0.44 | Monica | Let me check. (pauses to look at an object or screen) Yes, I got it.  (Note: Person A's co… |
| s02_e15_c12_u001 | Ross | 0.35 | Monica | 0.38 | Monica | All right, we'll find another place then. Let's go. |
| s03_e11_c11_u001 | Ross | 0.56 | Monica | 0.50 | Monica | Oh, Person E then. I hadn't heard from him either. |
