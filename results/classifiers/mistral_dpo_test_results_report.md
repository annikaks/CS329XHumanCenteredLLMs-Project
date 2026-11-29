# Final scoring: 535 conversations

Judges: Rachel voice = Qwen3-8B LoRA (Tinker); partner = TF-IDF + logistic regression (6 partners).

| | Real Rachel line | Generated line | Difference (95% CI) |
|---|---|---|---|
| Mean P(Rachel's voice) | 0.55 | 0.67 | -0.12 (-0.14 to -0.10) |
| Lines judged Rachel (P > 0.5) | 325/535 | 436/535 | |
| Ross vs Monica classified correctly | 0.31 | 0.35 | -0.04 (-0.06 to -0.01) |
| Mean P(true partner), 6-way | 0.16 | 0.17 | |

Ross vs Monica classification (rows = true partner):

| | Real: →Ross | Real: →Monica | Generated: →Ross | Generated: →Monica |
|---|---|---|---|---|
| Ross | 7 | 366 | 34 | 339 |
| Monica | 2 | 160 | 9 | 153 |

## Per conversation

| id | partner | real P(R) | real → | gen P(R) | gen → | generated line |
|---|---|---|---|---|---|---|
| s01_e05_c02_u001 | Ross | 0.44 | Monica | 0.56 | Monica | Uh, ya know Person B is having that little dinner party and I was just gonna stop by there… |
| s01_e05_c02_u001 | Ross | 0.55 | Monica | 0.82 | Monica | Y'know Person B, I gotta tell ya, I-I just do not see the point of you two going out. I me… |
| s01_e05_c02_u001 | Ross | 0.47 | Monica | 0.65 | Monica | Wait Person B. If Person D is okay with me seeing Person E, then what are we doing here? W… |
| s01_e05_c02_u001 | Ross | 0.47 | Monica | 0.71 | Monica | Oh Person B, we cannot keep having sex like this. We are becoming those people. You know, … |
| s01_e05_c07_u001 | Ross | 0.67 | Monica | 0.53 | Monica | Person B. I gotta talk to him about something. Y'know, now that there isn't any of that we… |
| s01_e05_c07_u001 | Ross | 0.44 | Monica | 0.85 | Monica | Come on Person B! This is very important. I'm not gonna get this apartment without your le… |
| s01_e05_c07_u001 | Ross | 0.53 | Monica | 0.65 | Monica | So Person B, I want you to go to my apartment and get my machine for me. Please. |
| s01_e05_c07_u001 | Ross | 0.82 | Monica | 0.78 | Monica | Person B, I don't have to separate them. They're mine! I bought these. Look. See the name … |
| s01_e05_c07_u001 | Ross | 0.44 | Monica | 0.91 | Monica | Oh Person B, have we ever not done it together? Honey, please, y'know I'm just feeling out… |
| s01_e05_c07_u001 | Ross | 0.68 | Monica | 0.87 | Monica | Person B, sweetie, this is just so big. This is the first time we're doing it ourselves. T… |
| s01_e05_c12_u001 | Ross | 0.41 | Monica | 0.62 | Monica | Ok. I know what I have to do. I've just got to get the courage to do it. Just got to. Just… |
| s01_e05_c12_u001 | Ross | 0.68 | Monica | 0.91 | Monica | Ok Person B, please. I think I got this. Umm, ok, umm, ok. So, so, so. Oops, oops, I think… |
| s01_e05_c12_u001 | Ross | 0.48 | Monica | 0.87 | Monica | Ok. See Person B, now I can see why you get so freaked out when I start changing things. T… |
| s01_e05_c12_u001 | Ross | 0.59 | Monica | 0.64 | Monica | All right Person B. Show me. Show him to me. |
| s01_e05_c12_u001 | Ross | 0.82 | Monica | 0.65 | Monica | Come on Person B, stop feeling sorry for him. He's a guy, he doesn't have any clothes to p… |
| s02_e01_c07_u001 | Ross | 0.38 | Monica | 0.71 | Monica | Person B is back. I know Person C is just gonna walk in here any minute. But-you know what… |
| s02_e01_c07_u001 | Ross | 0.42 | Monica | 0.68 | Monica | All right Person B, I know you're scared of him, but you gotta face it. You are still his … |
| s02_e04_c04_u001 | Ross | 0.28 | Monica | 0.29 | Monica | Bye Person C. You're on your way to the party. And Person D is still at home. Have a great… |
| s02_e04_c04_u001 | Ross | 0.28 | Monica | 0.73 | Monica | Y'know I was just thinking about that Person D thing, and I think I was kinda hard on you.… |
| s02_e04_c04_u001 | Ross | 0.58 | Monica | 0.71 | Monica | C'mon Person B, I know you're just trying to protect me, but I am 30, Person B. I can take… |
| s02_e04_c04_u001 | Ross | 0.47 | Monica | 0.88 | Monica | Okay Person B, hey. C'mere. I'm sorry, I don't know what's gotten into me, but, you are no… |
| s02_e04_c04_u001 | Ross | 0.65 | Monica | 0.38 | Monica | Hey Person B! We got a table. Come on over here. |
| s02_e04_c04_u001 | Ross | 0.53 | Monica | 0.53 | Monica | Person B: OK. I'm gonna come over. I want us to be doing something together, OK? It doesn'… |
| s02_e04_c04_u001 | Ross | 0.47 | Monica | 0.73 | Monica | Wait Person B, why do I get the feeling that you're not telling me everything? |
| s02_e04_c04_u001 | Ross | 0.52 | Monica | 0.71 | Monica | Wait Person B, don't you think that the sex part, is kind of a big part? Y'know, a big big… |
| s02_e04_c04_u001 | Ross | 0.65 | Monica | 0.65 | Monica | Wow. Okay Person B. Look, I, I really didn't have any idea you were having problems here. … |
| s02_e04_c04_u001 | Ross | 0.39 | Monica | 0.35 | Monica | Umm, you-you, you look great naked. |
| s02_e04_c04_u001 | Ross | 0.65 | Monica | 0.87 | Monica | Yes Person B, sexy. I mean, y'know, I mean a man who knows what he wants, y-know? I mean t… |
| s02_e04_c04_u001 | Ross | 0.53 | Monica | 0.87 | Monica | No Person B, now listen here, I am telling you if there's a guy who doesn't want to sleep … |
| s02_e04_c04_u001 | Ross | 0.38 | Monica | 0.29 | Monica | Just go down on him and when he starts getting excited, I'm gonna stop. And then I'll just… |
| s02_e04_c04_u001 | Ross | 0.56 | Monica | 0.73 | Monica | Wait for you, Person B, to call, to ask me out again, and every time he calls I'm just gon… |
| s02_e04_c04_u001 | Ross | 0.44 | Monica | 0.47 | Monica | Wait Person B, why don't you give it a try? "I'd waaaait!" Ooooh!! It's kinda fun! |
| s02_e04_c04_u001 | Ross | 0.41 | Monica | 0.76 | Monica | Wait, Person B, what did Person D say to you again? |
| s02_e04_c06_u001 | Ross | 0.53 | Monica | 0.59 | Monica | Hey Person A, it's me. Look, y'know what-what-y'know I think we got off on the wrong foot.… |
| s02_e04_c06_u001 | Ross | 0.56 | Monica | 0.38 | Monica | Waiting is a good idea, Person B. If I were you, Person C, I would wait. |
| s02_e04_c11_u001 | Ross | 0.29 | Monica | 0.52 | Monica | Goodnight Person B. Umm... Are you alone? |
| s02_e04_c11_u001 | Ross | 0.59 | Monica | 0.95 | Monica | Person B, honey, if this is about what we were just talking about, it was my fault. I shou… |
| s02_e04_c11_u001 | Ross | 0.53 | Monica | 0.69 | Monica | Wait Person B, I thought men could only do that like twice. |
| s02_e04_c11_u001 | Ross | 0.35 | Monica | 0.65 | Monica | Y'know, Person B, if you've already done it, why don'cha just wait and do it again when yo… |
| s02_e04_c11_u001 | Ross | 0.50 | Monica | 0.71 | Monica | Gooook luck. Ya know, for me too. Because honey, because honey, you and I both deserve to … |
| s02_e04_c11_u001 | Ross | 0.35 | Monica | 0.71 | Monica | Uh: OK. Look Person B I think it would be better if we talked about it. If we talked a lit… |
| s02_e04_c11_u001 | Ross | 0.41 | Monica | 0.92 | Ross | OK, Person B, I gotta tell you something. Ya know how sometimes you feel like you're in a … |
| s02_e04_c11_u001 | Ross | 0.35 | Monica | 0.35 | Monica | Come on Person B, just think of tonight as a chance to get comfortable with Person D. You'… |
| s02_e04_c11_u001 | Ross | 0.68 | Monica | 0.41 | Monica | Really. Look, Person B, you're gonna go through some rough patches. You are. There is no w… |
| s02_e04_c11_u001 | Ross | 0.62 | Monica | 0.67 | Monica | Umm... Person B, how do you wanna start this? |
| s02_e04_c11_u001 | Ross | 0.76 | Monica | 0.68 | Monica | Wait Person B, listen. We haven't even started. I was only, I was, I just warming up. I, t… |
| s02_e05_c07_u001 | Ross | 0.44 | Monica | 0.78 | Monica | Y'know what? I am not moving to Providence. So, Person B, let's just forget this apartment… |
| s02_e05_c07_u001 | Ross | 0.62 | Monica | 0.83 | Monica | And honey, how's your night tonight? Cause I gotta tell ya, Person D, he is some kind of g… |
| s02_e07_c04_u001 | Ross | 0.35 | Monica | 0.44 | Monica | Hey Person B, uh, is everything alright? I mean, I thought you guys were having relationsh… |
| s02_e07_c04_u001 | Ross | 0.44 | Monica | 0.85 | Monica | Y'know Person B, ever since you and I have been living together, I've kinda-sorta been dat… |
| s02_e07_c04_u001 | Ross | 0.29 | Monica | 0.65 | Monica | Person B? What is going on here? Why are you telling me this? I mean isn't this... Isn't y… |
| s02_e07_c11_u001 | Ross | 0.53 | Monica | 0.71 | Monica | Person B: How did you talk him out of it? What'd you say, 'Come on honey, we're gonna need… |
| s02_e07_c11_u001 | Ross | 0.42 | Monica | 0.85 | Ross | Ok. Look. Person B, we're never gonna be able to see each other again, all right? We're-we… |
| s02_e07_c11_u001 | Ross | 0.58 | Monica | 0.68 | Ross | Alright Person B. Just... hey... just calm down. We both know this is all a big misunderst… |
| s02_e07_c11_u001 | Ross | 0.41 | Monica | 0.78 | Ross | Wait Person B. Come on. You don't know that. And...you're married. And I'm in love with yo… |
| s02_e07_c11_u001 | Ross | 0.53 | Monica | 0.39 | Monica | Hey Person B. Wait. How many fingers am I holding up? |
| s02_e07_c11_u001 | Ross | 0.44 | Monica | 0.92 | Monica | And Person B there's never gonna be a good thing. Person B, honey, I-I can't see you datin… |
| s02_e07_c11_u001 | Ross | 0.21 | Monica | 0.71 | Monica | Person B, I thought we agreed that this is gonna be different. This is us. Just us. No Per… |
| s02_e07_c11_u001 | Ross | 0.65 | Monica | 0.68 | Monica | I've just been at the same place for six years. All right, Person B I can wait another thr… |
| s02_e07_c11_u001 | Ross | 0.72 | Monica | 0.73 | Monica | Y'know, Person B I'll tell you something. There was nothing between you and me. I mean, I … |
| s02_e07_c11_u001 | Ross | 0.44 | Monica | 0.73 | Monica | Honey, why are you sleeping in your clothes? |
| s02_e07_c11_u001 | Ross | 0.50 | Monica | 0.65 | Monica | Y'know why I dumped Person D in the first place, Person B? Because I didn't want to be aro… |
| s02_e07_c11_u001 | Ross | 0.35 | Monica | 0.68 | Ross | Come on Person B, you and me, all right. Just you and Person A for once. Okay? C'mon, come… |
| s02_e08_c03_u001 | Ross | 0.29 | Monica | 0.72 | Monica | Person B! What-what happened to you? All that hair! All that face! |
| s02_e08_c03_u001 | Ross | 0.45 | Monica | 0.82 | Monica | Okay, Person B. Y'know, I really thought we were gonna be having a little something here. … |
| s02_e08_c08_u001 | Ross | 0.39 | Monica | 0.56 | Monica | Do you guys happen to have any gum? I just had a little talk with Person D and you know ho… |
| s02_e08_c08_u001 | Ross | 0.68 | Monica | 0.38 | Monica | What're you doin' out there? Y'know he's kinda dangerous. |
| s02_e08_c08_u001 | Ross | 0.64 | Monica | 0.71 | Monica | Come on Person B. Please don't tell me that this is another one of those times when you an… |
| s02_e08_c08_u001 | Ross | 0.39 | Monica | 0.85 | Monica | Oh Person B, you're so right, these people are getting in the way of our relationship. We … |
| s02_e08_c08_u001 | Ross | 0.78 | Monica | 0.76 | Monica | Come on Person B, let's just go see that movie. Let's not wait for Person C and Person D. … |
| s02_e08_c08_u001 | Ross | 0.65 | Monica | 0.53 | Monica | I'm looking at you Person B. Did you finally dye your hair? |
| s02_e08_c08_u001 | Ross | 0.65 | Monica | 0.27 | Monica | Person B, Person D's dead. I don't know if you're gonna get another chance. Come on, give … |
| s02_e08_c08_u001 | Ross | 0.76 | Monica | 0.83 | Monica | All right Person B, just give it to me. Just give me the stupid letter. |
| s02_e08_c08_u001 | Ross | 0.67 | Monica | 0.71 | Monica | All right. Hey! Y'know what? Let's just forget it. You've got a point. It's not even worth… |
| s02_e08_c08_u001 | Ross | 0.44 | Monica | 0.78 | Monica | Ok Person B, just please remember how much I love to eat these grapes. Ok? |
| s02_e08_c08_u001 | Ross | 0.50 | Monica | 0.41 | Monica | Just remember how much I love you and it will all work out. Ok? We will be fine, we will b… |
| s02_e08_c08_u001 | Ross | 0.73 | Monica | 0.80 | Monica | Ok Person B, please, it is not ok if I keep having this dream where I'm marrying Person D … |
| s02_e08_c08_u001 | Ross | 0.62 | Monica | 0.82 | Monica | Ok Person B. I need you to be serious with me for one minute. Ok? We are having this baby.… |
| s02_e09_c04_u001 | Ross | 0.82 | Monica | 0.85 | Monica | Okay Person B, you brought this on yourself. Just when I thought things were getting back … |
| s02_e09_c04_u001 | Ross | 0.59 | Monica | 0.59 | Monica | All right Person B, c'mere. Just give me your hand. I'm just gonna touch your hand with my… |
| s02_e09_c04_u001 | Ross | 0.85 | Monica | 0.85 | Monica | Come on Person B, I'm serious, he is having our baby. He is having, Person B this is getti… |
| s02_e10_c04_u001 | Ross | 0.68 | Monica | 0.61 | Monica | Person C asked you out again! What are you gonna do? |
| s02_e10_c04_u001 | Ross | 0.65 | Monica | 0.83 | Monica | Oh Person B. Sweetie. Come here. There-there, little Person C. |
| s02_e10_c04_u001 | Ross | 0.55 | Monica | 0.83 | Monica | Oh Person B, please. You and Person C, and I-you and Person D... It's all the same thing. … |
| s02_e10_c04_u001 | Ross | 0.58 | Monica | 0.62 | Monica | Look Person B, just because you're out of the dating scene, doesn't mean everybody else is… |
| s02_e15_c12_u001 | Ross | 0.68 | Monica | 0.85 | Monica | Wait Person B. Honey, I think I'm pregnant. And you know how Person D said that he was the… |
| s02_e15_c12_u001 | Ross | 0.76 | Monica | 0.76 | Ross | Oh. Oh, oh, oh. Oh. Wait. Okay. Wow! You did all that?! Just for me?! |
| s02_e15_c12_u001 | Ross | 0.65 | Monica | 0.53 | Monica | Person B. The apartment is not ours. It's his. And it was not your decision to move into i… |
| s02_e15_c12_u001 | Ross | 0.39 | Monica | 0.15 | Monica | Look Person B, I know that you're feeling all vulnerable and stuff, but this is a little r… |
| s02_e15_c12_u001 | Ross | 0.35 | Monica | 0.83 | Ross | Wait wait, Person B, come on. Come on. Please. Come o-Ow. Ow. |
| s02_e16_c14_u001 | Ross | 0.27 | Monica | 0.78 | Monica | Person B, wake up. We are at the beach, I'm not getting a tattoo again. Now, come on, get … |
| s02_e16_c14_u001 | Ross | 0.68 | Monica | 0.92 | Monica | But Person B, y'know how I was saying we should try to have some romance again? This, hone… |
| s02_e16_c14_u001 | Ross | 0.59 | Monica | 0.83 | Monica | Ok. Ok. It's just a stupid dot. I'm sick of this. I hate this. Look, I love Person D, ok? … |
| s02_e16_c14_u001 | Ross | 0.52 | Monica | 0.59 | Monica | Person B? It's us again. We told you that Person D was going to propose tonight and he did… |
| s02_e23_c13_u001 | Ross | 0.56 | Monica | 0.73 | Ross | Person B. I told you not to call me that! It's embarrassing! Now please just say Person A … |
| s02_e23_c13_u001 | Ross | 0.56 | Monica | 0.65 | Monica | And Person B, if we're gonna be living together again, y'know, you might wanna let a littl… |
| s03_e05_c11_u001 | Ross | 0.56 | Monica | 0.82 | Monica | All right Person B, I'm serious. You have to stop this. We cannot keep having sex every ti… |
| s03_e05_c11_u001 | Ross | 0.68 | Monica | 0.55 | Ross | All right Person B. Here we go. Person I, Person J... All right. Let's see. Just the last … |
| s03_e05_c14_u001 | Ross | 0.50 | Monica | 0.68 | Monica | Person B! What're you doing here? This is our apartment! This is where we live! This...is … |
| s03_e05_c14_u001 | Ross | 0.68 | Monica | 0.82 | Monica | Ok-ok, Person B, I'm sorry. I've been drinking. Look at me, ok, I know what your saying is… |
| s03_e05_c14_u001 | Ross | 0.73 | Monica | 0.93 | Monica | Oh Person B, honey, I'm just kidding. Y'know I know that. Okay. Look, y'know there's somet… |
| s03_e05_c14_u001 | Ross | 0.56 | Monica | 0.73 | Monica | Ok-ok, Person B this is the big day. You ready? Are you really gonna take your clothes off… |
| s03_e07_c14_u001 | Ross | 0.59 | Monica | 0.82 | Monica | Wait, Person B, y'know what? Maybe you don't have to. Y'know, maybe he is coming around. Y… |
| s03_e07_c14_u001 | Ross | 0.68 | Monica | 0.53 | Monica | Hey Person B, y'know how I said I was gonna try and get a sitter tonight so we could have … |
| s03_e11_c11_u001 | Ross | 0.56 | Monica | 0.82 | Monica | I'm telling you Person D. He is trying to make me jealous. I've seen that movie a million … |
| s03_e11_c11_u001 | Ross | 0.44 | Monica | 0.65 | Monica | What Person B just asked is, is-is it normal for two people who have just started dating, … |
| s03_e11_c11_u001 | Ross | 0.78 | Monica | 0.71 | Monica | Person B you have got to get over this jealousy thing. Come on, I told you everything. We'… |
| s03_e11_c11_u001 | Ross | 0.88 | Monica | 0.47 | Monica | Person B. Just hold him for a minute. Hey. We're having lunch tomorrow, right? |
| s03_e11_c11_u001 | Ross | 0.56 | Monica | 0.76 | Monica | Wait a minute Person B, aren't you overreacting? I mean, Person D has just been through so… |
| s03_e11_c11_u001 | Ross | 0.74 | Ross | 0.62 | Monica | Person B, Person E said he wants you to be his girlfriend. You don't even have a boyfriend… |
| s03_e12_c15_u001 | Ross | 0.73 | Monica | 0.92 | Monica | Person B, honey, you know what you're doing is illegal right? I mean the guy that's watchi… |
| s03_e12_c15_u001 | Ross | 0.36 | Monica | 0.65 | Monica | Come on Person B! We just had you! Isn't three too many? |
| s03_e12_c15_u001 | Ross | 0.34 | Monica | 0.93 | Monica | Person B, honey, you're talking about a woman that took her clothes off for you. Why would… |
| s03_e12_c15_u001 | Ross | 0.36 | Monica | 0.92 | Monica | Person B, honey. I didn't get an abortion so you and Person E could play footsy with each … |
| s03_e12_c15_u001 | Ross | 0.68 | Monica | 0.13 | Monica | Sure, I'm just trying to find some extra curricular activities for our son. Hey, is this l… |
| s03_e12_c15_u001 | Ross | 0.53 | Monica | 0.80 | Monica | I am not jealous. Oh Person B, when is this person just gonna be your friend? |
| s03_e12_c15_u001 | Ross | 0.24 | Monica | 0.78 | Monica | Oh Person B. Why do you always want to make things so hard? |
| s03_e12_c15_u001 | Ross | 0.78 | Monica | 0.82 | Monica | Y'know honey if it's gonna bother you that much, maybe you should just wait until we get b… |
| s03_e15_c04_u001 | Ross | 0.80 | Monica | 0.41 | Monica | Y'know something. I'm hungry and it's kinda late. How 'bout we just go upstairs and I draw… |
| s03_e15_c04_u001 | Ross | 0.78 | Monica | 0.88 | Monica | Y'know. Just some of this, just some of that. Oh, Person B, I gotta tell you something. Th… |
| s03_e15_c04_u001 | Ross | 0.85 | Monica | 0.71 | Monica | Okay Person B. Let's see. Three hundred twenty-eight pairs of shoes. That's 656 shoes. No … |
| s03_e16_c02_u001 | Ross | 0.44 | Monica | 0.71 | Monica | All right, Person B honey, I gotta tell you something. Umm...the apartment is getting a li… |
| s03_e16_c02_u001 | Ross | 0.85 | Monica | 0.42 | Monica | Who're those people? |
| s03_e16_c06_u001 | Ross | 0.38 | Monica | 0.87 | Monica | Oh Person B, I really don't think this is stupid. Okay, Person C's having this baby, and s… |
| s03_e16_c06_u001 | Ross | 0.38 | Monica | 0.41 | Monica | Hi. Look umm, I know this is kinda hard for you but we, we kinda have to do it. Y'know? We… |
| s03_e16_c06_u001 | Ross | 0.71 | Monica | 0.76 | Monica | All right Person B. Come on. Let's go. Let the two of us be miserable together. |
| s03_e16_c06_u001 | Ross | 0.50 | Monica | 0.38 | Monica | And Person B? Just keep this in mind okay? Just because two people break up, doesn't mean … |
| s03_e16_c06_u001 | Ross | 0.82 | Monica | 0.83 | Monica | Oh Person B!! Thank God I ran into you!!! Okay, I have this interview, all right? At Perso… |
| s03_e16_c06_u001 | Ross | 0.38 | Monica | 0.78 | Monica | Okay Person B, I gotta ask, what are we doing? What is this? Why are you doing this to us?… |
| s03_e19_c06_u001 | Ross | 0.82 | Monica | 0.68 | Monica | Person B, uh, we need to talk about you and Person D. We're not supposed to see each other… |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.65 | Monica | Person B... y'know I was kinda kidding when I said I wasn't gonna go to the opera with you… |
| s03_e19_c06_u001 | Ross | 0.62 | Monica | 0.41 | Monica | Person B and I are moving in together. So, this is my apartment now. So umm, you're gonna … |
| s03_e19_c06_u001 | Ross | 0.87 | Monica | 0.82 | Monica | Okay Person B, I'm just trying to help you move on. All right? You gotta stop hanging arou… |
| s03_e19_c06_u001 | Ross | 0.56 | Monica | 0.92 | Monica | Y'know I'm right. Oh honey, see now, this is what I've been wanting you to do, this, this … |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.71 | Ross | Come on Person B, you're not going to let all this get in the way are you? We're finally m… |
| s03_e19_c06_u001 | Ross | 0.58 | Monica | 0.73 | Monica | Y'know Person B, I'm gonna miss this apartment. It was my first big place, it was the plac… |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.47 | Monica | Yeah Person B. You're the gift. I got you from the hospital. |
| s03_e19_c06_u001 | Ross | 0.53 | Monica | 0.35 | Monica | Okay Person B, just listen to me. Person D has already given us an offer we can't refuse. … |
| s03_e19_c06_u001 | Ross | 0.41 | Monica | 0.71 | Monica | Okay. All right. Give me the freaking mug!! |
| s03_e19_c06_u001 | Ross | 0.47 | Monica | 0.82 | Monica | Okay Person B, come on, I bought this mug for your new job, it has your name on it. Beside… |
| s03_e19_c06_u001 | Ross | 0.47 | Monica | 0.62 | Monica | Stop calling him petty!! Stop calling anybody petty!!! We have got to get over Person D!! … |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.59 | Monica | Y'know, Person B was right. You do not want me back. You just want to make it so I don't w… |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.78 | Monica | All right, Person B! I know you're in there! Answer me! Why did you throw me over for that… |
| s03_e19_c06_u001 | Ross | 0.50 | Monica | 0.56 | Monica | Person B! We have to tell Person C that he's the father. He's not gonna be happy. He might… |
| s03_e19_c06_u001 | Ross | 0.32 | Monica | 0.53 | Monica | Small... Small... Why is it, that when we talk, you stop listening to me? |
| s03_e19_c06_u001 | Ross | 0.47 | Monica | 0.78 | Ross | Y'know what Person B? Just forget it. Just forget the whole thing. Forget the baby shower.… |
| s03_e21_c08_u001 | Ross | 0.68 | Monica | 0.87 | Ross | Oww!! Person C just kicked my head in. Why is it not working?! Oh, honey, sweetie... Oww!!… |
| s03_e21_c08_u001 | Ross | 0.59 | Monica | 0.71 | Monica | Owowow! Person B? Why don't you get your coat and just sit by the door? |
| s03_e21_c08_u001 | Ross | 0.55 | Monica | 0.83 | Monica | Come on Person B, please. I know it's hard, but I think if we just give it a minute... |
| s03_e21_c08_u001 | Ross | 0.29 | Monica | 0.87 | Monica | Ow ow oow!! Okay, honey, it's okay, come here... |
| s03_e21_c08_u001 | Ross | 0.80 | Monica | 0.44 | Monica | All right Person B. All right. Let's say I do this. Do you really think it's gonna make an… |
| s03_e21_c08_u001 | Ross | 0.59 | Monica | 0.27 | Monica | Look Person B. This is important. These are important. Now if I could just... Oof! Wait. W… |
| s03_e21_c08_u001 | Ross | 0.53 | Monica | 0.65 | Monica | Look Person B. The last time I didn't go to work because I had a little problem with my kn… |
| s03_e21_c08_u001 | Ross | 0.20 | Monica | 0.65 | Monica | Wait-wait Person B. Y'know what? I don't know where this is coming from. Yours hands are j… |
| s03_e21_c08_u001 | Ross | 0.56 | Monica | 0.77 | Monica | Well Person B, if you insist. All right, how about this little number? How does that look? |
| s03_e21_c09_u001 | Ross | 0.48 | Monica | 0.68 | Monica | Y' know what? Person B's right. We are not having twins. This is ridiculous. Let's just go… |
| s03_e21_c09_u001 | Ross | 0.61 | Monica | 0.59 | Monica | Okay. Okay. Y'see-ohh. It's a little hard when he's in there. |
| s03_e21_c09_u001 | Ross | 0.44 | Monica | 0.80 | Ross | Okay. Okay. Here we go. Aaah... Okay... Okay. Almost got it. All right, here comes the las… |
| s03_e21_c09_u001 | Ross | 0.44 | Monica | 0.56 | Monica | Okay. Okay. Person B. It's not rocket surgery. I don't need to see your hand. |
| s03_e21_c09_u001 | Ross | 0.31 | Monica | 0.87 | Monica | Oh Person B, I'm soooo sorry. Okay. Do you know if they have any kind of cleaner in this b… |
| s03_e21_c09_u001 | Ross | 0.48 | Monica | 0.62 | Monica | Yep. And now, Person B, I want you to just gently press down. Gently press down... Yep... … |
| s03_e21_c09_u001 | Ross | 0.53 | Monica | 0.65 | Monica | Oh Person B! You are going to be such a good father! Just, you know, watch out for the lit… |
| s03_e21_c09_u001 | Ross | 0.41 | Monica | 0.62 | Monica | Okay Person B. All right. Here we go. This is how you get your hair wet. |
| s03_e21_c09_u001 | Ross | 0.24 | Monica | 0.47 | Monica | Okay. Now make it-okay. Now-make it even. |
| s03_e21_c09_u001 | Ross | 0.62 | Monica | 0.59 | Monica | And I didn't want to tell you but y'knew I had this... umm, lunch with Person D today. |
| s03_e21_c09_u001 | Ross | 0.36 | Monica | 0.91 | Monica | Person B, stop that! Stop that! We've already done it three times, come on Person B give m… |
| s03_e21_c09_u001 | Ross | 0.34 | Monica | 0.38 | Monica | Blow. It. Blow blow. Blooooww. |
| s03_e25_c05_u001 | Ross | 0.53 | Monica | 0.80 | Monica | Y'know what honey? Why don't you go wait for me in the bedroom. This is gonna take five mi… |
| s03_e25_c05_u001 | Ross | 0.53 | Monica | 0.73 | Ross | All right Person B! Come on! I know you can do it! Let's goooo! |
| s03_e25_c05_u001 | Ross | 0.18 | Monica | 0.44 | Monica | Come on Person B, just once. Just give me a little something here. Ooh! Okay! I got it! I … |
| s03_e25_c05_u001 | Ross | 0.65 | Monica | 0.82 | Ross | Wait Person B... Oh! I'm so sorry! Are you okay? |
| s03_e25_c05_u001 | Ross | 0.42 | Monica | 0.56 | Monica | All right Person B, you're not drunk. How many fingers am I holding up? |
| s04_e01_c01_u001 | Ross | 0.68 | Monica | 0.82 | Monica | Person B? Honey, I just had this dream. It was us. It's the first time I've thought about … |
| s04_e01_c01_u001 | Ross | 0.47 | Monica | 0.65 | Monica | Wait! Person B! Wait! Before you go! I think I'm gonna get drunk and have sex with Person … |
| s04_e01_c01_u001 | Ross | 0.65 | Monica | 0.78 | Monica | Whoa!! Wait a minute!! Honey, you're the one who's breaking it off. Why should you have to… |
| s04_e01_c01_u001 | Ross | 0.41 | Monica | 0.56 | Monica | Person B!! Person C is waiting for us at Person E!! Come on!! We're gonna be late!! |
| s04_e01_c01_u001 | Ross | 0.55 | Monica | 0.20 | Monica | Person B: What are you doing? Come on Person A, don't leave me hanging. You know I love it… |
| s04_e05_c12_u001 | Ross | 0.47 | Monica | 0.53 | Monica | Wait. What's going on? Are you-are you and Person C having a baby? |
| s04_e05_c12_u001 | Ross | 0.59 | Monica | 0.59 | Monica | All right Person B, you're just trying to keep this up so you don't have to see Person D n… |
| s04_e21_c06_u001 | Ross | 0.56 | Monica | 0.62 | Monica | Person B? Y'know I think this whole Person D thing is a bad idea. I mean, I don't wanna se… |
| s04_e21_c06_u001 | Ross | 0.76 | Monica | 0.87 | Monica | Person B! Why aren't you at work? I told you that I don't want you calling in sick anymore… |
| s04_e21_c06_u001 | Ross | 0.59 | Monica | 0.59 | Ross | Okay. Okay. You are holding Person B. Okay? Okay. |
| s04_e21_c14_u001 | Ross | 0.76 | Monica | 0.83 | Monica | Y'know Person B, the fact that you're even having this debate, I think it's pretty obvious… |
| s04_e21_c14_u001 | Ross | 0.47 | Monica | 0.82 | Monica | Y'know what honey, why don' want you to invite her over for coffee tomorrow afternoon and … |
| s04_e21_c14_u001 | Ross | 0.61 | Monica | 0.59 | Monica | Person B, I don' t know what you' re getting yourself into, but you better hang on tight, … |
| s04_e23_c02_u001 | Ross | 0.29 | Monica | 0.53 | Monica | Uh-hmm. It's weird. I mean, y'know, not even the tiniest of us has left the nest yet. |
| s04_e23_c02_u001 | Ross | 0.68 | Monica | 0.76 | Monica | Come on Person B, it's only five weeks, y'know? By that time, I'll barely even remember hi… |
| s04_e23_c02_u001 | Ross | 0.68 | Monica | 0.53 | Monica | Come Person B and Person C's anniversary party? You really think they want me to come? |
| s04_e23_c02_u001 | Ross | 0.56 | Monica | 0.53 | Monica | Have fun!! Okay honey... Hey!! Wait!! Fun!! |
| s04_e23_c02_u001 | Ross | 0.87 | Monica | 0.78 | Monica | One, honey, it is against company policy. Two, if I were to take a day off for every time … |
| s04_e24_c19_u001 | Ross | 0.59 | Monica | 0.78 | Monica | Hi! How's Person D? What're you guys doing here? We were just passing by. We weren't follo… |
| s04_e24_c19_u001 | Ross | 0.50 | Monica | 0.87 | Monica | Oh Person B. Oh Person D. Come on. Let's just go to the coffee house and commiserate toget… |
| s04_e24_c19_u001 | Ross | 0.59 | Monica | 0.72 | Monica | Person B! Why do you still have my answering machine? |
| s05_e01_c08_u001 | Ross | 0.82 | Monica | 0.87 | Monica | Person B! There you are! Oh Person B, I have to tell you. I just had such a scary dream ab… |
| s05_e01_c08_u001 | Ross | 0.61 | Monica | 0.71 | Monica | Hi! Hi! I just got my first paycheck from Person D's! Isn't it exciting? Look at me! I am … |
| s05_e01_c08_u001 | Ross | 0.62 | Monica | 0.74 | Ross | Person B! How are you? Do you have a few minutes to chat? |
| s05_e01_c08_u001 | Ross | 0.47 | Monica | 0.59 | Monica | Okay Person B, I know this is hard, but maybe it's time to face the fact that she may neve… |
| s05_e01_c08_u001 | Ross | 0.61 | Monica | 0.71 | Monica | Alright, Person A! Come on, smile. You're having a baby. It's supposed to be a happy time.… |
| s05_e01_c08_u001 | Ross | 0.53 | Monica | 0.82 | Monica | Okay Person B, y'know if you're just gonna sit there feeling bad for yourself, I'd feel a … |
| s05_e01_c08_u001 | Ross | 0.68 | Monica | 0.47 | Monica | Wait-wait-wait!! Okay, here's what we do. We're gonna go to the wedding. All right? And th… |
| s05_e01_c08_u001 | Ross | 0.59 | Monica | 0.65 | Monica | Why don't you just forget about Person D, and just, just come with me to the party, alrigh… |
| s05_e01_c08_u001 | Ross | 0.80 | Monica | 0.78 | Monica | Come on Person B, this is what I do, this what I recommend. Just go. It'll be good for you… |
| s05_e01_c08_u001 | Ross | 0.61 | Monica | 0.68 | Monica | Oh Person B! I forgot there's a Person D dinner tonight! And they all want to meet your wi… |
| s05_e01_c08_u001 | Ross | 0.50 | Monica | 0.56 | Monica | Come on Person B, why do you have to make everything so hard? Look, we just want to help. … |
| s05_e01_c08_u001 | Ross | 0.55 | Monica | 0.62 | Monica | Wait Person B! It's me! Why not?! What do you say? Why not?!! |
| s05_e01_c08_u001 | Ross | 0.55 | Monica | 0.73 | Monica | Y'know, Person B, this is really a wonderful opportunity for you! You're gonna be working … |
| s05_e01_c08_u001 | Ross | 0.53 | Monica | 0.80 | Monica | I'm serious Person B! We just had a baby. We have everything we need. It's time to stop ac… |
| s05_e01_c08_u001 | Ross | 0.67 | Monica | 0.88 | Monica | Person B, sweetie, this is not what I wanted. This is a disaster. We had the perfect weddi… |
| s05_e01_c08_u001 | Ross | 0.82 | Monica | 0.73 | Monica | Person B, you're gonna think it's weird if you see me twice in one day, okay? This is supp… |
| s05_e01_c08_u001 | Ross | 0.56 | Monica | 0.62 | Monica | Come on Person B, you know we're gonna go through all that stuff with Person D again. We s… |
| s05_e01_c08_u001 | Ross | 0.71 | Ross | 0.82 | Monica | Wait Person B, I'm sorry, I know that I uh, I kinda promised you I wouldn't do this, but I… |
| s05_e01_c08_u001 | Ross | 0.55 | Monica | 0.83 | Monica | Wait Person B. I. What am I doing? Oh God, you are getting married!! |
| s05_e01_c08_u001 | Ross | 0.52 | Monica | 0.78 | Ross | Okay! Okay! Come on Person B, you're just gonna have to go! Go! Go!!! |
| s05_e01_c08_u001 | Ross | 0.55 | Monica | 0.47 | Monica | Wait. Wait. Stop. I'm-I'm naked under this coat. What is this? What is going on here? |
| s05_e01_c08_u001 | Ross | 0.64 | Monica | 0.76 | Monica | Wait. Wait. Person B. Y'know what? Let's not go. I think I forgot something too. |
| s05_e01_c08_u001 | Ross | 0.62 | Monica | 0.59 | Monica | Wait-wait. Okay. We're not gonna wait. Let's go. Come on. You're gonna have to excuse us. … |
| s05_e05_c06_u001 | Ross | 0.50 | Monica | 0.95 | Monica | Person B, honey, y'know that little place in Paris I keep telling you about? Oh, just wait… |
| s05_e05_c06_u001 | Ross | 0.59 | Monica | 0.85 | Monica | Okay, Person B, I know that I kinda said that but if you're not gonna believe me when I sa… |
| s05_e05_c06_u001 | Ross | 0.56 | Monica | 0.80 | Monica | All right Person B, I know you're mad at me but stop trying to make me feel bad for what I… |
| s05_e05_c06_u001 | Ross | 0.78 | Monica | 0.80 | Monica | Okay Person B. Come on. Do we really want Person D coming between us? We were just startin… |
| s05_e05_c06_u001 | Ross | 0.76 | Monica | 0.85 | Monica | Y'know Person B, I'm really trying here, but it's really hard when every time I think I've… |
| s05_e05_c06_u001 | Ross | 0.71 | Ross | 0.76 | Monica | Come on Person B! We're not doing anything! We don't even have to kiss! Please, Person B. … |
| s05_e05_c06_u001 | Ross | 0.47 | Monica | 0.32 | Monica | Just hold this for me okay? All right. See, this is my little secret place and when I touc… |
| s05_e05_c06_u001 | Ross | 0.50 | Monica | 0.89 | Monica | Oh Person B, please. Every time I come home to your little love nest, I feel like I'm walk… |
| s05_e21_c04_u001 | Ross | 0.28 | Monica | 0.80 | Monica | Wait Person B, I'm gonna need you to hold this. Y'know what? Just hold it all. |
| s05_e21_c04_u001 | Ross | 0.64 | Monica | 0.52 | Monica | What are you doing here? I thought you had that meeting. |
| s06_e05_c04_u001 | Ross | 0.59 | Monica | 0.62 | Monica | Okay Person B... We do not want you to do that. All right? We-we don't want you losing the… |
| s06_e05_c04_u001 | Ross | 0.48 | Monica | 0.78 | Monica | Wait Person B, before you go could you just please help me out here? Okay? I know I've bee… |
| s06_e05_c04_u001 | Ross | 0.32 | Monica | 0.83 | Monica | Person B! I was making him jealous! That's why I made him jealous and then I gave him a ch… |
| s06_e05_c04_u001 | Ross | 0.94 | Monica | 0.38 | Monica | Two failed marraiges!! How many times have you been married? How many?! |
| s06_e05_c04_u001 | Ross | 0.80 | Monica | 0.82 | Monica | Person B!! Y' know what? Y' Know what? This is ridiculous! We are all adults here! Person … |
| s06_e05_c10_u001 | Ross | 0.58 | Monica | 0.76 | Monica | This is Person D's fault! He was doing his stupid law thing and then he had to go do his s… |
| s06_e13_c08_u001 | Ross | 0.82 | Monica | 0.82 | Monica | Person C! Come on! I got these in my dressing room! Y'know you said they were uncomfortabl… |
| s06_e13_c08_u001 | Ross | 0.67 | Monica | 0.95 | Monica | Person B, honey, I'm just having a little trouble finding my bra. Y'know, it's kind of har… |
| s06_e13_c08_u001 | Ross | 0.62 | Monica | 0.82 | Monica | Person B! Hi! Hi honey! How'd the date go? Hey, you brought him back here. Huh. Was he any… |
| s06_e13_c08_u001 | Ross | 0.61 | Monica | 0.79 | Ross | Person B!! You're here!! Hi! We're on a date!! |
| s07_e06_c08_u001 | Ross | 0.83 | Monica | 0.32 | Monica | I don't have a maid of honors speech. Come on Person D, isn't this supposed to be about me… |
| s07_e06_c08_u001 | Ross | 0.59 | Ross | 0.94 | Monica | Wait, Person B, honey, wait. We haven' t even gotten our presents together. There's no tab… |
| s07_e14_c09_u001 | Ross | 0.50 | Monica | 0.59 | Monica | Y'know... kinda old. Hey, Person B, y'know what I've decided to do? I'm gonna go out with … |
| s07_e14_c09_u001 | Ross | 0.68 | Monica | 0.59 | Monica | Hey Person B! You're not bummed that I got all the attention and gifts are you? |
| s07_e16_c05_u001 | Ross | 0.41 | Monica | 0.62 | Monica | Why Person B and I didn't get married today? You know I wanted that. |
| s07_e16_c05_u001 | Ross | 0.56 | Monica | 0.35 | Monica | Uh. All right. What is this trick? Because, y'know, I'm kinda in charge here. |
| s07_e16_c05_u001 | Ross | 0.65 | Monica | 0.82 | Monica | Ok. Person B. I'm telling you. I am not changing the sheets. |
| s07_e16_c05_u001 | Ross | 0.73 | Monica | 0.65 | Monica | Ok Person B, come on. It was just a little joke! Everybody does it! And it's not like we'r… |
| s07_e16_c05_u001 | Ross | 0.53 | Monica | 0.87 | Monica | Oh Person B honey, of course we didn't teach him everything right. We didn' t teach him ho… |
| s07_e16_c10_u001 | Ross | 0.27 | Monica | 0.68 | Monica | Person B, I brought you guys some dinner. Hey Mon, you're not eating alone, right? |
| s07_e16_c10_u001 | Ross | 0.56 | Monica | 0.92 | Monica | Person B, honey, it's me. Look at my watch. It's 12 o'clock. Do you see two hands? |
| s07_e16_c10_u001 | Ross | 0.48 | Monica | 0.91 | Monica | Listen Person B, I really don't see how that is any of your business. I am a grown woman, … |
| s07_e16_c10_u001 | Ross | 0.45 | Monica | 0.87 | Monica | Person B honey, you don't have to scream. That is just a little spiderweb, ok? Ok? Nothing… |
| s07_e16_c10_u001 | Ross | 0.73 | Monica | 0.65 | Monica | Honey, it is. I know it's there. It's a line. I'm just not seeing it. I think I've seen it… |
| s07_e16_c10_u001 | Ross | 0.24 | Monica | 0.53 | Monica | Or Person D who goes to school with the wrong name tag. Come on Person E, you are going to… |
| s07_e16_c10_u001 | Ross | 0.41 | Monica | 0.65 | Monica | Or, Person B! Why can't we make him some pants?! This is not fair! This is soooo... Oh! Wa… |
| s07_e16_c10_u001 | Ross | 0.18 | Monica | 0.62 | Monica | Or Carol... Is this about Person C? You're still mad at me because I told Person D about t… |
| s07_e16_c12_u001 | Ross | 0.31 | Monica | 0.41 | Monica | Person C's at the deli, I got a little overcharged for my pastrami. Just sit down! Oh! Her… |
| s07_e16_c12_u001 | Ross | 0.88 | Monica | 0.59 | Monica | Person B I've told you a million times, call me Fun Aunt when I'mmm naked. |
| s07_e16_c12_u001 | Ross | 0.18 | Monica | 0.32 | Monica | Hey Person B, I got your message. How's the head? |
| s07_e16_c12_u001 | Ross | 0.71 | Monica | 0.50 | Monica | Look Person B, he thinks his secretary stole something. This could be very bad for him. Ok… |
| s07_e16_c12_u001 | Ross | 0.62 | Monica | 0.88 | Ross | Wait! Oh God. Person C, wait! Please. Come on, Person C. Look at me. Come back. |
| s07_e16_c12_u001 | Ross | 0.71 | Ross | 0.53 | Monica | Wait Person B! Come on! Do you really want to go out with a guy that is such a baby? Who's… |
| s07_e22_c15_u001 | Ross | 0.59 | Monica | 0.56 | Monica | What did he say, why do you have to make him say it twice? |
| s07_e22_c15_u001 | Ross | 0.38 | Monica | 0.50 | Monica | What do you wanna bet he just wants his ring back? Come on Person B, please give it back. … |
| s08_e03_c06_u001 | Ross | 0.69 | Monica | 0.56 | Monica | I'm having a wonderful time at this party. I've eaten 27 deviled eggs, and I think I might… |
| s08_e03_c06_u001 | Ross | 0.48 | Monica | 0.85 | Monica | All right Person B, let's not play games. We've been living together for two months and th… |
| s08_e03_c06_u001 | Ross | 0.56 | Monica | 0.71 | Monica | I'm sorry Person B, but I actually came in here to return these. See, after what happened … |
| s08_e03_c06_u001 | Ross | 0.58 | Monica | 0.71 | Monica | Okay Person B. You said you didn't want this to get in the way of our friendship. So Perso… |
| s08_e03_c06_u001 | Ross | 0.62 | Monica | 0.62 | Monica | What? What? Wait. Are you asking me out? Because I-I-I don' know. Y'know, it took a lot of… |
| s08_e03_c06_u001 | Ross | 0.73 | Monica | 0.71 | Monica | Okay. Person B is right. We should not be doing this anymore. It's too hard. It hurts too … |
| s08_e03_c06_u001 | Ross | 0.35 | Ross | 0.35 | Monica | Y'see Person B, I still love you. And it'll be so much easier for me to get over you if I … |
| s08_e04_c06_u001 | Ross | 0.67 | Monica | 0.76 | Monica | Honey, I'm gonna be late getting home. All right? Y'know what that means, doesn't it? Oh w… |
| s08_e04_c06_u001 | Ross | 0.52 | Monica | 0.91 | Monica | Oh Person B, honey! I was just, uh... I was looking for an apartment and this little place… |
| s08_e04_c07_u001 | Ross | 0.36 | Monica | 0.41 | Monica | Come on Person B. It'll be like we're getting back at Person D for sending us all those le… |
| s08_e04_c07_u001 | Ross | 0.24 | Monica | 0.22 | Monica | I said I wanna SEE it. All right. Just lay it on the table. Now I'm looking at it. Now it'… |
| s08_e04_c07_u001 | Ross | 0.59 | Monica | 0.27 | Monica | I don;t want them to see me giving myself a haircut for my sake. Come on Person B, this is… |
| s08_e04_c07_u001 | Ross | 0.41 | Monica | 0.41 | Monica | Person B... Look, this is just how men are, okay? We're not going to be able to change tha… |
| s08_e14_c07_u001 | Ross | 0.59 | Monica | 0.92 | Monica | Person B, honey there is no us. There's you and there's Person D. And that's it. |
| s08_e14_c07_u001 | Ross | 0.53 | Monica | 0.80 | Monica | Person B, it's Person D, come on, I know we're not technically dating, but y'know, there's… |
| s08_e14_c07_u001 | Ross | 0.50 | Monica | 0.82 | Ross | Oh Person B. Come on. Come here. It's Person A... |
| s08_e14_c07_u001 | Ross | 0.32 | Monica | 0.78 | Ross | All right Person B. Y'know that thing between us where we're not together but we've been a… |
| s08_e18_c04_u001 | Ross | 0.18 | Monica | 0.83 | Monica | What I just told you, Person C is coming over, so I'm straightening up. Oh, it's all right… |
| s08_e18_c04_u001 | Ross | 0.69 | Monica | 0.59 | Monica | Oooh maybe my groom was a guy. Ooah maybe I got married at all. Honey please, we do this e… |
| s08_e22_c07_u001 | Ross | 0.50 | Monica | 0.76 | Monica | That Person D thing, that you went to his office. Y'know how I thought it was kinda weird.… |
| s08_e22_c07_u001 | Ross | 0.48 | Monica | 0.83 | Monica | Person B says he's just not ready to get back together, honey. What does that mean? Are we… |
| s08_e22_c07_u001 | Ross | 0.48 | Monica | 0.56 | Monica | Did you feel any of that? Y'know, that thing you have for her? Because I think I might be … |
| s08_e22_c07_u001 | Ross | 0.59 | Monica | 0.78 | Monica | Person B, what is that? Oh, it's like a giant feather duster. It's not even a mop. What is… |
| s08_e22_c07_u001 | Ross | 0.53 | Monica | 0.59 | Monica | Uh-huh. Person B. Now that Person E is here. Do you feel like you're losing me? |
| s08_e22_c07_u001 | Ross | 0.67 | Monica | 0.50 | Monica | Look Person B... Okay? This is you! This is y'know, this is you. Now, if you can't deal...… |
| s09_e05_c12_u000 | Ross | 0.38 | Monica | 0.24 | Monica | Is this why you sent me to Paris? Was there a secret message in my plane ticket that I cou… |
| s09_e05_c12_u000 | Ross | 0.53 | Monica | 0.41 | Ross | Ooh-oh-ooh. Spit up...Ooh-uh-uh. Sorry, Person C. |
| s09_e07_c04_u000 | Ross | 0.78 | Monica | 0.32 | Monica | Where are Person B's friends? I thought they were gonna hang out here. |
| s09_e07_c04_u000 | Ross | 0.76 | Monica | 0.62 | Monica | Person B. Listen Person B, I know you're not ready to hear this yet, but Person D and I-we… |
| s09_e07_c04_u000 | Ross | 0.68 | Monica | 0.56 | Monica | All right Person B. We both know why you're laughing. This is your chance. Just admit you'… |
| s09_e07_c04_u000 | Ross | 0.38 | Monica | 0.44 | Monica | Person B: Hey Person A, there's something I need to tell you about Person D. You want to k… |
| s09_e07_c04_u000 | Ross | 0.73 | Monica | 0.59 | Monica | Now Person B, why do you tell me these things? Why do you keep telling me these lies? Why … |
| s09_e07_c09_u000 | Ross | 0.73 | Monica | 0.85 | Monica | Come on Person B honey we gotta get going, Person D's gonna be up any minute. |
| s09_e07_c09_u000 | Ross | 0.68 | Ross | 0.88 | Ross | Oh honey, you've done it before. You've got it down. Just kind of... Oh... Oh wait... Wait… |
| s09_e07_c09_u000 | Ross | 0.22 | Monica | 0.68 | Monica | Come on Person B, give us one more. Just one more time. We won't tell. One more time... Co… |
| s09_e07_c13_u000 | Ross | 0.44 | Monica | 0.65 | Monica | Wait Person B, are you sure this is about the interview? The last time I heard of you talk… |
| s09_e07_c13_u000 | Ross | 0.27 | Monica | 0.22 | Monica | Who's ready for some wet n' wild roller coaster fun? |
| s09_e07_c13_u000 | Ross | 0.27 | Monica | 0.27 | Monica | fellas... you're getting married. |
| s09_e07_c13_u000 | Ross | 0.35 | Monica | 0.38 | Monica | So fellers, has your girl got the... Y'know what? Just give me that. |
| s09_e07_c13_u000 | Ross | 0.32 | Monica | 0.44 | Monica | All right Person B, time to get naked. Are you excited? |
| s09_e07_c13_u000 | Ross | 0.32 | Monica | 0.71 | Ross | I do not have to shake it Person B shakes it for me. Look at that, look at that. All right… |
| s09_e07_c13_u000 | Ross | 0.13 | Monica | 0.56 | Monica | Person B, there's no music. I don't want to be the only one shaking my butt. |
| s09_e08_c01_u000 | Ross | 0.44 | Monica | 0.89 | Ross | Oh Person B... Oh Person E... Oh I don' wanna lose my job... Oh please... Oh God... |
| s09_e08_c01_u000 | Ross | 0.12 | Monica | 0.88 | Monica | Person B! Come on, honey, this is important. We have to decide whether or not we're going … |
| s09_e08_c01_u000 | Ross | 0.76 | Monica | 0.89 | Monica | Ok Person B, I really do not want her at our table. I mean you do realize that she is stil… |
| s09_e08_c01_u000 | Ross | 0.65 | Monica | 0.12 | Monica | Look I was hoping you could watch Emma while I do that. Person B is coming by here at 10 o… |
| s09_e22_c02_u000 | Ross | 0.65 | Monica | 0.56 | Monica | Come on Person B, we're waiting for you! Let's go to the museum! |
| s10_e04_c02_u000 | Ross | 0.47 | Monica | 0.38 | Monica | Hey Person B, we were just having a little talk with Person E here. And I was wondering wh… |
| s10_e04_c02_u000 | Ross | 0.39 | Monica | 0.18 | Monica | She's umm...she's with Person F. I told her about Person D and I thought she should have s… |
| s10_e04_c03_u000 | Ross | 0.50 | Monica | 0.71 | Monica | Come on Person B, you can't be mad at me. I told you I had to go see Person D. |
| s10_e04_c03_u000 | Ross | 0.41 | Monica | 0.68 | Monica | And, Person B's going to be here any minute. I think you should go downstairs and hide. Oh… |
| s10_e04_c03_u000 | Ross | 0.65 | Monica | 0.53 | Monica | What are you guys doing here? I thought you had work. |
| s10_e04_c03_u000 | Ross | 0.82 | Monica | 0.73 | Monica | All right Person B, come on, this does not require 2 people. Just tell them you want a bak… |
| s10_e04_c03_u000 | Ross | 0.77 | Monica | 0.80 | Monica | Wait honey, we've still got a little shopping left. Just let me grab some gum for Person E… |
| s10_e04_c03_u000 | Ross | 0.38 | Monica | 0.82 | Monica | Ooh! God!! Okay, sweetie, we've gotta go. The lady said she's calling the cops. |
| s10_e04_c03_u000 | Ross | 0.41 | Monica | 0.47 | Monica | And she's crying. Oooh! C'mere baby... |
| s10_e04_c03_u000 | Ross | 0.35 | Monica | 0.78 | Monica | Ooh Person B, did you see where I spilled the coffee? There's like an inch of space betwee… |
| s10_e04_c03_u000 | Ross | 0.73 | Monica | 0.82 | Monica | Oh Person B, would you just look at the picture? This is what the baby sees. And she looks… |
| s10_e04_c03_u000 | Ross | 0.58 | Monica | 0.89 | Monica | Oh Person B, I am sorry. I just feel so helpless here. The diaper changing, the feeding. E… |
| s10_e04_c03_u000 | Ross | 0.52 | Monica | 0.47 | Monica | Hey! We-we-we just wanted to ask you something. Uh, Phoebe is really getting big. Y'know, … |
| s10_e04_c03_u000 | Ross | 0.53 | Monica | 0.50 | Monica | Person C. This is Person E. He's a bakery. See how he's wearing an apron. |
| s10_e04_c03_u000 | Ross | 0.41 | Monica | 0.87 | Monica | Oh Person B, please! We're not having that child tested for anything okay? All right? She'… |
| s10_e04_c03_u000 | Ross | 0.78 | Monica | 0.83 | Monica | Oh Person B, honey, you're gonna be a great dad, ya know? Hey, speaking of, how's your lit… |
| s10_e04_c04_u000 | Ross | 0.61 | Monica | 0.44 | Monica | Okay. I think so. Are you sure you want me to go through with this? I mean, I'm not gonna … |
| s10_e04_c04_u000 | Ross | 0.83 | Monica | 0.71 | Ross | Okay. Okay Person B, you're doing really good. Just remember to keep breathing. |
| s10_e09_c02_u000 | Ross | 0.82 | Monica | 0.32 | Monica | I'm just... I've got some coffee here. For you. Just... to help you relax. And loosen up. … |
| s10_e09_c02_u000 | Ross | 0.68 | Monica | 0.38 | Monica | Come on Person B, this is an important job interview. We're not just shopping for a new ou… |
| s10_e09_c02_u000 | Ross | 0.53 | Monica | 0.80 | Monica | Oh Person B! I was just coming to see you. I have your present. Do you have a minute? |
| s10_e09_c02_u000 | Ross | 0.80 | Monica | 0.89 | Monica | Oh Person B honey, I'm just kidding. This looks great. You're just not gonna have any boyf… |
| s10_e09_c05_u000 | Ross | 0.89 | Monica | 0.53 | Monica | Come on Person B, you know you can totally wear this. It's a great suit. And y'know, I kin… |
| s10_e09_c05_u000 | Ross | 0.50 | Monica | 0.88 | Monica | Person B, I love you, I do. But you have got to understand, when you go into a boutique, i… |
| s10_e09_c05_u000 | Ross | 0.83 | Monica | 0.87 | Monica | All right Person B, you know what? I've got news for you. I don't want your apartment! I l… |
| s10_e09_c05_u000 | Ross | 0.35 | Monica | 0.85 | Monica | Wait honey, please, give me another chance, okay? Okay? Give me another shot! Come back to… |
| s10_e09_c05_u000 | Ross | 0.59 | Monica | 0.83 | Monica | Yes Person B, please! For God's sake I wanna help you out here! Do you have to be so uptig… |
| s10_e09_c05_u000 | Ross | 0.59 | Monica | 0.27 | Monica | Yes. Wear these pants and she will want to get into yours. |
| s10_e10_c05_u000 | Ross | 0.68 | Monica | 0.44 | Monica | This place is a dump. Come on Person B. Let's get out of here. We gotta go to work. |
| s10_e10_c05_u000 | Ross | 0.73 | Monica | 0.83 | Monica | Come on Person B, come on!! Look at us! We both know what you do all day is not changing a… |
| s10_e10_c05_u000 | Ross | 0.27 | Monica | 0.93 | Monica | Person B, honey, we know that, I'm just helping him to feel more comfortable with his new … |
| s10_e10_c05_u000 | Ross | 0.80 | Monica | 0.35 | Monica | Wait-wait-wait! I'm losing all my money! How much am I down? |
| s10_e12_c05_u000 | Ross | 0.44 | Monica | 0.56 | Monica | Wait... You've changed your mind? Ok... What... What am I doing? |
| s10_e12_c05_u000 | Ross | 0.83 | Monica | 0.73 | Monica | Come on Person B! It's just one night! We've been living together for years! Just once we … |
| s10_e12_c05_u000 | Ross | 0.72 | Monica | 0.82 | Ross | Ok. Y'know what? You were right. I don't want to watch Person E marry Person D. I want to … |
| s10_e12_c05_u000 | Ross | 0.56 | Monica | 0.78 | Monica | All right Person B, stop trying to steal my wedding! I picked Person D and I am not changi… |
| s10_e13_c04_u000 | Ross | 0.56 | Monica | 0.89 | Monica | Oh Person B, honey, did it really have to be like this? We went to high school together! I… |
| s10_e15_c01_u000 | Ross | 0.15 | Monica | 0.71 | Monica | Person B, he is offering us a chance to get married again. We're gonna be a family again. … |
| s10_e15_c01_u000 | Ross | 0.69 | Monica | 0.29 | Monica | I'm not sure I want to be a doctor if I've got to go into work every day and pretend I don… |
| s10_e15_c01_u000 | Ross | 0.56 | Monica | 0.76 | Monica | And Person D, what are you doing here? I thought he fired you? |
| s10_e15_c01_u000 | Ross | 0.47 | Monica | 0.65 | Monica | I'm sure Person B, I've already told you about ten times! Just get the apartment ready, al… |
| s10_e15_c12_u000 | Ross | 0.59 | Monica | 0.62 | Ross | Hi Person B, how's uh... how're you? Uh... How're... the people? |
| s10_e15_c12_u000 | Ross | 0.62 | Monica | 0.78 | Monica | I went on a date with Person D, and you know how Person D's really rich? Well, he took me … |
| s10_e15_c12_u000 | Ross | 0.59 | Monica | 0.83 | Monica | I said yes! Look Person B, honey we're gonna get our apartment back, aren't we? |
| s10_e15_c12_u000 | Ross | 0.68 | Monica | 0.76 | Monica | Person B. Please. Please, I'm begging you. This is not about money. All right? It's about … |
| s10_e15_c12_u000 | Ross | 0.47 | Monica | 0.53 | Ross | Look Person B, I know what I'm doing. I have a degree in education. I write curriculum for… |
| s10_e15_c12_u000 | Ross | 0.82 | Monica | 0.78 | Monica | Person B, I don't want you to think that I'm just doing this because it's easier. I am rea… |
| s10_e15_c12_u000 | Ross | 0.65 | Monica | 0.71 | Ross | Person B, I am scared. Okay? Scared of the unknown. Scared that I'll be unhappy and I'l ju… |
| s10_e15_c12_u000 | Ross | 0.58 | Monica | 0.47 | Monica | Person B: Listen, I don't wanna see you run away from something because you're scared. I t… |
| s10_e15_c12_u000 | Ross | 0.45 | Monica | 0.85 | Monica | Wait Person B, I... I just don't think I'll be able to leave the girls. And, and, you. I-d… |
| s10_e15_c12_u000 | Ross | 0.65 | Monica | 0.80 | Monica | Wait Person B... Before I say yes... Are you sure that's not... just... you being nice? |
| s10_e15_c12_u000 | Ross | 0.65 | Monica | 0.83 | Monica | But Person B, I thought you wanted me to go... You know, for us. For you and me. |
| s10_e15_c12_u000 | Ross | 0.68 | Monica | 0.71 | Monica | Y'know... Person B, why is this all of a sudden so hard for you? Is everything okay with y… |
| s10_e15_c12_u000 | Ross | 0.74 | Monica | 0.76 | Monica | Wait Person B. Before I go... Do you think there's any chance Person C and I could work th… |
| s10_e16_c11_u000 | Ross | 0.58 | Monica | 0.59 | Ross | I said it was bad timing, Person B. I didn't say the person I was doing it with was Person… |
| s10_e16_c11_u000 | Ross | 0.62 | Monica | 0.56 | Monica | Look Person B, I-I am sorry about everything, but if I didn't know that this was going to … |
| s10_e17_c02_u000 | Ross | 0.50 | Monica | 0.73 | Monica | Look Person B, I'm sorry about you and Person D. But Person E told me that I should stop s… |
| s10_e17_c02_u000 | Ross | 0.22 | Monica | 0.76 | Monica | And Person B's sister was amazing... Look honey, just because you were dreaming about me d… |
| s10_e17_c02_u000 | Ross | 0.53 | Monica | 0.65 | Monica | Come on Person B. Let's just stop pretending that this is anything other than what it is. … |
| s10_e17_c02_u000 | Ross | 0.61 | Monica | 0.76 | Monica | Shh... Person B. Please. Put it away. Just for a minute. Please... |
| s10_e17_c04_u000 | Ross | 0.28 | Monica | 0.82 | Monica | Person B, honey. You're on the ceiling. |
| s10_e17_c04_u000 | Ross | 0.47 | Monica | 0.89 | Ross | Person B, y'know what I said before about the new apartment and everything is not true rig… |
| s10_e17_c04_u000 | Ross | 0.47 | Monica | 0.50 | Ross | Morning Person B. I-I'm sorry I put you in that position. Y'know, with Person D. [Instead … |
| s10_e17_c04_u000 | Ross | 0.41 | Monica | 0.76 | Monica | Honey, you know what I'm gonna want when I get out of surgery right? I'll probably be drug… |
| s10_e17_c04_u000 | Ross | 0.59 | Monica | 0.35 | Monica | This is what you thought it was gonna be? |
| s01_e01_c01_u001 | Monica | 0.78 | Ross | 0.35 | Monica | Are we talking about the wedding? Because I'm not feeling anything. All right, it's just m… |
| s01_e01_c01_u001 | Monica | 0.50 | Monica | 0.78 | Ross | Okay Person B, Person C, Person D, Gravy Boat. Get over it. Come on. Let's put our big gir… |
| s01_e01_c13_u001 | Monica | 0.48 | Monica | 0.88 | Monica | Oh honey, remember that Person D thing that I said I was going to do? Well, it turns out t… |
| s01_e01_c13_u001 | Monica | 0.41 | Monica | 0.89 | Monica | Person B, I am 29 years old! I just want to feel like I still have some control over my li… |
| s01_e04_c05_u001 | Monica | 0.47 | Monica | 0.78 | Monica | Okay. You guys. Look. I'm sorry I made such a big deal about this. It's just that after ev… |
| s01_e04_c05_u001 | Monica | 0.56 | Monica | 0.41 | Monica | Person B. I need to talk to you. I got this letter today. It's from Person D's lawyer. He'… |
| s01_e04_c05_u001 | Monica | 0.72 | Monica | 0.38 | Monica | Look Person B, I am in the middle of something. All right. Just leave a message. |
| s01_e04_c05_u001 | Monica | 0.50 | Monica | 0.91 | Monica | Oh, Person B, sweetie, I'm just on the phone. They're asking if I want to approve some cha… |
| s01_e04_c05_u001 | Monica | 0.76 | Monica | 0.87 | Monica | Ugh. Look Person B, I'm sorry, but Person D and I are getting very close, okay? And I don'… |
| s01_e04_c05_u001 | Monica | 0.41 | Monica | 0.47 | Monica | All right Person B. You win. Now don't make me regret it. |
| s01_e09_c10_u001 | Monica | 0.24 | Monica | 0.53 | Monica | Person B, it's your first thanksgiving. We just want to make sure that everything goes wel… |
| s01_e09_c10_u001 | Monica | 0.53 | Monica | 0.29 | Monica | Waiting for you... Do you want me to open it? |
| s01_e09_c10_u001 | Monica | 0.53 | Monica | 0.32 | Monica | Waiting for you. Waiting. For. You. |
| s01_e15_c01_u001 | Monica | 0.56 | Monica | 0.45 | Monica | I think your cat just pooped in my sweater. |
| s01_e15_c01_u001 | Monica | 0.74 | Monica | 0.96 | Monica | Person B, honey, I told you this was just something that was gonna be between us. Okay. I … |
| s01_e15_c10_u001 | Monica | 0.50 | Monica | 0.94 | Monica | Person C, honey, it's time for the baby to go down. Come on, see how peaceful he is? Hear … |
| s01_e15_c10_u001 | Monica | 0.64 | Monica | 0.82 | Ross | Wait Person B, please, this is important. Y'know when we were all talking about relationsh… |
| s01_e15_c10_u001 | Monica | 0.52 | Monica | 0.56 | Monica | Okay Person B. Here comes Person E with the soup. |
| s01_e15_c10_u001 | Monica | 0.47 | Monica | 0.78 | Monica | Come on Person B, if you're not gonna be here for my interview, why don't you just do it f… |
| s01_e15_c10_u001 | Monica | 0.44 | Monica | 0.73 | Monica | Come on Person B. Be honest. Are you just trying to make me feel guilty? Is this about you… |
| s01_e21_c02_u001 | Monica | 0.58 | Monica | 0.22 | Monica | Ok. Look. I know it's rough. But. You do. Not. Have. A wife. |
| s01_e21_c02_u001 | Monica | 0.34 | Monica | 0.73 | Monica | Look Person B. You know, you know, I think, if, if you want to be with this man, you reall… |
| s01_e21_c02_u001 | Monica | 0.76 | Monica | 0.73 | Monica | Come on Person B. You've just got to find a way to get over this. Just get over it. I mean… |
| s01_e21_c02_u001 | Monica | 0.47 | Monica | 0.59 | Monica | What? Are you wearing a sweater? |
| s01_e21_c02_u001 | Monica | 0.62 | Monica | 0.80 | Monica | Ok Person B, I gotta tell you, you're on a roll here, you got your apartment back, you sta… |
| s01_e24_c08_u001 | Monica | 0.61 | Monica | 0.65 | Monica | Honey, it's your sister. And honey, this is your father. |
| s01_e24_c08_u001 | Monica | 0.53 | Monica | 0.44 | Monica | Y'know. From people. Person D and Person E. What about you? How's the Person B thing going… |
| s01_e24_c08_u001 | Monica | 0.88 | Monica | 0.87 | Monica | Okay Person B, I gotta tell ya. It is so weird, I feel like I'm dating your brother. I mea… |
| s01_e24_c08_u001 | Monica | 0.71 | Monica | 0.92 | Ross | Why? Person B, we're just going through a rough patch. Okay? And the last thing that eithe… |
| s01_e24_c08_u001 | Monica | 0.76 | Monica | 0.88 | Ross | Person B, come on. I'm just saying, I don-I don'tb-I kinda don'twant to. And I donwanna ha… |
| s02_e02_c08_u001 | Monica | 0.39 | Monica | 0.27 | Monica | Everybody's here. See Person D's sleeping with Person E. Person B's having dinner with Per… |
| s02_e02_c08_u001 | Monica | 0.71 | Monica | 0.71 | Monica | Come on Person B, we're waiting for you. Get dressed, get dressed. |
| s02_e02_c08_u001 | Monica | 0.62 | Monica | 0.62 | Monica | I'm sorry Person C. I've gotta tell ya, y'know, that was kinda weird watching you two toge… |
| s02_e02_c08_u001 | Monica | 0.52 | Monica | 0.64 | Monica | Okay Person B. It's you. You're laughing. Why are you laughing? |
| s02_e02_c08_u001 | Monica | 0.76 | Monica | 0.80 | Monica | And Person B, I think I left some of your earrings at the restaurant. Would you like me to… |
| s02_e02_c08_u001 | Monica | 0.55 | Monica | 0.50 | Monica | Person B! What are you doing having lunch with Person E? Isn't that kinda like asking the … |
| s02_e02_c08_u001 | Monica | 0.68 | Monica | 0.27 | Monica | And why don't I know this girl? Isn't she like, a friend of yours? |
| s02_e02_c08_u001 | Monica | 0.48 | Monica | 0.88 | Monica | Person B! You kissed Person B!! Oh honey, I didn't know you were involved in this!! |
| s02_e02_c08_u001 | Monica | 0.64 | Monica | 0.68 | Ross | Whoops! Person D's on the floor. Sorry! Oh!! Person E's over here! Watch out for that coff… |
| s02_e02_c08_u001 | Monica | 0.58 | Monica | 0.45 | Monica | One time that you went shopping with her. Did you two people do it? |
| s02_e02_c08_u001 | Monica | 0.71 | Monica | 0.92 | Monica | Oh Person B, honey, do you really think that's gonna stop me from finding out? Please! I s… |
| s02_e02_c08_u001 | Monica | 0.64 | Monica | 0.80 | Monica | Okay Person B, we both know that's what this is about. Just admit it. You want me to think… |
| s02_e02_c08_u001 | Monica | 0.83 | Monica | 0.73 | Monica | All right Person B, I have to ask. What are we doing? Are we just acting like nothing's go… |
| s02_e03_c06_u001 | Monica | 0.53 | Monica | 0.22 | Monica | Look Person B, we do not have enough lamps that do the thing. Now, if you would just give … |
| s02_e03_c06_u001 | Monica | 0.59 | Monica | 0.76 | Ross | Look Person B, you and I are just two different people, okay? Just like you are different … |
| s02_e03_c06_u001 | Monica | 0.34 | Monica | 0.41 | Ross | Person B: Okay. Look. This is important. See, um, I've been getting a lot of... of um, sig… |
| s02_e03_c06_u001 | Monica | 0.29 | Monica | 0.50 | Monica | Come on Person B, you know we're living together now. We've got to start thinking of this … |
| s02_e03_c06_u001 | Monica | 0.59 | Monica | 0.71 | Monica | Come on Person B. Look at me. I am not a roommate. I've done everything in this apartment.… |
| s02_e03_c09_u001 | Monica | 0.58 | Monica | 0.80 | Monica | All right, Person B, I see it. I don't want it. Got it. |
| s02_e03_c09_u001 | Monica | 0.62 | Monica | 0.95 | Monica | Person B, honey, I'm just going to go down and get some take-out. All right. Oh wait, I ch… |
| s02_e03_c09_u001 | Monica | 0.42 | Monica | 0.83 | Monica | Y'know honey I... I just don't think this is gonna happen. We're just not clicking. There'… |
| s02_e05_c07_u001 | Monica | 0.39 | Monica | 0.69 | Monica | Oh Person B, you're in here. Why don't you just take off your clothes? |
| s02_e05_c07_u001 | Monica | 0.41 | Monica | 0.87 | Monica | Look Person B, honey, Person D is a really nice guy and he really seems to like you, but d… |
| s02_e05_c07_u001 | Monica | 0.42 | Monica | 0.62 | Monica | Wait. Person B. I got a message from Person D. He wants to see me this afternoon. You thin… |
| s02_e08_c01_u001 | Monica | 0.42 | Monica | 0.95 | Monica | Oh Person B, honey I'm just so scared. The last time this happened to me, we ended up havi… |
| s02_e08_c05_u001 | Monica | 0.44 | Monica | 0.18 | Monica | What do you say? Huh? What do ya say? I'm talkin' to ya! I'M TALKIN' TO YA! |
| s02_e08_c05_u001 | Monica | 0.32 | Monica | 0.76 | Monica | Person B! Why do you keep having me over here when he's trying to get in touch with me? |
| s02_e10_c04_u001 | Monica | 0.47 | Monica | 0.62 | Monica | Why Person D? We talked, everything's great between us. I even invited him over for dinner… |
| s02_e10_c04_u001 | Monica | 0.71 | Monica | 0.62 | Monica | What, Person B, you're just jealous of his body? |
| s02_e16_c14_u001 | Monica | 0.48 | Monica | 0.80 | Monica | Oh. Okay. Wait-wait-wait, just a minute. I think there's some wine in my dress. |
| s02_e16_c14_u001 | Monica | 0.69 | Monica | 0.82 | Monica | Person B, you guys aren't, like, at that stage yet. You're still in that stage where you g… |
| s02_e19_c11_u001 | Monica | 0.18 | Monica | 0.65 | Monica | Oh. Hi you. Look umm, Person D is in town and I uh, I invited him to have dinner with us t… |
| s02_e19_c11_u001 | Monica | 0.38 | Monica | 0.56 | Monica | All right. Look, Person B is my friend. I'm not gonna steal his boyfriend. Come on. Let's … |
| s02_e19_c11_u001 | Monica | 0.38 | Monica | 0.73 | Monica | Ok Person B, let me tell you something. There is no such thing as a lightning beer stein. … |
| s03_e11_c04_u001 | Monica | 0.59 | Monica | 0.78 | Ross | Oh Person B, why do you have to work at the stupid coffee house? I mean we're both here al… |
| s03_e11_c04_u001 | Monica | 0.88 | Monica | 0.87 | Monica | Oh Person B, sometimes I can relate so much to you, it scares me. This is all so hard. Som… |
| s03_e25_c05_u001 | Monica | 0.68 | Monica | 0.59 | Monica | This is Person D's apartment. He's uh, he's a guy from Person E's office. We're kinda sort… |
| s03_e25_c05_u001 | Monica | 0.65 | Monica | 0.59 | Monica | Person B! You told me you wanted your apartment back. I just thought that this would be a … |
| s03_e25_c05_u001 | Monica | 0.69 | Monica | 0.67 | Monica | Come on Person B! I'm trying to give this baby a name. Come on. Give me something. |
| s03_e25_c05_u001 | Monica | 0.73 | Monica | 0.50 | Monica | I told you. This is just how he is with everyone. Look, Person B's coming home any minute.… |
| s04_e04_c01_u001 | Monica | 0.58 | Monica | 0.94 | Monica | Person B, honey, we're not having sex until we get married. So, if you wanna get naked wit… |
| s04_e04_c01_u001 | Monica | 0.71 | Monica | 0.76 | Monica | Person B! We're-we're having a girl! Isn't that wonderful news?! We've gotta name her, we'… |
| s04_e04_c01_u001 | Monica | 0.62 | Monica | 0.82 | Monica | Oh Person B, why are you going through my stuff?! Is this your weird way of having a baby? |
| s04_e04_c01_u001 | Monica | 0.55 | Monica | 0.62 | Monica | What? Are you standing in my kitchen again? |
| s04_e05_c12_u001 | Monica | 0.56 | Monica | 0.68 | Monica | Wait-wait-wait. Person D just left? Why'd you let him go? We're in a relationship. I thoug… |
| s04_e05_c12_u001 | Monica | 0.62 | Monica | 0.79 | Monica | Well Person B, I can't do everything. Can't you hear him? Can'y ou hear him coughing? |
| s04_e14_c09_u001 | Monica | 0.44 | Monica | 0.62 | Ross | Y'now Person B. That-that woman I'm seeing is not a lesbian. She's just... different. And … |
| s04_e14_c09_u001 | Monica | 0.56 | Monica | 0.82 | Monica | Oh Person B! All right! Come on! Just one more time! We're only 20 feet away from each oth… |
| s04_e15_c08_u001 | Monica | 0.68 | Monica | 0.78 | Monica | Honey, this is not a problem I'm having at work. This is a problem that's causing problems… |
| s04_e15_c08_u001 | Monica | 0.45 | Monica | 0.83 | Monica | Person B!! Y'know that whole thing with Person D, about whether or not we should start see… |
| s04_e15_c08_u001 | Monica | 0.42 | Monica | 0.73 | Monica | Now Person B, that is a man who knows what he wants. Y'know, I am tired of having no life.… |
| s04_e15_c08_u001 | Monica | 0.50 | Monica | 0.77 | Monica | Okay Person B, you're not fooling anybody, what is this? |
| s04_e15_c11_u001 | Monica | 0.58 | Monica | 0.48 | Monica | Come here for a minute. I'm just checking to see if you still have that magazine with the … |
| s04_e15_c11_u001 | Monica | 0.47 | Monica | 0.82 | Monica | Oh Person B!! Come on!! Wake up!! Just once we want to see you have sex!! |
| s04_e15_c11_u001 | Monica | 0.55 | Monica | 0.67 | Monica | Come on Person B! Let's put this underwear on before they start selling it again! |
| s04_e21_c28_u001 | Monica | 0.71 | Monica | 0.47 | Monica | Person C, we're on the plane. We're in the air. I'm up here with the captain. What do you … |
| s04_e21_c28_u001 | Monica | 0.68 | Monica | 0.85 | Monica | Person B, it is. I am not changing my mind. I cannot go. I just can't. Can't you see that? |
| s04_e24_c19_u001 | Monica | 0.71 | Monica | 0.78 | Monica | Person B, why do you keep calling me that? Why not Person D or Person E? Why do you think … |
| s04_e24_c19_u001 | Monica | 0.72 | Monica | 0.61 | Monica | Mon, Person B kissed me and he's married to you. What do you think happened? |
| s04_e24_c19_u001 | Monica | 0.58 | Monica | 0.73 | Monica | Ok Person B, I think we both know what the right answer is here. What is it? |
| s04_e24_c19_u001 | Monica | 0.62 | Monica | 0.80 | Monica | Person B: Honey, you're not answering the phone. Are you trying to talk me into something? |
| s04_e24_c19_u001 | Monica | 0.71 | Monica | 0.71 | Monica | Wait Person B, it's not so much that I don'tknow, it is, it kinda is. It's more that... I … |
| s05_e04_c01_u001 | Monica | 0.78 | Monica | 0.82 | Monica | Come on Person B, I gotta put my bra on! We're gonna be late! |
| s05_e04_c01_u001 | Monica | 0.41 | Monica | 0.94 | Monica | Person B, honey. The fact is. No matter how much money he makes. No guy is ever gonna wait… |
| s05_e04_c01_u001 | Monica | 0.59 | Monica | 0.78 | Monica | Come on Person B, why are you doing this? Why are you going out with him? Are you just doi… |
| s05_e04_c01_u001 | Monica | 0.38 | Monica | 0.59 | Monica | Just give me one good reason why I shouldn't go over there right now and yell at you for t… |
| s05_e07_c09_u001 | Monica | 0.41 | Monica | 0.20 | Monica | Person C's having twins. Y'know what that means? That means... We're having twinnnnns. |
| s05_e07_c09_u001 | Monica | 0.45 | Monica | 0.80 | Monica | Come on Person B, you gotta get this guy out of my apartment. Please. |
| s05_e10_c06_u001 | Monica | 0.59 | Monica | 0.18 | Monica | Wait 'til you see this. I just had my blood drawn for a full workup. I am getting to the b… |
| s05_e10_c06_u001 | Monica | 0.73 | Monica | 0.85 | Monica | Oh Person B, I know you're sorry. You're the one who told me I shouldn't feel guilty about… |
| s05_e10_c06_u001 | Monica | 0.27 | Monica | 0.82 | Monica | All right Person B, come on, I gave you a chance. Come on, tell me you still love him. |
| s05_e10_c06_u001 | Monica | 0.53 | Monica | 0.83 | Monica | Person B, you don't get it, I had a system. And now, I don' know if I can ever get back in… |
| s05_e12_c13_u001 | Monica | 0.62 | Monica | 0.38 | Monica | Person B!! Why aren't you at work? You got fired! I told you to be a doctor. |
| s05_e12_c13_u001 | Monica | 0.65 | Monica | 0.24 | Monica | Waiting for Person E. What are you waiting for? Hey, I heard your sister's back from Paris… |
| s05_e12_c13_u001 | Monica | 0.56 | Monica | 0.59 | Monica | Wait Person B... Isn't it okay that I uh, I'm seeing Person E? |
| s05_e12_c13_u001 | Monica | 0.64 | Monica | 0.82 | Monica | Okay Person B, let's not. Let's just not. Y'know. Let this be our thing. We do not need to… |
| s05_e12_c13_u001 | Monica | 0.59 | Monica | 0.78 | Monica | Umm. Look. Um. Ok. See. The thing is. There's this guy Person D who I like. And uh. He and… |
| s05_e12_c13_u001 | Monica | 0.56 | Monica | 0.62 | Monica | All right Person B. Here's the deal. This is your apartment too. And if you don't want me … |
| s05_e20_c08_u001 | Monica | 0.56 | Monica | 0.52 | Monica | Hey Person B, you're not going with Person D to the coffee house? |
| s05_e20_c08_u001 | Monica | 0.59 | Ross | 0.73 | Monica | Wait. Wait Person B. We don't have to leave. Why can't I just stay here with you? |
| s05_e20_c08_u001 | Monica | 0.64 | Monica | 0.82 | Monica | Wait Person B! If you just called and left another message, I swear, I will go down there … |
| s05_e21_c04_u001 | Monica | 0.56 | Monica | 0.83 | Monica | Oh, honey! I was just at Person C's having some coffee. Hi. Hey uh, you guys seem to have … |
| s05_e21_c04_u001 | Monica | 0.62 | Monica | 0.83 | Monica | Oh, honey, y'know how sometimes you get up, you go to the bathroom and then, when you come… |
| s05_e21_c04_u001 | Monica | 0.48 | Monica | 0.62 | Monica | Person B, why are your hands tied together? |
| s05_e22_c04_u001 | Monica | 0.36 | Monica | 0.80 | Monica | Oh Person B, what have we done to our apartment? We used to have perfectly good furniture.… |
| s06_e09_c03_u001 | Monica | 0.50 | Monica | 0.65 | Monica | Nothing. Gotcha. Y'know what? We're both wrong. The truth is, I do not know what I'm doing… |
| s06_e09_c03_u001 | Monica | 0.29 | Monica | 0.53 | Monica | Nothing? There's nothing going on between me and Person B? Nothing? |
| s06_e09_c03_u001 | Monica | 0.73 | Monica | 0.62 | Monica | So Person B isn't coming to dinner? We're just having our little romantic night alone? |
| s06_e14_c06_u001 | Monica | 0.50 | Monica | 0.59 | Monica | Come on Person B, you don't believe all that crap about them not being able to sell it if … |
| s06_e14_c06_u001 | Monica | 0.35 | Monica | 0.76 | Monica | Come on Person B! We do not need to see Person D naked! Just because he is in a movie does… |
| s06_e23_c06_u001 | Monica | 0.73 | Monica | 0.85 | Monica | Oh honey, I have a question. And it's really not even so much of a question, more like an … |
| s06_e23_c06_u001 | Monica | 0.36 | Monica | 0.88 | Monica | Oh Person B, I just don't think it's appropriate for you to be using me like some kind of.… |
| s06_e23_c06_u001 | Monica | 0.56 | Monica | 0.38 | Monica | Wait Person B, aren't you missing something? We're trying to get Person D to stop talking.… |
| s06_e23_c06_u001 | Monica | 0.53 | Monica | 0.62 | Monica | Person B, you don'tknow what you're missing. I think it's kind of sexy when men cry. Y'now… |
| s07_e02_c10_u001 | Monica | 0.79 | Monica | 0.73 | Monica | I wish I was!! Just goofing around with this home pregnancy test... Now wait a minute! Tha… |
| s07_e02_c10_u001 | Monica | 0.78 | Monica | 0.76 | Monica | Person B!! We have to pay for this!! We don't have that kind of money!! |
| s07_e02_c10_u001 | Monica | 0.73 | Monica | 0.71 | Monica | Excuse me Officer Person D. There seems to be some mistake here. This is not my desk. |
| s07_e04_c02_u001 | Monica | 0.56 | Monica | 0.80 | Monica | Anyway, I said yes. And then I went down to his office and I gave him this. And-And then I… |
| s07_e06_c01_u001 | Monica | 0.53 | Monica | 0.50 | Monica | Person B. We're in a bar. Stop talking like Person D. |
| s07_e06_c01_u001 | Monica | 0.64 | Monica | 0.59 | Monica | If Person E wanted to marry me... |
| s07_e06_c01_u001 | Monica | 0.47 | Monica | 0.61 | Monica | Uh Person B? We just kind of agreed that you would be the maid of honour. |
| s07_e06_c01_u001 | Monica | 0.50 | Monica | 0.71 | Monica | Come on Person B, come on you're gonna scare him off. All right. Just take your pants off. |
| s07_e06_c01_u001 | Monica | 0.55 | Monica | 0.53 | Monica | And y'know what? I really think this is gonna be great for your love life! Y'know? Once yo… |
| s07_e21_c03_u001 | Monica | 0.61 | Monica | 0.76 | Monica | All I have... Oh Person B, sweetie, I know it's hard but just do your best! Just say how y… |
| s07_e24_c05_u001 | Monica | 0.50 | Monica | 0.35 | Monica | Person B. I've got this! You go! Go! Go!! |
| s07_e24_c05_u001 | Monica | 0.62 | Monica | 0.74 | Monica | Alright Person B! Put your shoes on! We are gonna walk down the block! Just like you did w… |
| s07_e24_c05_u001 | Monica | 0.39 | Monica | 0.44 | Monica | Wait. You're getting married. So. Y'know. Why don't you do your makeup here? |
| s07_e24_c05_u001 | Monica | 0.53 | Monica | 0.73 | Monica | Okay Person B, you and I are going to walk down this aisle three times. On the third time,… |
| s07_e24_c05_u001 | Monica | 0.76 | Monica | 0.87 | Monica | Oh God, Person B! Stop pushing my head! It hurts! Look honey we-we fell down, can't you ju… |
| s07_e24_c05_u001 | Monica | 0.32 | Monica | 0.89 | Monica | Okay Person B listen. All these people. They're gonna be here every day, all day. You're n… |
| s08_e20_c01_u001 | Monica | 0.50 | Monica | 0.83 | Monica | Person B, there is something I don't know why but I just do not feel right about this wedd… |
| s08_e20_c01_u001 | Monica | 0.58 | Monica | 0.82 | Monica | God, Person B. You're the one who's having the baby, you're gonna be the one dealing with … |
| s08_e20_c01_u001 | Monica | 0.47 | Monica | 0.65 | Monica | Wait Person B... why aren't they coming? What happened to them? Are you sure they weren't … |
| s09_e04_c07_u000 | Monica | 0.24 | Monica | 0.71 | Monica | Well Person B that is uh-monkey business. This is serious. We are trying to have a baby. H… |
| s09_e04_c07_u000 | Monica | 0.82 | Monica | 0.91 | Monica | And Person B, honey, I'm just saying. There is a thin line between loving someone and bein… |
| s09_e04_c07_u000 | Monica | 0.41 | Monica | 0.35 | Monica | Person B: Hey Person A, y'know how we were just talking about you dating again. Well, I wa… |
| s09_e12_c09_u000 | Monica | 0.41 | Monica | 0.44 | Monica | Hey Person B, do you think people kiss on the first date just because they like each other… |
| s09_e12_c09_u000 | Monica | 0.58 | Monica | 0.80 | Monica | Person B I am talking about. Come on Person C just had your baby two weeks ago. It is so r… |
| s09_e12_c09_u000 | Monica | 0.88 | Monica | 0.91 | Monica | God Person B, please, we were just talking about how I hate Person D and now you've totall… |
| s09_e20_c01_u000 | Monica | 0.38 | Monica | 0.64 | Monica | Oh... Oh... Ah... Umm... Why don't people take my calls? Y'know, at work? |
| s09_e20_c01_u000 | Monica | 0.42 | Monica | 0.78 | Monica | Ooh, uh, ah, can't talk. Oh... oh... oh! God, I'm sorry. I gotta go... Oh, he's having fun… |
| s09_e20_c01_u000 | Monica | 0.61 | Monica | 0.68 | Monica | No Person B! Wait... is there something going on with Person C? |
| s09_e20_c01_u000 | Monica | 0.41 | Monica | 0.76 | Monica | I am telling you Person B, we are just trying some new techniques here! What is your probl… |
| s09_e20_c01_u000 | Monica | 0.68 | Monica | 0.80 | Monica | Come on Person B, I told you, I'm over Person C. You're the one who has a problem. |
| s09_e21_c02_u000 | Monica | 0.58 | Monica | 0.56 | Monica | Waiter, what is this? I ordered a salad. |
| s09_e21_c02_u000 | Monica | 0.32 | Monica | 0.88 | Monica | Oh Person B, I told you, this isn't one of those. This is some fancy, independent, all-nat… |
| s09_e21_c02_u000 | Monica | 0.65 | Monica | 0.53 | Monica | Honey, I just want her to stop being such a control freak. We're gonna have a baby togethe… |
| s10_e04_c02_u000 | Monica | 0.50 | Monica | 0.53 | Monica | Look Person B, if you've decided that we're just not important enough to be at our daughte… |
| s10_e04_c03_u000 | Monica | 0.53 | Monica | 0.93 | Monica | Oh Person B, honey, I really don't think that's how you get the creamy frostin'. But y'kno… |
| s10_e04_c03_u000 | Monica | 0.35 | Monica | 0.83 | Monica | Oh Person B, stop being so negative. Come on, we're just going to give her something that … |
| s10_e10_c05_u000 | Monica | 0.41 | Monica | 0.71 | Monica | Okay Person B, look I know you're just covering for Person D because he asked you too, but… |
| s10_e10_c05_u000 | Monica | 0.62 | Monica | 0.94 | Monica | Oh Person B, honey. Please, just have the ceremony. Please. I know you really want this. C… |
