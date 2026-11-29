# Final scoring: 535 conversations

Judges: Rachel voice = Qwen3-8B LoRA (Tinker); partner = TF-IDF + logistic regression (6 partners).

| | Real Rachel line | Generated line | Difference (95% CI) |
|---|---|---|---|
| Mean P(Rachel's voice) | 0.55 | 0.58 | -0.02 (-0.04 to -0.01) |
| Lines judged Rachel (P > 0.5) | 325/535 | 374/535 | |
| Ross vs Monica classified correctly | 0.31 | 0.30 | +0.01 (-0.00 to +0.02) |
| Mean P(true partner), 6-way | 0.16 | 0.15 | |

Ross vs Monica classification (rows = true partner):

| | Real: →Ross | Real: →Monica | Generated: →Ross | Generated: →Monica |
|---|---|---|---|---|
| Ross | 7 | 366 | 0 | 373 |
| Monica | 2 | 160 | 0 | 162 |

## Per conversation

| id | partner | real P(R) | real → | gen P(R) | gen → | generated line |
|---|---|---|---|---|---|---|
| s01_e05_c02_u001 | Ross | 0.44 | Monica | 0.72 | Monica | Well, I was gonna go see a movie with Person D and then maybe have dinner with him. Why? W… |
| s01_e05_c02_u001 | Ross | 0.55 | Monica | 0.62 | Monica | Oh my God! I can't believe it. |
| s01_e05_c02_u001 | Ross | 0.47 | Monica | 0.53 | Monica | Well, that would be great except we were kinda saving the kissing until later. |
| s01_e05_c02_u001 | Ross | 0.47 | Monica | 0.47 | Monica | Sure. |
| s01_e05_c07_u001 | Ross | 0.67 | Monica | 0.64 | Monica | Oh, I just got this really weird letter from Person D. |
| s01_e05_c07_u001 | Ross | 0.44 | Monica | 0.53 | Monica | Yes! |
| s01_e05_c07_u001 | Ross | 0.53 | Monica | 0.48 | Monica | I don't want her to have it! |
| s01_e05_c07_u001 | Ross | 0.82 | Monica | 0.47 | Monica | Oh my God! |
| s01_e05_c07_u001 | Ross | 0.44 | Monica | 0.59 | Monica | No! But that's only because my mom always did it! |
| s01_e05_c07_u001 | Ross | 0.68 | Monica | 0.38 | Monica | Under-what-things. |
| s01_e05_c12_u001 | Ross | 0.41 | Monica | 0.56 | Monica | Oh, that's ok. |
| s01_e05_c12_u001 | Ross | 0.68 | Monica | 0.64 | Monica | Oh God! |
| s01_e05_c12_u001 | Ross | 0.48 | Monica | 0.67 | Monica | Oh, well I guess we better go. |
| s01_e05_c12_u001 | Ross | 0.59 | Monica | 0.47 | Monica | Oh my God! |
| s01_e05_c12_u001 | Ross | 0.82 | Monica | 0.72 | Monica | Well I'm sorry but it didn't. |
| s02_e01_c07_u001 | Ross | 0.38 | Monica | 0.55 | Monica | Oh yeah? |
| s02_e01_c07_u001 | Ross | 0.42 | Monica | 0.78 | Monica | Well, good! Because I was hoping you could watch Emily while we go out tonight. |
| s02_e04_c04_u001 | Ross | 0.28 | Monica | 0.71 | Monica | Oh my God, did you guys see that? |
| s02_e04_c04_u001 | Ross | 0.28 | Monica | 0.47 | Monica | So what did you do today? |
| s02_e04_c04_u001 | Ross | 0.58 | Monica | 0.56 | Monica | Yeah! |
| s02_e04_c04_u001 | Ross | 0.47 | Monica | 0.61 | Monica | Yeah. |
| s02_e04_c04_u001 | Ross | 0.65 | Monica | 0.47 | Monica | No? |
| s02_e04_c04_u001 | Ross | 0.53 | Monica | 0.44 | Monica | Six weeks. |
| s02_e04_c04_u001 | Ross | 0.47 | Monica | 0.47 | Monica | No? |
| s02_e04_c04_u001 | Ross | 0.52 | Monica | 0.55 | Monica | Oh yeah? What? |
| s02_e04_c04_u001 | Ross | 0.65 | Monica | 0.59 | Monica | Oh, God. |
| s02_e04_c04_u001 | Ross | 0.39 | Monica | 0.42 | Monica | I think you're a little jealous. |
| s02_e04_c04_u001 | Ross | 0.65 | Monica | 0.47 | Monica | Yeah, because umm, ya know, you-you, you're not afraid to, to let yourself go. And uh, tha… |
| s02_e04_c04_u001 | Ross | 0.53 | Monica | 0.62 | Monica | Yes! Because you're vulnerable, and needy and... |
| s02_e04_c04_u001 | Ross | 0.38 | Monica | 0.45 | Monica | I would just take off my pants. |
| s02_e04_c04_u001 | Ross | 0.56 | Monica | 0.87 | Monica | Yeah! And every time I saw him I would think, "Oh my God, oh my God, he doesn't want it!" … |
| s02_e04_c04_u001 | Ross | 0.44 | Monica | 0.61 | Monica | Yeah. |
| s02_e04_c04_u001 | Ross | 0.41 | Monica | 0.71 | Monica | Well of course they do! |
| s02_e04_c06_u001 | Ross | 0.53 | Monica | 0.47 | Monica | Oh my God! |
| s02_e04_c06_u001 | Ross | 0.56 | Monica | 0.72 | Monica | Oh my God! Did he give you the money back?! |
| s02_e04_c11_u001 | Ross | 0.29 | Monica | 0.31 | Monica | Hey! |
| s02_e04_c11_u001 | Ross | 0.59 | Monica | 0.68 | Monica | Oh come on! |
| s02_e04_c11_u001 | Ross | 0.53 | Monica | 0.59 | Monica | Okay, well then, good luck! |
| s02_e04_c11_u001 | Ross | 0.35 | Monica | 0.64 | Monica | Well, if it makes you feel any better, I'm sure you'll be great! |
| s02_e04_c11_u001 | Ross | 0.50 | Monica | 0.79 | Monica | Well, I mean, I mean that's what we do isn't it? |
| s02_e04_c11_u001 | Ross | 0.35 | Monica | 0.69 | Monica | Well, why, why didn't you tell me that this was gonna be a thing? |
| s02_e04_c11_u001 | Ross | 0.41 | Monica | 0.68 | Monica | I know, I know, I was in the same place once. |
| s02_e04_c11_u001 | Ross | 0.35 | Monica | 0.80 | Monica | Yeah, but you know what? I've been there, I've done that, I've done it all, and y'know wha… |
| s02_e04_c11_u001 | Ross | 0.68 | Monica | 0.56 | Monica | Yeah! |
| s02_e04_c11_u001 | Ross | 0.62 | Monica | 0.59 | Monica | And then, then I would just go crazy for you! |
| s02_e04_c11_u001 | Ross | 0.76 | Monica | 0.71 | Monica | Oh, I am sorry! |
| s02_e05_c07_u001 | Ross | 0.44 | Monica | 0.47 | Monica | Oh my God! |
| s02_e05_c07_u001 | Ross | 0.62 | Monica | 0.55 | Monica | Great! I had a great time. |
| s02_e07_c04_u001 | Ross | 0.35 | Monica | 0.76 | Monica | Oh! Yay! I love cats! |
| s02_e07_c04_u001 | Ross | 0.44 | Monica | 0.47 | Monica | Oh my God! |
| s02_e07_c04_u001 | Ross | 0.29 | Monica | 0.69 | Monica | Oh my God! I cannot believe it! |
| s02_e07_c11_u001 | Ross | 0.53 | Monica | 0.79 | Monica | Ohh, well that's good because I didn't want you to have a cat. |
| s02_e07_c11_u001 | Ross | 0.42 | Monica | 0.61 | Monica | Well, what happened? |
| s02_e07_c11_u001 | Ross | 0.58 | Monica | 0.68 | Monica | Well, I did! |
| s02_e07_c11_u001 | Ross | 0.41 | Monica | 0.58 | Monica | Yeah, but I didn't know that. |
| s02_e07_c11_u001 | Ross | 0.53 | Monica | 0.71 | Monica | Well maybe if you had done your homework I would have! |
| s02_e07_c11_u001 | Ross | 0.44 | Monica | 0.58 | Monica | Oh yeah, because she had your baby! |
| s02_e07_c11_u001 | Ross | 0.21 | Monica | 0.71 | Monica | Yeah, well, that's okay, because, because, because my baby's father was an Italian guy! |
| s02_e07_c11_u001 | Ross | 0.65 | Monica | 0.73 | Monica | Oh please. |
| s02_e07_c11_u001 | Ross | 0.72 | Monica | 0.38 | Monica | I don't think that's what she meant. |
| s02_e07_c11_u001 | Ross | 0.44 | Monica | 0.71 | Monica | Well, I'm gonna tell him. |
| s02_e07_c11_u001 | Ross | 0.50 | Monica | 0.56 | Monica | Okay. |
| s02_e07_c11_u001 | Ross | 0.35 | Monica | 0.27 | Monica | 'Cause I got my own ship right here. |
| s02_e08_c03_u001 | Ross | 0.29 | Monica | 0.50 | Monica | Oh no! |
| s02_e08_c03_u001 | Ross | 0.45 | Monica | 0.42 | Monica | Good, good, thanks. |
| s02_e08_c08_u001 | Ross | 0.39 | Monica | 0.56 | Monica | Umm, I was just gonna ask if you had a Band-Aid or something, because I cut my finger. |
| s02_e08_c08_u001 | Ross | 0.68 | Monica | 0.65 | Monica | Oh really? |
| s02_e08_c08_u001 | Ross | 0.64 | Monica | 0.68 | Monica | Oh. |
| s02_e08_c08_u001 | Ross | 0.39 | Monica | 0.64 | Monica | Oh, okay! |
| s02_e08_c08_u001 | Ross | 0.78 | Monica | 0.76 | Monica | Well, come on, hurry up, I'm cold! |
| s02_e08_c08_u001 | Ross | 0.65 | Monica | 0.59 | Monica | Nooo. |
| s02_e08_c08_u001 | Ross | 0.65 | Monica | 0.47 | Monica | I know, but at least I'm not a waitress. |
| s02_e08_c08_u001 | Ross | 0.76 | Monica | 0.56 | Monica | Yes, I do! |
| s02_e08_c08_u001 | Ross | 0.67 | Monica | 0.47 | Monica | Oh my God! |
| s02_e08_c08_u001 | Ross | 0.44 | Monica | 0.55 | Monica | Oh, oh my God! |
| s02_e08_c08_u001 | Ross | 0.50 | Monica | 0.56 | Monica | Oh no, I got it, I got it. |
| s02_e08_c08_u001 | Ross | 0.73 | Monica | 0.62 | Monica | Well, it seems like it is. |
| s02_e08_c08_u001 | Ross | 0.62 | Monica | 0.59 | Monica | Ok, ok, ok, I can see it. |
| s02_e09_c04_u001 | Ross | 0.82 | Monica | 0.68 | Monica | What?! |
| s02_e09_c04_u001 | Ross | 0.59 | Monica | 0.61 | Monica | Okay, okay! But this is stupid, you're not gonna read it. |
| s02_e09_c04_u001 | Ross | 0.85 | Monica | 0.67 | Monica | Well, maybe if you had told me that earlier. |
| s02_e10_c04_u001 | Ross | 0.68 | Monica | 0.58 | Monica | What? |
| s02_e10_c04_u001 | Ross | 0.65 | Monica | 0.73 | Monica | Well, you knew that you were moving in with me. |
| s02_e10_c04_u001 | Ross | 0.55 | Monica | 0.50 | Monica | Oh no! |
| s02_e10_c04_u001 | Ross | 0.58 | Monica | 0.56 | Monica | Yeah! |
| s02_e15_c12_u001 | Ross | 0.68 | Monica | 0.50 | Monica | I can't believe you did this to me! |
| s02_e15_c12_u001 | Ross | 0.76 | Monica | 0.36 | Monica | You're done? |
| s02_e15_c12_u001 | Ross | 0.65 | Monica | 0.50 | Monica | Uh, OK. |
| s02_e15_c12_u001 | Ross | 0.39 | Monica | 0.36 | Monica | No-no-no-no-no! We will! |
| s02_e15_c12_u001 | Ross | 0.35 | Monica | 0.56 | Monica | OK. |
| s02_e16_c14_u001 | Ross | 0.27 | Monica | 0.41 | Monica | Yeah! I got this little flower right here. See, and it's so tiny that only people with gre… |
| s02_e16_c14_u001 | Ross | 0.68 | Monica | 0.56 | Monica | No! |
| s02_e16_c14_u001 | Ross | 0.59 | Monica | 0.59 | Monica | Yeah, I know. |
| s02_e16_c14_u001 | Ross | 0.52 | Monica | 0.53 | Monica | Oh, no, I-I'm good. |
| s02_e23_c13_u001 | Ross | 0.56 | Monica | 0.68 | Monica | No! I just think it would be good for you. |
| s02_e23_c13_u001 | Ross | 0.56 | Monica | 0.64 | Monica | Okay, well, I gotta go pick up Person D. |
| s03_e05_c11_u001 | Ross | 0.56 | Monica | 0.73 | Monica | Oh my God, you're kidding! I-I can't believe it! |
| s03_e05_c11_u001 | Ross | 0.68 | Monica | 0.53 | Monica | Yeah, but it's not your baby. |
| s03_e05_c14_u001 | Ross | 0.50 | Monica | 0.73 | Monica | Well, you're the only guy that I've ever been with. |
| s03_e05_c14_u001 | Ross | 0.68 | Monica | 0.50 | Monica | Oh yeah, sure, of course you would, you just like going up to women and saying, "Hey, you … |
| s03_e05_c14_u001 | Ross | 0.73 | Monica | 0.56 | Monica | No! |
| s03_e05_c14_u001 | Ross | 0.56 | Monica | 0.31 | Monica | Hey! |
| s03_e07_c14_u001 | Ross | 0.59 | Monica | 0.69 | Monica | Oh come on! It's just a little misunderstanding. |
| s03_e07_c14_u001 | Ross | 0.68 | Monica | 0.53 | Monica | No, no, wait. |
| s03_e11_c11_u001 | Ross | 0.56 | Monica | 0.59 | Monica | Oh my God, no. |
| s03_e11_c11_u001 | Ross | 0.44 | Monica | 0.52 | Monica | Yeah, I don't know what that means. |
| s03_e11_c11_u001 | Ross | 0.78 | Monica | 0.42 | Monica | All right, all right. |
| s03_e11_c11_u001 | Ross | 0.88 | Monica | 0.50 | Monica | All right, you're gonna laugh. |
| s03_e11_c11_u001 | Ross | 0.56 | Monica | 0.47 | Monica | Oh my God! |
| s03_e11_c11_u001 | Ross | 0.74 | Ross | 0.58 | Monica | What? |
| s03_e12_c15_u001 | Ross | 0.73 | Monica | 0.55 | Monica | Okay, can you come with me? |
| s03_e12_c15_u001 | Ross | 0.36 | Monica | 0.48 | Monica | You just met her last night?! |
| s03_e12_c15_u001 | Ross | 0.34 | Monica | 0.48 | Monica | Did you not think it was weird when she started taking off her clothes in front of us? |
| s03_e12_c15_u001 | Ross | 0.36 | Monica | 0.80 | Monica | Oh, no, no, no, no! I mean, I'm sorry, but no, it is not okay! This is my sister! This is … |
| s03_e12_c15_u001 | Ross | 0.68 | Monica | 0.78 | Monica | Ohhhh... |
| s03_e12_c15_u001 | Ross | 0.53 | Monica | 0.62 | Monica | No, I just... |
| s03_e12_c15_u001 | Ross | 0.24 | Monica | 0.47 | Monica | Oh my God! |
| s03_e12_c15_u001 | Ross | 0.78 | Monica | 0.59 | Monica | Yeah, but you know what I mean. |
| s03_e15_c04_u001 | Ross | 0.80 | Monica | 0.45 | Monica | How was your night? |
| s03_e15_c04_u001 | Ross | 0.78 | Monica | 0.74 | Monica | Well, I just got off the phone with Emily, and she said that Person D is back in town for … |
| s03_e15_c04_u001 | Ross | 0.85 | Monica | 0.59 | Monica | No, no, no, no, no, you have to work tomorrow. |
| s03_e16_c02_u001 | Ross | 0.44 | Monica | 0.59 | Monica | Oh, Person D. |
| s03_e16_c02_u001 | Ross | 0.85 | Monica | 0.64 | Monica | Yeah, I was just leaving him a message. |
| s03_e16_c06_u001 | Ross | 0.38 | Monica | 0.58 | Monica | What? |
| s03_e16_c06_u001 | Ross | 0.38 | Monica | 0.31 | Monica | Hey! |
| s03_e16_c06_u001 | Ross | 0.71 | Monica | 0.59 | Monica | Y'know what? Why don't we just start over? |
| s03_e16_c06_u001 | Ross | 0.50 | Monica | 0.38 | Monica | Y'know, if you want me to take the machine. |
| s03_e16_c06_u001 | Ross | 0.82 | Monica | 0.65 | Monica | I know, I'm sorry, it was a close game! |
| s03_e16_c06_u001 | Ross | 0.38 | Monica | 0.56 | Monica | I'm sorry, what? |
| s03_e19_c06_u001 | Ross | 0.82 | Monica | 0.31 | Monica | Hey! |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.41 | Monica | Yeah, well I was wondering if you're free tonight because I-I got some tickets to this off… |
| s03_e19_c06_u001 | Ross | 0.62 | Monica | 0.47 | Monica | Well, I figured it would be easier for you if you didn't have to keep going back and forth… |
| s03_e19_c06_u001 | Ross | 0.87 | Monica | 0.56 | Monica | No! |
| s03_e19_c06_u001 | Ross | 0.56 | Monica | 0.56 | Monica | Okay. |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.55 | Monica | Okay! |
| s03_e19_c06_u001 | Ross | 0.58 | Monica | 0.47 | Monica | Yes it was, isn't it pretty? |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.50 | Monica | Well if this is a gift, then you're an idiot. |
| s03_e19_c06_u001 | Ross | 0.53 | Monica | 0.56 | Monica | Okay, okay, I-I-I-I'll give you everything. |
| s03_e19_c06_u001 | Ross | 0.41 | Monica | 0.47 | Monica | Oh no-no-no-no-no, please! You cannot take away my memories. |
| s03_e19_c06_u001 | Ross | 0.47 | Monica | 0.50 | Monica | ...person! |
| s03_e19_c06_u001 | Ross | 0.47 | Monica | 0.32 | Monica | You are a very petty man. |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.80 | Monica | Ok! I'm gonna stop saying it because then I will start crying and then I will start scream… |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.65 | Monica | Okay, okay! I'll say it. I'm sorry. |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.55 | Monica | Oh yeah? |
| s03_e19_c06_u001 | Ross | 0.32 | Monica | 0.76 | Monica | Well, you know what? |
| s03_e19_c06_u001 | Ross | 0.47 | Monica | 0.27 | Monica | So what about the ring? |
| s03_e21_c08_u001 | Ross | 0.68 | Monica | 0.34 | Monica | It's a little hard to breathe, but it works! |
| s03_e21_c08_u001 | Ross | 0.59 | Monica | 0.68 | Monica | Yeah, I'm sorry, but I-I think I'm gonna have to call in sick tomorrow. |
| s03_e21_c08_u001 | Ross | 0.55 | Monica | 0.29 | Monica | Hey, come here! |
| s03_e21_c08_u001 | Ross | 0.29 | Monica | 0.56 | Monica | Okay. |
| s03_e21_c08_u001 | Ross | 0.80 | Monica | 0.73 | Monica | Ohh. |
| s03_e21_c08_u001 | Ross | 0.59 | Monica | 0.80 | Monica | Ohh, please do not tell me that! |
| s03_e21_c08_u001 | Ross | 0.53 | Monica | 0.58 | Monica | What? |
| s03_e21_c08_u001 | Ross | 0.20 | Monica | 0.50 | Monica | Oh no! |
| s03_e21_c08_u001 | Ross | 0.56 | Monica | 0.55 | Monica | Thank you! |
| s03_e21_c09_u001 | Ross | 0.48 | Monica | 0.52 | Monica | Thank you. |
| s03_e21_c09_u001 | Ross | 0.61 | Monica | 0.50 | Monica | Yeah, it's a little hard to get in there, so... |
| s03_e21_c09_u001 | Ross | 0.44 | Monica | 0.56 | Monica | Okay. |
| s03_e21_c09_u001 | Ross | 0.44 | Monica | 0.56 | Monica | Okay, good. |
| s03_e21_c09_u001 | Ross | 0.31 | Monica | 0.56 | Monica | Okay, okay, okay. |
| s03_e21_c09_u001 | Ross | 0.48 | Monica | 0.73 | Monica | Ohhh! |
| s03_e21_c09_u001 | Ross | 0.53 | Monica | 0.45 | Monica | Just sweep it, sweep it, sweep it. |
| s03_e21_c09_u001 | Ross | 0.41 | Monica | 0.76 | Monica | Ohh! |
| s03_e21_c09_u001 | Ross | 0.24 | Monica | 0.35 | Monica | We don't have enough time to mop! |
| s03_e21_c09_u001 | Ross | 0.62 | Monica | 0.47 | Monica | Oh, no! |
| s03_e21_c09_u001 | Ross | 0.36 | Monica | 0.59 | Monica | Okay, no! |
| s03_e21_c09_u001 | Ross | 0.34 | Monica | 0.78 | Monica | Ohh, no! I am not getting my nose pierced! |
| s03_e25_c05_u001 | Ross | 0.53 | Monica | 0.65 | Monica | Oh come on! It would be fun! |
| s03_e25_c05_u001 | Ross | 0.53 | Monica | 0.76 | Monica | Ohhhh! |
| s03_e25_c05_u001 | Ross | 0.18 | Monica | 0.67 | Monica | Oh come on, just once! |
| s03_e25_c05_u001 | Ross | 0.65 | Monica | 0.65 | Monica | Oh my God, look at you! |
| s03_e25_c05_u001 | Ross | 0.42 | Monica | 0.64 | Monica | Well, if you're not going to be a good boy and just sit down there and drink your water, t… |
| s04_e01_c01_u001 | Ross | 0.68 | Monica | 0.55 | Monica | Okay! |
| s04_e01_c01_u001 | Ross | 0.47 | Monica | 0.64 | Monica | What?! Why? |
| s04_e01_c01_u001 | Ross | 0.65 | Monica | 0.61 | Monica | Oh my God! She's gonna want you to move in! |
| s04_e01_c01_u001 | Ross | 0.41 | Monica | 0.59 | Monica | I'm sorry, but what is going on? What's so important that you have to break up with him to… |
| s04_e01_c01_u001 | Ross | 0.55 | Monica | 0.56 | Monica | Because you think I'm gonna feel sorry for you! |
| s04_e05_c12_u001 | Ross | 0.47 | Monica | 0.65 | Monica | Oh, y'know what? I can do this all night! |
| s04_e05_c12_u001 | Ross | 0.59 | Monica | 0.53 | Monica | Yeah, but you still had to give it all back! |
| s04_e21_c06_u001 | Ross | 0.56 | Monica | 0.59 | Monica | Oh, okay. |
| s04_e21_c06_u001 | Ross | 0.76 | Monica | 0.47 | Monica | Oh my God! |
| s04_e21_c06_u001 | Ross | 0.59 | Monica | 0.61 | Monica | Y'know what? |
| s04_e21_c14_u001 | Ross | 0.76 | Monica | 0.50 | Monica | So? |
| s04_e21_c14_u001 | Ross | 0.47 | Monica | 0.58 | Monica | I mean she obviously likes you! |
| s04_e21_c14_u001 | Ross | 0.61 | Monica | 0.56 | Monica | No! |
| s04_e23_c02_u001 | Ross | 0.29 | Monica | 0.61 | Monica | Yeah. |
| s04_e23_c02_u001 | Ross | 0.68 | Monica | 0.62 | Monica | Oh come on, it's just one night! |
| s04_e23_c02_u001 | Ross | 0.68 | Monica | 0.62 | Monica | No, I'm sorry, I can't do that. |
| s04_e23_c02_u001 | Ross | 0.56 | Monica | 0.55 | Monica | Okay! |
| s04_e23_c02_u001 | Ross | 0.87 | Monica | 0.41 | Monica | I cannot take a couple of days off, Person B. |
| s04_e24_c19_u001 | Ross | 0.59 | Monica | 0.50 | Monica | Wow, look at you. |
| s04_e24_c19_u001 | Ross | 0.50 | Monica | 0.61 | Monica | Yeah. |
| s04_e24_c19_u001 | Ross | 0.59 | Monica | 0.56 | Monica | Yeah! |
| s05_e01_c08_u001 | Ross | 0.82 | Monica | 0.58 | Monica | What? |
| s05_e01_c08_u001 | Ross | 0.61 | Monica | 0.38 | Monica | I'm just dropping off some stuff for Emily. |
| s05_e01_c08_u001 | Ross | 0.62 | Monica | 0.62 | Monica | And I was just waiting for somebody to call me so I could go. |
| s05_e01_c08_u001 | Ross | 0.47 | Monica | 0.68 | Monica | Well she-she hasn't told me she's leaving you. |
| s05_e01_c08_u001 | Ross | 0.61 | Monica | 0.52 | Monica | Yeah, pretty soon. |
| s05_e01_c08_u001 | Ross | 0.53 | Monica | 0.56 | Monica | No! |
| s05_e01_c08_u001 | Ross | 0.68 | Monica | 0.61 | Monica | Yeah. |
| s05_e01_c08_u001 | Ross | 0.59 | Monica | 0.80 | Monica | Yeah, because I don't need you to be here to tell me how to do my job. |
| s05_e01_c08_u001 | Ross | 0.80 | Monica | 0.45 | Monica | Come on, it'll be so good for you. |
| s05_e01_c08_u001 | Ross | 0.61 | Monica | 0.65 | Monica | All right, all right, now, now, now, now, now, now, now, now, now, now, now, now, now, now… |
| s05_e01_c08_u001 | Ross | 0.50 | Monica | 0.73 | Monica | All right, now you gotta promise me, you gotta promise me that you will not get back with … |
| s05_e01_c08_u001 | Ross | 0.55 | Monica | 0.32 | Monica | Why not indeed?! |
| s05_e01_c08_u001 | Ross | 0.55 | Monica | 0.82 | Monica | Well you know what, if you're gonna go, then I am too! |
| s05_e01_c08_u001 | Ross | 0.53 | Monica | 0.35 | Monica | No problem. |
| s05_e01_c08_u001 | Ross | 0.67 | Monica | 0.24 | Monica | What do you mean, "nah"? |
| s05_e01_c08_u001 | Ross | 0.82 | Monica | 0.65 | Monica | Well, because that would be weird. |
| s05_e01_c08_u001 | Ross | 0.56 | Monica | 0.64 | Monica | Oh, no-no-no-no-no, that is not funny. |
| s05_e01_c08_u001 | Ross | 0.71 | Ross | 0.80 | Monica | Oh, well, sure, y'know, if you want me to go with you. |
| s05_e01_c08_u001 | Ross | 0.55 | Monica | 0.48 | Monica | Wait, I gotta ask though. |
| s05_e01_c08_u001 | Ross | 0.52 | Monica | 0.50 | Monica | Oh my god! |
| s05_e01_c08_u001 | Ross | 0.55 | Monica | 0.56 | Monica | No! No-no-no-no-no! |
| s05_e01_c08_u001 | Ross | 0.64 | Monica | 0.50 | Monica | Oh, I can get that for you. |
| s05_e01_c08_u001 | Ross | 0.62 | Monica | 0.47 | Monica | No! No! No! |
| s05_e05_c06_u001 | Ross | 0.50 | Monica | 0.59 | Monica | Oh my God! Are we pregnant?! |
| s05_e05_c06_u001 | Ross | 0.59 | Monica | 0.61 | Monica | Yeah. |
| s05_e05_c06_u001 | Ross | 0.56 | Monica | 0.72 | Monica | Oh my God, please don't tell me she wants you back. |
| s05_e05_c06_u001 | Ross | 0.78 | Monica | 0.58 | Monica | What? |
| s05_e05_c06_u001 | Ross | 0.76 | Monica | 0.61 | Monica | Yeah. |
| s05_e05_c06_u001 | Ross | 0.71 | Ross | 0.65 | Monica | Umm... |
| s05_e05_c06_u001 | Ross | 0.47 | Monica | 0.73 | Monica | Ohhh! |
| s05_e05_c06_u001 | Ross | 0.50 | Monica | 0.47 | Monica | I know, but if I can't live here anymore, I don't wanna be around anymore. |
| s05_e21_c04_u001 | Ross | 0.28 | Monica | 0.85 | Monica | Oh, hi! |
| s05_e21_c04_u001 | Ross | 0.64 | Monica | 0.38 | Monica | I'm so proud of you! |
| s06_e05_c04_u001 | Ross | 0.59 | Monica | 0.59 | Monica | That's so great, thank you. |
| s06_e05_c04_u001 | Ross | 0.48 | Monica | 0.55 | Monica | But nothing! |
| s06_e05_c04_u001 | Ross | 0.32 | Monica | 0.72 | Monica | Well, I didn't believe you! |
| s06_e05_c04_u001 | Ross | 0.94 | Monica | 0.69 | Monica | Oh yeah, ohh yeah, well I've been married three times too! |
| s06_e05_c04_u001 | Ross | 0.80 | Monica | 0.76 | Monica | Honey, that was not a break! |
| s06_e05_c10_u001 | Ross | 0.58 | Monica | 0.74 | Monica | Well, he was just gonna let you go! |
| s06_e13_c08_u001 | Ross | 0.82 | Monica | 0.31 | Monica | Hey! |
| s06_e13_c08_u001 | Ross | 0.67 | Monica | 0.56 | Monica | No! |
| s06_e13_c08_u001 | Ross | 0.62 | Monica | 0.59 | Monica | Really? |
| s06_e13_c08_u001 | Ross | 0.61 | Monica | 0.58 | Monica | Wow! |
| s07_e06_c08_u001 | Ross | 0.83 | Monica | 0.73 | Monica | Oh, I'm sorry, what? |
| s07_e06_c08_u001 | Ross | 0.59 | Ross | 0.47 | Monica | I-I have not prepared anything. |
| s07_e14_c09_u001 | Ross | 0.50 | Monica | 0.53 | Monica | Oh, great! |
| s07_e14_c09_u001 | Ross | 0.68 | Monica | 0.20 | Monica | They're all sad because their mom is in the hospital and they can't come to my party. |
| s07_e16_c05_u001 | Ross | 0.41 | Monica | 0.53 | Monica | Oh, that's right! You are so mad at me because I told your girlfriend about that thing you… |
| s07_e16_c05_u001 | Ross | 0.56 | Monica | 0.53 | Monica | Oh no. |
| s07_e16_c05_u001 | Ross | 0.65 | Monica | 0.47 | Monica | Oh my God! |
| s07_e16_c05_u001 | Ross | 0.73 | Monica | 0.71 | Monica | Well, maybe you should have thought about that before you had a kid! |
| s07_e16_c05_u001 | Ross | 0.53 | Monica | 0.59 | Monica | No, no, no, no, there were lots of things we did together. |
| s07_e16_c10_u001 | Ross | 0.27 | Monica | 0.73 | Monica | Well, I'm sorry that I'm here but I have to go to the bank. |
| s07_e16_c10_u001 | Ross | 0.56 | Monica | 0.47 | Monica | Yes, what about it? |
| s07_e16_c10_u001 | Ross | 0.48 | Monica | 0.53 | Monica | Person D. |
| s07_e16_c10_u001 | Ross | 0.45 | Monica | 0.42 | Monica | That was not a line. |
| s07_e16_c10_u001 | Ross | 0.73 | Monica | 0.61 | Monica | Oh, what a guy. |
| s07_e16_c10_u001 | Ross | 0.24 | Monica | 0.47 | Monica | Oh my God! |
| s07_e16_c10_u001 | Ross | 0.41 | Monica | 0.52 | Monica | Fine. |
| s07_e16_c10_u001 | Ross | 0.18 | Monica | 0.68 | Monica | Oh no, oh no, no-no-no-no-no, you didn't hear any of this okay? Because I'm telling you it… |
| s07_e16_c12_u001 | Ross | 0.31 | Monica | 0.47 | Monica | Oh my God! |
| s07_e16_c12_u001 | Ross | 0.88 | Monica | 0.85 | Monica | Oh no-no-no-no-no-no-no-no-no-no, I cannot do that. I just told him no. |
| s07_e16_c12_u001 | Ross | 0.18 | Monica | 0.38 | Monica | I cannot go through with this. |
| s07_e16_c12_u001 | Ross | 0.71 | Monica | 0.82 | Monica | Well, y'know what? Maybe we didn't. |
| s07_e16_c12_u001 | Ross | 0.62 | Monica | 0.58 | Monica | What? |
| s07_e16_c12_u001 | Ross | 0.71 | Ross | 0.42 | Monica | Not funny. |
| s07_e22_c15_u001 | Ross | 0.59 | Monica | 0.47 | Monica | He wants you to stop doing that! |
| s07_e22_c15_u001 | Ross | 0.38 | Monica | 0.50 | Monica | Oh, he is not a sergeant. He's a doctor. |
| s08_e03_c06_u001 | Ross | 0.69 | Monica | 0.45 | Monica | So, how'd it go with Person D? |
| s08_e03_c06_u001 | Ross | 0.48 | Monica | 0.61 | Monica | Yeah. |
| s08_e03_c06_u001 | Ross | 0.56 | Monica | 0.58 | Monica | Oh-oh, okay. |
| s08_e03_c06_u001 | Ross | 0.58 | Monica | 0.52 | Monica | No. |
| s08_e03_c06_u001 | Ross | 0.62 | Monica | 0.47 | Monica | Oh my God! |
| s08_e03_c06_u001 | Ross | 0.73 | Monica | 0.47 | Monica | Oh my God! |
| s08_e03_c06_u001 | Ross | 0.35 | Ross | 0.69 | Monica | Well, uh, y'know how I said that I didn't love you anymore? |
| s08_e04_c06_u001 | Ross | 0.67 | Monica | 0.67 | Monica | Oh my God, you're still at work! |
| s08_e04_c06_u001 | Ross | 0.52 | Monica | 0.28 | Monica | Hey. |
| s08_e04_c07_u001 | Ross | 0.36 | Monica | 0.32 | Monica | No-no-no, I don't want her to destroy it! |
| s08_e04_c07_u001 | Ross | 0.24 | Monica | 0.73 | Monica | Oh please, come on! |
| s08_e04_c07_u001 | Ross | 0.59 | Monica | 0.47 | Monica | Oh my God! |
| s08_e04_c07_u001 | Ross | 0.41 | Monica | 0.56 | Monica | No! |
| s08_e14_c07_u001 | Ross | 0.59 | Monica | 0.58 | Monica | Really? So what did you get? |
| s08_e14_c07_u001 | Ross | 0.53 | Monica | 0.47 | Monica | Ah, I see! |
| s08_e14_c07_u001 | Ross | 0.50 | Monica | 0.79 | Monica | Well it just doesn't seem like he wants to kiss me. |
| s08_e14_c07_u001 | Ross | 0.32 | Monica | 0.50 | Monica | Okay, so, I was in the bathroom and I saw a girl with her head down the toilet. |
| s08_e18_c04_u001 | Ross | 0.18 | Monica | 0.59 | Monica | I am making a list of every time he has ever lied to me. |
| s08_e18_c04_u001 | Ross | 0.69 | Monica | 0.56 | Monica | Yeah! |
| s08_e22_c07_u001 | Ross | 0.50 | Monica | 0.35 | Monica | What do you say we get married? |
| s08_e22_c07_u001 | Ross | 0.48 | Monica | 0.32 | Monica | Is there like, a special code for this stuff? Because I have no idea what the hell is goin… |
| s08_e22_c07_u001 | Ross | 0.48 | Monica | 0.44 | Monica | Do you think she got fat? |
| s08_e22_c07_u001 | Ross | 0.59 | Monica | 0.56 | Monica | Yeah, why? |
| s08_e22_c07_u001 | Ross | 0.53 | Monica | 0.59 | Monica | Really? |
| s08_e22_c07_u001 | Ross | 0.67 | Monica | 0.52 | Monica | Fine. |
| s09_e05_c12_u000 | Ross | 0.38 | Monica | 0.44 | Monica | She just spit up all over my shirt. |
| s09_e05_c12_u000 | Ross | 0.53 | Monica | 0.50 | Monica | So. |
| s09_e07_c04_u000 | Ross | 0.78 | Monica | 0.69 | Monica | Oh, I'm so sorry, what-what-what happened to your head? |
| s09_e07_c04_u000 | Ross | 0.76 | Monica | 0.50 | Monica | Oh my God. |
| s09_e07_c04_u000 | Ross | 0.68 | Monica | 0.58 | Monica | Oh my God, you are so full of crap. |
| s09_e07_c04_u000 | Ross | 0.38 | Monica | 0.76 | Monica | Oh my God, [Other Person] that is so funny. |
| s09_e07_c04_u000 | Ross | 0.73 | Monica | 0.47 | Monica | Oh my God! |
| s09_e07_c09_u000 | Ross | 0.73 | Monica | 0.58 | Monica | What? |
| s09_e07_c09_u000 | Ross | 0.68 | Ross | 0.72 | Monica | Well, y'know, I said I liked big butts. |
| s09_e07_c09_u000 | Ross | 0.22 | Monica | 0.61 | Monica | Noooo. |
| s09_e07_c13_u000 | Ross | 0.44 | Monica | 0.67 | Monica | Oh my God, that's so gross! |
| s09_e07_c13_u000 | Ross | 0.27 | Monica | 0.29 | Monica | I'm sorry I missed you at the game tonight. |
| s09_e07_c13_u000 | Ross | 0.27 | Monica | 0.65 | Monica | Well I have a question for you guys. |
| s09_e07_c13_u000 | Ross | 0.35 | Monica | 0.71 | Monica | Ohh, so it's just me and you! |
| s09_e07_c13_u000 | Ross | 0.32 | Monica | 0.61 | Monica | Y'know what? Let's all just go home and get some sleep, okay? |
| s09_e07_c13_u000 | Ross | 0.32 | Monica | 0.47 | Monica | Come on, show it to me. Show it to me. |
| s09_e07_c13_u000 | Ross | 0.13 | Monica | 0.32 | Monica | Okay, you wanna see what I can do? |
| s09_e08_c01_u000 | Ross | 0.44 | Monica | 0.61 | Monica | Yeah. |
| s09_e08_c01_u000 | Ross | 0.12 | Monica | 0.58 | Monica | What? |
| s09_e08_c01_u000 | Ross | 0.76 | Monica | 0.72 | Monica | Oh, come on Person B, that wouldn't happen. |
| s09_e08_c01_u000 | Ross | 0.65 | Monica | 0.32 | Monica | I think they're still at the museum. |
| s09_e22_c02_u000 | Ross | 0.65 | Monica | 0.68 | Monica | What?! |
| s10_e04_c02_u000 | Ross | 0.47 | Monica | 0.47 | Monica | Noooo. I guess it's up to us to get him ready for his big day. |
| s10_e04_c02_u000 | Ross | 0.39 | Monica | 0.56 | Monica | Umm, she's taking a shower. |
| s10_e04_c03_u000 | Ross | 0.50 | Monica | 0.82 | Monica | Oh my God! I can't believe it! I got a job! |
| s10_e04_c03_u000 | Ross | 0.41 | Monica | 0.50 | Monica | Oh, I think we need more candles. |
| s10_e04_c03_u000 | Ross | 0.65 | Monica | 0.72 | Monica | Oh my God, you guys! |
| s10_e04_c03_u000 | Ross | 0.82 | Monica | 0.47 | Monica | Person B, we don't have time for this. Just tell them we want the bunny cake. |
| s10_e04_c03_u000 | Ross | 0.77 | Monica | 0.58 | Monica | What? |
| s10_e04_c03_u000 | Ross | 0.38 | Monica | 0.73 | Monica | Oh, it was not my fault! |
| s10_e04_c03_u000 | Ross | 0.41 | Monica | 0.64 | Monica | Oh my god, she's so beautiful. |
| s10_e04_c03_u000 | Ross | 0.35 | Monica | 0.82 | Monica | Ohh! Thank you. That would be great! |
| s10_e04_c03_u000 | Ross | 0.73 | Monica | 0.41 | Monica | Okay, but if she doesn't, do you think she'll ever forgive me? |
| s10_e04_c03_u000 | Ross | 0.58 | Monica | 0.68 | Monica | What?! |
| s10_e04_c03_u000 | Ross | 0.52 | Monica | 0.59 | Monica | Yeah it is bad! It's very bad! |
| s10_e04_c03_u000 | Ross | 0.53 | Monica | 0.41 | Monica | And then, Person E stuck his head in there! |
| s10_e04_c03_u000 | Ross | 0.41 | Monica | 0.58 | Monica | What? |
| s10_e04_c03_u000 | Ross | 0.78 | Monica | 0.68 | Monica | What?! |
| s10_e04_c04_u000 | Ross | 0.61 | Monica | 0.53 | Monica | Yes. |
| s10_e04_c04_u000 | Ross | 0.83 | Monica | 0.76 | Monica | Ohh! |
| s10_e09_c02_u000 | Ross | 0.82 | Monica | 0.82 | Monica | Hi! |
| s10_e09_c02_u000 | Ross | 0.68 | Monica | 0.67 | Monica | Oh, that's so sweet! |
| s10_e09_c02_u000 | Ross | 0.53 | Monica | 0.38 | Monica | It's so-so. |
| s10_e09_c02_u000 | Ross | 0.80 | Monica | 0.59 | Monica | No it doesn't! It makes your butt look big! |
| s10_e09_c05_u000 | Ross | 0.89 | Monica | 0.56 | Monica | Ok, ok. |
| s10_e09_c05_u000 | Ross | 0.50 | Monica | 0.61 | Monica | Yeah. |
| s10_e09_c05_u000 | Ross | 0.83 | Monica | 0.65 | Monica | Oh, come on! |
| s10_e09_c05_u000 | Ross | 0.35 | Monica | 0.78 | Monica | Ohhh, y'know what? Just take 'em all. It'll be easier if you just get dressed and leave. |
| s10_e09_c05_u000 | Ross | 0.59 | Monica | 0.56 | Monica | Yeah! |
| s10_e09_c05_u000 | Ross | 0.59 | Monica | 0.44 | Monica | Yep. |
| s10_e10_c05_u000 | Ross | 0.68 | Monica | 0.56 | Monica | Well, I wouldn't be leaving this place. I would be living here. |
| s10_e10_c05_u000 | Ross | 0.73 | Monica | 0.50 | Monica | Well it's a good thing you're not gonna be around to see it! |
| s10_e10_c05_u000 | Ross | 0.27 | Monica | 0.53 | Monica | Oh yeah! Yeah! |
| s10_e10_c05_u000 | Ross | 0.80 | Monica | 0.24 | Monica | Person E, Person F was a space cowboy! |
| s10_e12_c05_u000 | Ross | 0.44 | Monica | 0.52 | Monica | Thank you. |
| s10_e12_c05_u000 | Ross | 0.83 | Monica | 0.71 | Monica | Well, actually... |
| s10_e12_c05_u000 | Ross | 0.72 | Monica | 0.53 | Monica | You?! |
| s10_e12_c05_u000 | Ross | 0.56 | Monica | 0.59 | Monica | Huh, you know what? That actually sounds pretty good. |
| s10_e13_c04_u000 | Ross | 0.56 | Monica | 0.65 | Monica | Ow, that hurt! |
| s10_e15_c01_u000 | Ross | 0.15 | Monica | 0.73 | Monica | I mean, he just pulled this thing out of his pocket and gave it to me. And-and I took it! |
| s10_e15_c01_u000 | Ross | 0.69 | Monica | 0.47 | Monica | I'm sorry, you're going to Paris? |
| s10_e15_c01_u000 | Ross | 0.56 | Monica | 0.59 | Monica | Really? |
| s10_e15_c01_u000 | Ross | 0.47 | Monica | 0.82 | Monica | Oh yeah. I mean, I don't think there's ever gonna be another guy for me. |
| s10_e15_c12_u000 | Ross | 0.59 | Monica | 0.68 | Monica | Oh, we're so sorry that you got stuck in traffic, but uh, I kinda have a guy coming over a… |
| s10_e15_c12_u000 | Ross | 0.62 | Monica | 0.82 | Monica | Well, you know how I was looking for a job? |
| s10_e15_c12_u000 | Ross | 0.59 | Monica | 0.50 | Monica | Yes, so I'm leaving tomorrow. |
| s10_e15_c12_u000 | Ross | 0.68 | Monica | 0.47 | Monica | I told them no. |
| s10_e15_c12_u000 | Ross | 0.47 | Monica | 0.77 | Monica | Well, I was... |
| s10_e15_c12_u000 | Ross | 0.82 | Monica | 0.69 | Monica | Right! I mean, I won't have to worry about a thing. |
| s10_e15_c12_u000 | Ross | 0.65 | Monica | 0.64 | Monica | Oh yeah, well that too... |
| s10_e15_c12_u000 | Ross | 0.58 | Monica | 0.41 | Monica | No, no, no, you don't understand. I have decided to stay here and finish my book. |
| s10_e15_c12_u000 | Ross | 0.45 | Monica | 0.59 | Monica | No-no-no, no-no-no-no, I don't want it, I don't want it, I-I can't do it! |
| s10_e15_c12_u000 | Ross | 0.65 | Monica | 0.74 | Monica | Oh my God! Oh, this is so hard! |
| s10_e15_c12_u000 | Ross | 0.65 | Monica | 0.73 | Monica | Oh my God, what am I gonna say to him? |
| s10_e15_c12_u000 | Ross | 0.68 | Monica | 0.71 | Monica | Oh my God, I am going to Paris!! |
| s10_e15_c12_u000 | Ross | 0.74 | Monica | 0.58 | Monica | What? |
| s10_e16_c11_u000 | Ross | 0.58 | Monica | 0.76 | Monica | Oh, come on, you're not gonna make this hard for me! |
| s10_e16_c11_u000 | Ross | 0.62 | Monica | 0.50 | Monica | Yeah, and I'm sorry about that, but-but what about my sister? |
| s10_e17_c02_u000 | Ross | 0.50 | Monica | 0.65 | Monica | Hi. |
| s10_e17_c02_u000 | Ross | 0.22 | Monica | 0.78 | Monica | Yeah, you know what else would be amazing? If you'd just leave me alone! |
| s10_e17_c02_u000 | Ross | 0.53 | Monica | 0.48 | Monica | I knew you were kidding! |
| s10_e17_c02_u000 | Ross | 0.61 | Monica | 0.81 | Monica | Well you know what, I'm sorry if I laughed at your book but... |
| s10_e17_c04_u000 | Ross | 0.28 | Monica | 0.65 | Monica | Hi. |
| s10_e17_c04_u000 | Ross | 0.47 | Monica | 0.47 | Monica | Oh, I slept great. |
| s10_e17_c04_u000 | Ross | 0.47 | Monica | 0.65 | Monica | Well, I'm not a morning person. |
| s10_e17_c04_u000 | Ross | 0.41 | Monica | 0.50 | Monica | Yeah, you were great. |
| s10_e17_c04_u000 | Ross | 0.59 | Monica | 0.61 | Monica | Yeah. |
| s01_e01_c01_u001 | Monica | 0.78 | Ross | 0.72 | Monica | Well, I-I didn't know what to do! |
| s01_e01_c01_u001 | Monica | 0.50 | Monica | 0.44 | Monica | That's right. |
| s01_e01_c13_u001 | Monica | 0.48 | Monica | 0.73 | Monica | Oh come on, do you think I just stole them?! |
| s01_e01_c13_u001 | Monica | 0.41 | Monica | 0.41 | Monica | My mom. |
| s01_e04_c05_u001 | Monica | 0.47 | Monica | 0.41 | Monica | Uh, yeah, that sounds great. |
| s01_e04_c05_u001 | Monica | 0.56 | Monica | 0.44 | Monica | No thanks! |
| s01_e04_c05_u001 | Monica | 0.72 | Monica | 0.69 | Monica | Oh! Okay, I'll get that. |
| s01_e04_c05_u001 | Monica | 0.50 | Monica | 0.71 | Monica | Okay, okay, that's fine. I'll just talk to them later. |
| s01_e04_c05_u001 | Monica | 0.76 | Monica | 0.52 | Monica | Okay, what did they say? |
| s01_e04_c05_u001 | Monica | 0.41 | Monica | 0.68 | Monica | What?! |
| s01_e09_c10_u001 | Monica | 0.24 | Monica | 0.62 | Monica | I don't know! You wanted to carve it with me! |
| s01_e09_c10_u001 | Monica | 0.53 | Monica | 0.69 | Monica | Well who does? |
| s01_e09_c10_u001 | Monica | 0.53 | Monica | 0.65 | Monica | You know what, it doesn't matter because I have them. |
| s01_e15_c01_u001 | Monica | 0.56 | Monica | 0.50 | Monica | Yes? |
| s01_e15_c01_u001 | Monica | 0.74 | Monica | 0.56 | Monica | I don't know! |
| s01_e15_c10_u001 | Monica | 0.50 | Monica | 0.59 | Monica | Okay, okay, come here. |
| s01_e15_c10_u001 | Monica | 0.64 | Monica | 0.76 | Monica | Ohh! |
| s01_e15_c10_u001 | Monica | 0.52 | Monica | 0.68 | Monica | What?! |
| s01_e15_c10_u001 | Monica | 0.47 | Monica | 0.34 | Monica | Sorry, I can't afford to pay you twelve dollars an hour. |
| s01_e15_c10_u001 | Monica | 0.44 | Monica | 0.78 | Monica | Well maybe I don't want to be with someone who would take advantage of me like that. |
| s01_e21_c02_u001 | Monica | 0.58 | Monica | 0.62 | Monica | Well, if you're so unhappy about it why don't you just stop seeing her? |
| s01_e21_c02_u001 | Monica | 0.34 | Monica | 0.59 | Monica | Well, that's nice. |
| s01_e21_c02_u001 | Monica | 0.76 | Monica | 0.61 | Monica | Well, why don't you try? |
| s01_e21_c02_u001 | Monica | 0.47 | Monica | 0.53 | Monica | Yes. |
| s01_e21_c02_u001 | Monica | 0.62 | Monica | 0.62 | Monica | Well, y'know what, maybe you should just make a list of everything that you do that is art… |
| s01_e24_c08_u001 | Monica | 0.61 | Monica | 0.47 | Monica | No-no, I got it at that little boutique in Paris. |
| s01_e24_c08_u001 | Monica | 0.53 | Monica | 0.53 | Monica | Person B. |
| s01_e24_c08_u001 | Monica | 0.88 | Monica | 0.44 | Monica | Yep. |
| s01_e24_c08_u001 | Monica | 0.71 | Monica | 0.27 | Monica | Because we have so much to lose! |
| s01_e24_c08_u001 | Monica | 0.76 | Monica | 0.65 | Monica | Oh God. |
| s02_e02_c08_u001 | Monica | 0.39 | Monica | 0.56 | Monica | I don't know! |
| s02_e02_c08_u001 | Monica | 0.71 | Monica | 0.68 | Monica | Oh, thank you! |
| s02_e02_c08_u001 | Monica | 0.62 | Monica | 0.50 | Monica | So how was work? |
| s02_e02_c08_u001 | Monica | 0.52 | Monica | 0.56 | Monica | I knew that. |
| s02_e02_c08_u001 | Monica | 0.76 | Monica | 0.50 | Monica | Okay, so I'll call the bank. |
| s02_e02_c08_u001 | Monica | 0.55 | Monica | 0.68 | Monica | What?! |
| s02_e02_c08_u001 | Monica | 0.68 | Monica | 0.73 | Monica | Person B, that was a date! |
| s02_e02_c08_u001 | Monica | 0.48 | Monica | 0.58 | Monica | Why didn't you tell me that yesterday when I was freaking out about it? |
| s02_e02_c08_u001 | Monica | 0.64 | Monica | 0.53 | Monica | Shopping?! |
| s02_e02_c08_u001 | Monica | 0.58 | Monica | 0.65 | Monica | Well you know what it meant to me. |
| s02_e02_c08_u001 | Monica | 0.71 | Monica | 0.48 | Monica | Well, I guess that's what happens when you play doctor with your brother's girlfriend. |
| s02_e02_c08_u001 | Monica | 0.64 | Monica | 0.50 | Monica | Yes it is. |
| s02_e02_c08_u001 | Monica | 0.83 | Monica | 0.50 | Monica | Oh, yeah. |
| s02_e03_c06_u001 | Monica | 0.53 | Monica | 0.62 | Monica | Okay, fine, you can have it. |
| s02_e03_c06_u001 | Monica | 0.59 | Monica | 0.56 | Monica | Oh, no it does! Look, it goes great with that little picture of you and Person D, with you… |
| s02_e03_c06_u001 | Monica | 0.34 | Monica | 0.65 | Monica | Oh, well then why don't you get me some stuff! |
| s02_e03_c06_u001 | Monica | 0.29 | Monica | 0.78 | Monica | Ohhhh... |
| s02_e03_c06_u001 | Monica | 0.59 | Monica | 0.73 | Monica | Ohhh! |
| s02_e03_c09_u001 | Monica | 0.58 | Monica | 0.56 | Monica | No, what? |
| s02_e03_c09_u001 | Monica | 0.62 | Monica | 0.71 | Monica | Oh my God! Oh, I love that game! |
| s02_e03_c09_u001 | Monica | 0.42 | Monica | 0.56 | Monica | Oh yeah. |
| s02_e05_c07_u001 | Monica | 0.39 | Monica | 0.74 | Monica | Oh my God! The little person that I went out with in high school?! |
| s02_e05_c07_u001 | Monica | 0.41 | Monica | 0.47 | Monica | Oh my God! |
| s02_e05_c07_u001 | Monica | 0.42 | Monica | 0.73 | Monica | Ohhh! |
| s02_e08_c01_u001 | Monica | 0.42 | Monica | 0.58 | Monica | I know, it was great! |
| s02_e08_c05_u001 | Monica | 0.44 | Monica | 0.82 | Monica | Hi! |
| s02_e08_c05_u001 | Monica | 0.32 | Monica | 0.88 | Monica | Oh, well, you know what, forget it, I am not gonna go. |
| s02_e10_c04_u001 | Monica | 0.47 | Monica | 0.62 | Monica | Oh, I love Person D. |
| s02_e10_c04_u001 | Monica | 0.71 | Monica | 0.44 | Monica | So you had a good time with him? |
| s02_e16_c14_u001 | Monica | 0.48 | Monica | 0.41 | Monica | Nope. |
| s02_e16_c14_u001 | Monica | 0.69 | Monica | 0.68 | Monica | What?! |
| s02_e19_c11_u001 | Monica | 0.18 | Monica | 0.62 | Monica | Yeah, I'm sorry. |
| s02_e19_c11_u001 | Monica | 0.38 | Monica | 0.34 | Monica | Alright, alright, alright. |
| s02_e19_c11_u001 | Monica | 0.38 | Monica | 0.53 | Monica | Oh yeah! |
| s03_e11_c04_u001 | Monica | 0.59 | Monica | 0.62 | Monica | I mean you have no idea how much I hate it. |
| s03_e11_c04_u001 | Monica | 0.88 | Monica | 0.73 | Monica | Ohhhh, you were so sweet to me when I was in high school. |
| s03_e25_c05_u001 | Monica | 0.68 | Monica | 0.62 | Monica | Oh, y'know, you and me, we were just having a little talk about our future. |
| s03_e25_c05_u001 | Monica | 0.65 | Monica | 0.52 | Monica | Yeah, what about it? |
| s03_e25_c05_u001 | Monica | 0.69 | Monica | 0.68 | Monica | Yeah! And he's a great kisser too! |
| s03_e25_c05_u001 | Monica | 0.73 | Monica | 0.55 | Monica | Who? |
| s04_e04_c01_u001 | Monica | 0.58 | Monica | 0.82 | Monica | Hi! |
| s04_e04_c01_u001 | Monica | 0.71 | Monica | 0.72 | Monica | Oh my God, I am so sorry! |
| s04_e04_c01_u001 | Monica | 0.62 | Monica | 0.52 | Monica | No, not once. |
| s04_e04_c01_u001 | Monica | 0.55 | Monica | 0.38 | Monica | The door is not on the left. |
| s04_e05_c12_u001 | Monica | 0.56 | Monica | 0.69 | Monica | Oh well, I guess it's a good thing we didn't have sex then! |
| s04_e05_c12_u001 | Monica | 0.62 | Monica | 0.68 | Monica | What?! |
| s04_e14_c09_u001 | Monica | 0.44 | Monica | 0.78 | Monica | Ohh... |
| s04_e14_c09_u001 | Monica | 0.56 | Monica | 0.50 | Monica | She was just, I mean she was just so smart and so beautiful. |
| s04_e15_c08_u001 | Monica | 0.68 | Monica | 0.62 | Monica | Noo...he broke up with her! |
| s04_e15_c08_u001 | Monica | 0.45 | Monica | 0.68 | Monica | Oh, come on, that is so not true. |
| s04_e15_c08_u001 | Monica | 0.42 | Monica | 0.53 | Monica | Oh my God! That is so cool! |
| s04_e15_c08_u001 | Monica | 0.50 | Monica | 0.62 | Monica | Oh my God, you're not trying to electrocute me are you? |
| s04_e15_c11_u001 | Monica | 0.58 | Monica | 0.56 | Monica | Well, I guess it's official. |
| s04_e15_c11_u001 | Monica | 0.47 | Monica | 0.50 | Monica | So what? |
| s04_e15_c11_u001 | Monica | 0.55 | Monica | 0.68 | Monica | Oohh! |
| s04_e21_c28_u001 | Monica | 0.71 | Monica | 0.61 | Monica | No, I can't! |
| s04_e21_c28_u001 | Monica | 0.68 | Monica | 0.78 | Monica | Ohh, you're right, you're right. |
| s04_e24_c19_u001 | Monica | 0.71 | Monica | 0.58 | Monica | Yeah. Do you think that we should invite Person D to our wedding? |
| s04_e24_c19_u001 | Monica | 0.72 | Monica | 0.56 | Monica | Okay. |
| s04_e24_c19_u001 | Monica | 0.58 | Monica | 0.35 | Monica | What's the right thing? |
| s04_e24_c19_u001 | Monica | 0.62 | Monica | 0.76 | Monica | Yeah, well, you know what, I think I need a drink. |
| s04_e24_c19_u001 | Monica | 0.71 | Monica | 0.67 | Monica | Oh my God, oh my God, oh my God, oh my God. |
| s05_e04_c01_u001 | Monica | 0.78 | Monica | 0.68 | Monica | What?! |
| s05_e04_c01_u001 | Monica | 0.41 | Monica | 0.61 | Monica | Noo! |
| s05_e04_c01_u001 | Monica | 0.59 | Monica | 0.58 | Monica | Person B! |
| s05_e04_c01_u001 | Monica | 0.38 | Monica | 0.47 | Monica | Oh my God! |
| s05_e07_c09_u001 | Monica | 0.41 | Monica | 0.59 | Monica | Oh, that's great! |
| s05_e07_c09_u001 | Monica | 0.45 | Monica | 0.62 | Monica | No, no, he'll know I lied! |
| s05_e10_c06_u001 | Monica | 0.59 | Monica | 0.56 | Monica | Oh, not much, you? |
| s05_e10_c06_u001 | Monica | 0.73 | Monica | 0.52 | Monica | It's okay, because she was so pretty! |
| s05_e10_c06_u001 | Monica | 0.27 | Monica | 0.53 | Monica | I-I did too! |
| s05_e10_c06_u001 | Monica | 0.53 | Monica | 0.67 | Monica | Oohh. |
| s05_e12_c13_u001 | Monica | 0.62 | Monica | 0.32 | Monica | Hey, hey, you guys! |
| s05_e12_c13_u001 | Monica | 0.65 | Monica | 0.29 | Monica | I'm with the caterers. |
| s05_e12_c13_u001 | Monica | 0.56 | Monica | 0.31 | Monica | Hey! |
| s05_e12_c13_u001 | Monica | 0.64 | Monica | 0.55 | Monica | Oh yeah? |
| s05_e12_c13_u001 | Monica | 0.59 | Monica | 0.44 | Monica | New work? |
| s05_e12_c13_u001 | Monica | 0.56 | Monica | 0.56 | Monica | Okay. |
| s05_e20_c08_u001 | Monica | 0.56 | Monica | 0.61 | Monica | No, no, you're not gonna leave! |
| s05_e20_c08_u001 | Monica | 0.59 | Ross | 0.59 | Monica | We're not going anywhere until you tell me what happened with Person D last night! |
| s05_e20_c08_u001 | Monica | 0.64 | Monica | 0.58 | Monica | What? |
| s05_e21_c04_u001 | Monica | 0.56 | Monica | 0.55 | Monica | Yeah, what is it? |
| s05_e21_c04_u001 | Monica | 0.62 | Monica | 0.59 | Monica | Well, I don't know, I think maybe there was a mugging outside the club and I tried to figh… |
| s05_e21_c04_u001 | Monica | 0.48 | Monica | 0.71 | Monica | Oh no-no-no-no, he didn't claw me, I fell into the sandbox. |
| s05_e22_c04_u001 | Monica | 0.36 | Monica | 0.24 | Monica | An eye removal machine?! |
| s06_e09_c03_u001 | Monica | 0.50 | Monica | 0.31 | Monica | Hey! |
| s06_e09_c03_u001 | Monica | 0.29 | Monica | 0.64 | Monica | Well, thank you. |
| s06_e09_c03_u001 | Monica | 0.73 | Monica | 0.62 | Monica | Oh, I always mess things up! |
| s06_e14_c06_u001 | Monica | 0.50 | Monica | 0.68 | Monica | Oh I know! We should watch it and then we will not have to do this again. |
| s06_e14_c06_u001 | Monica | 0.35 | Monica | 0.59 | Monica | No! We're not gonna watch it! |
| s06_e23_c06_u001 | Monica | 0.73 | Monica | 0.44 | Monica | I'm sorry, but when you said that you were going to propose to her, I thought you meant to… |
| s06_e23_c06_u001 | Monica | 0.36 | Monica | 0.41 | Monica | Okay, you're on. |
| s06_e23_c06_u001 | Monica | 0.56 | Monica | 0.62 | Monica | Well, maybe if we have sex, then I'll stop crying. |
| s06_e23_c06_u001 | Monica | 0.53 | Monica | 0.56 | Monica | No! |
| s07_e02_c10_u001 | Monica | 0.79 | Monica | 0.56 | Monica | No! |
| s07_e02_c10_u001 | Monica | 0.78 | Monica | 0.87 | Monica | Oh God, Person B I can't do this again! |
| s07_e02_c10_u001 | Monica | 0.73 | Monica | 0.45 | Monica | No way! I don't believe it! |
| s07_e04_c02_u001 | Monica | 0.56 | Monica | 0.59 | Monica | Yeah, yeah I do. |
| s07_e06_c01_u001 | Monica | 0.53 | Monica | 0.47 | Monica | Oh my God! |
| s07_e06_c01_u001 | Monica | 0.64 | Monica | 0.71 | Monica | Oh, I'm sorry, did you forget that you are not getting married? |
| s07_e06_c01_u001 | Monica | 0.47 | Monica | 0.56 | Monica | Hmm. |
| s07_e06_c01_u001 | Monica | 0.50 | Monica | 0.68 | Monica | What?! |
| s07_e06_c01_u001 | Monica | 0.55 | Monica | 0.58 | Monica | What? |
| s07_e21_c03_u001 | Monica | 0.61 | Monica | 0.44 | Monica | Oh no, you still haven't written your vows? |
| s07_e24_c05_u001 | Monica | 0.50 | Monica | 0.64 | Monica | Oh God! |
| s07_e24_c05_u001 | Monica | 0.62 | Monica | 0.56 | Monica | Oh yeah. |
| s07_e24_c05_u001 | Monica | 0.39 | Monica | 0.42 | Monica | Can you give me your keys? |
| s07_e24_c05_u001 | Monica | 0.53 | Monica | 0.71 | Monica | Oh come on, I'll pick you up at 12:30, we'll just have a little sandwich, and then you'll … |
| s07_e24_c05_u001 | Monica | 0.76 | Monica | 0.62 | Monica | Oh, I just fell down. |
| s07_e24_c05_u001 | Monica | 0.32 | Monica | 0.48 | Monica | Okay. Here it is. |
| s08_e20_c01_u001 | Monica | 0.50 | Monica | 0.64 | Monica | Well, they better not have a baby anytime soon because I'm off for the next three weeks. |
| s08_e20_c01_u001 | Monica | 0.58 | Monica | 0.53 | Monica | Yes. |
| s08_e20_c01_u001 | Monica | 0.47 | Monica | 0.71 | Monica | What?! What? What? |
| s09_e04_c07_u000 | Monica | 0.24 | Monica | 0.47 | Monica | Oh my God! |
| s09_e04_c07_u000 | Monica | 0.82 | Monica | 0.58 | Monica | Well it doesn't sound so bad. |
| s09_e04_c07_u000 | Monica | 0.41 | Monica | 0.31 | Monica | Noooo, this is before he had a brother, so it wasn't even incest. |
| s09_e12_c09_u000 | Monica | 0.41 | Monica | 0.56 | Monica | Yeah! |
| s09_e12_c09_u000 | Monica | 0.58 | Monica | 0.61 | Monica | Yeah. |
| s09_e12_c09_u000 | Monica | 0.88 | Monica | 0.73 | Monica | No! He-he has never liked me. I mean I wouldn't even let him touch my hand when we were in… |
| s09_e20_c01_u000 | Monica | 0.38 | Monica | 0.59 | Monica | Okay, do you think it's weird that I'm dating a guy who's been married before? |
| s09_e20_c01_u000 | Monica | 0.42 | Monica | 0.67 | Monica | Well, because we did it! |
| s09_e20_c01_u000 | Monica | 0.61 | Monica | 0.55 | Monica | Okay! |
| s09_e20_c01_u000 | Monica | 0.41 | Monica | 0.64 | Monica | Oh God! |
| s09_e20_c01_u000 | Monica | 0.68 | Monica | 0.44 | Monica | Why not?! |
| s09_e21_c02_u000 | Monica | 0.58 | Monica | 0.64 | Monica | Oh, I was just looking at some old pictures. |
| s09_e21_c02_u000 | Monica | 0.32 | Monica | 0.56 | Monica | I know, I was gonna give it to Emily but then I saw her get her own and I thought you shou… |
| s09_e21_c02_u000 | Monica | 0.65 | Monica | 0.59 | Monica | Noooo! |
| s10_e04_c02_u000 | Monica | 0.50 | Monica | 0.38 | Monica | Ok, come here, monkey. |
| s10_e04_c03_u000 | Monica | 0.53 | Monica | 0.61 | Monica | Well thank God we didn't know each other back then. |
| s10_e04_c03_u000 | Monica | 0.35 | Monica | 0.47 | Monica | Oh, no. |
| s10_e10_c05_u000 | Monica | 0.41 | Monica | 0.48 | Monica | I don't know what that is. |
| s10_e10_c05_u000 | Monica | 0.62 | Monica | 0.48 | Monica | I thought you said 100 times. |
