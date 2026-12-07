# =============================================================================
# 1. SETTINGS & CHARACTER DEFINITIONS
# =============================================================================

# typewriter text speed
default preferences.text_cps = 35


# Characters 
define narrator = Character(None)
define p = Character("Detective", color="#8ab4f8")
define s_davis = Character("Sheriff Davis", color="#d4a373")
define andy = Character("Officer Andy", color="#a8dadc")
define laura = Character("Laura", color="#ccafff")
define julian = Character("Julian", color="#81c995")
define brooks = Character("Officer Brooks", color="#fdd663")
define mayor = Character("Mayor Hill", color="#f28b82")

# Investigation state flags
default asked_weapon = False
default asked_force = False
default asked_laura = False
default asked_julian = False


# =============================================================================
# ACT I: THE STATION
# =============================================================================

label start:
    scene police station day with fade
  
    show sheriff neutral at center with dissolve

    s_davis "Welcome, Detective. I’m glad you made it here."

    menu:
        "Glad I made it here too.":
            p "Glad I made it here too."

    show sheriff sad at center
    "Sheriff Davis looks down at the floor, rubbing the back of his neck."

    s_davis "If only we were meeting under better circumstances. The Hill boy’s death has really torn this community up."
    s_davis "Listen, Detective, me and the other officers 'round these parts ain’t used to dealing with stuff like this. I’m letting you take charge here."

    show sheriff neutral at center
    "He glances toward the lobby, then locks eyes with you again."

    s_davis "I’m also assigning an officer to help you with the investigation. His name is Officer Andy. He and his children were extremely close to the victim. He should be able to offer the most insight into whoever did this."

    scene black with fade
    "Cole Hill, a 17-year-old high schooler, was found in the service alley behind Tia’s Diner. Locals reported a single gunshot sometime after midnight. Shell casings at the scene indicate a standard department-issue 9mm."

   
    scene police station day with fade
    show sheriff neutral at center with dissolve

    s_davis "That means most likely another officer shot him, or someone who had access to a cop’s piece. Most folks with guns around here have hunting rifles. Not handguns."

   
    hide sheriff with wipeleft
    show andy smile at center with wipeleft
    "Across the station, Officer Andy leans near the front desk. He offers a warm, tired smile as you approach."

    andy "Detective. You’ve finally arrived."

    menu:
        "Hello, Andy.":
            p "Hello, Andy."

        "What can you tell me about the case?":
            p "What can you tell me about the case?"

    show andy sad at center
    andy "I knew the kid real well. Damn shame he’s dead now. Real goddamn shame."

    show andy neutral at center
    andy "The kids and I used to eat all the time at Tia’s Diner. He was dating my daughter, and he was close to my son as well."
    andy "They’re at the diner right now. You want to head there? They might know something. I just haven’t got the heart to interrogate my own kids yet."

label andy_station_questions:
    menu:
        "What can you tell me about the murder weapon? The Sheriff said it was a police gun." if not asked_weapon:
            $ asked_weapon = True
            show andy sad at center
            andy "A police gun, you say? Well, now that you mention it, my own service weapon went missing a few days ago. I thought I just misplaced it. I’m always losing things, but maybe someone took it?"
            jump andy_station_questions

        "Would anyone on the force have wanted to kill Cole?" if not asked_force:
            $ asked_force = True
            show andy neutral at center
            andy "Well, Officer Brooks is the boy's mom. I don’t believe she’d kill her own kid."
            show andy smile at center
            "Andy’s eyes widen slightly as a memory hits him."
            andy "Although... the last time I saw them together, they were having an argument. Seemed pretty heated, too."
            jump andy_station_questions

        "Let's head to the diner.":
            jump act_two_diner



# ACT II: TIA'S DINER

label act_two_diner:
    scene black with fade
    pause 0.5
    scene diner with fade

    "Interior of Tia’s Diner. Sunlight pours through the tall windows, lighting up the rows of blue booths. Officer Andy stands beside you, gesturing across the room where two teenagers sit near the window."

    show andy neutral at center with dissolve
    andy "That over there is my daughter, Laura. And that’s my son, Julian."

label diner_andy_questions:
    menu:
        "What can you tell me about Laura?" if not asked_laura:
            $ asked_laura = True
            show andy neutral at center
            andy "Laura’s been dating Cole for a few years now, for some reason."
            p "You don't approve?"
            show andy sad at center
            "Andy shakes his head."
            andy "My daughter clearly liked Cole a lot more than he liked her. I liked the boy, sure, but I never really saw them as a couple."

            if asked_julian:
                jump booth_interview
            else:
                jump diner_andy_questions

        "What can you tell me about Julian?" if not asked_julian:
            $ asked_julian = True
            show andy neutral at center
            andy "Julian and Cole have been friends for as long as I can remember. Of course, their friendship started some rumors."
            p "Rumors? What rumors?"
            "Andy looks you dead in the eye, his tone hardening."
            andy "My son is gay. I hope you don’t have a problem with that like some of the other folk around these parts."

            if asked_laura:
                jump booth_interview
            else:
                jump diner_andy_questions

label booth_interview:
    hide andy with dissolve
    "You walk over to the booth. Andy hangs back near the counter."

    show laura neutral at left with dissolve
    show julian neutral at right with dissolve

    p "Hello, Laura and Julian. I'm the detective assigned to solve the murder of Cole Hill. Is there anything you can tell me?"

    show laura annoyed at left
    show julian annoyed at right
    "Laura and Julian shoot each other a sharp, bitter glare."

    p "Laura, how about you go first?"

    show laura sad at left
    "Laura stays silent for a long moment, staring down at the table, before looking up at you."

    laura "Cole Hill was my boyfriend. Or at least, that’s what I thought. Every Friday night he’d come over to our house. I thought he was coming to see me, to hang out, to actually be with me."

    show julian sad at right
    julian "Laura, don't..."

    show laura annoyed at left
    laura "Shut up, Julian! I’m not covering for him anymore, and I’m not covering for you!"
    laura "He wasn't coming over for me. He was sneaking into Julian's room. They were hooking up right under my nose for months. I found out two days ago."

    p "How did you react?"

    laura "I screamed at both of them. And yeah, I wished him dead in the heat of the moment. Who wouldn't? But I didn't shoot him!"

    "You turn to Julian, who is staring out the window, jaw clenched."

    p "Julian? Anything to add?"

    show julian sad at right
    julian "We loved each other, okay? Cole wanted to tell people, wanted to stop hiding, especially after we got caught. I told him it wasn't safe in this town."
    julian "Last night, around 11:30, he texted me saying he’d just had a massive blowout fight with his mom and was walking to the diner to cool off. When I got here around midnight, he was already gone."

    menu:
        "Let's check the alley behind the diner.":
            jump act_three_alley



# ACT III: THE ALLEYWAY


label act_three_alley:
    scene black with fade
    scene alley with fade

    "The narrow service alley behind Tia's Diner. Warm wall lights glow above the side doors, casting long shadows across the pavement toward the overlook."

    show andy neutral at right with dissolve
    "Officer Andy walks beside you, hands tucked casually into his pockets."

    p "Quiet out here. Not many places to hide."
    andy "Yeah, it's mostly just delivery folks and people cutting through to the water. This spot by the side door is where the cook found him this morning."

    "You kneel down near the wall under the light, scanning the pavement."

    p "Hold on. Look right here near the planter."

    "You reach down and pick up a small, torn corner of a plastic baggie dusted with white residue."

    p "Looks like someone dropped product back here. Narcotics."

    show andy neutral at right
    "Andy leans over to take a look, nodding thoughtfully."
    andy "Huh. Could be from some local kids hanging out back here after hours, or someone dropped it cutting through the alley. Good eye, Detective. Let's bag it and head over to the Hill residence whenever you're ready."

    menu:
        "Head to the Hill residence.":
            jump act_four_residence



# ACT IV: THE HILL RESIDENCE


label act_four_residence:
    scene black with fade
    scene home with fade

    "A quiet, neatly kept dining room. A warm pendant light hangs over the wooden table, while the dark town lights twinkle through the large window."

    show mayor neutral at left with dissolve
    show brooks sad at right with dissolve

    "Mayor Hill sits stiffly at the dining table. Officer Brooks stands near the doorway, arms crossed, eyes red-rimmed."

    p "Mayor Hill. Officer Brooks. Thank you for seeing us."

    mayor "Just find the animal who did this to my son, Detective. My office will spare no expense."

    p "I’m trying to piece together Cole’s final hours. Officer Brooks, I heard you and Cole had a heated argument last night."

    "Brooks flinches, looking away."
    brooks "I’m his mother, and I’m a cop. I knew what people were saying about him and the Andy boy. I told him to end it. Not because I hated him, God no, but because I know this town! I was trying to protect him! He called me a coward and stormed out around 11:15."

    show mayor annoyed at left
    mayor "You were protecting him, Margaret? Let’s not pretend my reelection wasn't on the line."

    show brooks annoyed at right
    "Brooks glares at her husband. Mayor Hill turns to you, smoothing his tie."

    show mayor neutral at left
    mayor "I’ll be blunt with you, Detective, since you’re an outsider. I’m running for state senate next year. Having my son parading around town as openly gay would’ve destroyed my campaign. I told Cole that if he embarrassed this family, I’d cut him off completely and ship him off to military school."

    p "Where were you both after midnight?"

    show brooks neutral at right
    brooks "I was on patrol on the south side of town. Dispatch can verify my radio check-ins."

    mayor "And I was here, alone, preparing a speech. Though I suppose you only have my word on that."

    show andy neutral at center with dissolve
    "Officer Andy steps forward from the hall, clearing his throat."

    andy "Well, Detective. You’ve talked to the girlfriend, the secret boyfriend, the mother, and the father. Everybody’s got a motive. Everybody’s got secrets. Who do you think pulled the trigger?"

    jump act_five_accusation



# ACT V: THE ACCUSATION
label act_five_accusation:
    menu:
        "Accuse Laura":
            jump ending_laura

        "Accuse Julian":
            jump ending_julian

        "Accuse Officer Brooks":
            jump ending_brooks

        "Accuse Mayor Hill":
            jump ending_mayor

        "Accuse Officer Andy":
            jump ending_andy


# =============================================================================
# ENDINGS
# =============================================================================

label ending_laura:
    scene black with fade
    "You arrest Laura for the murder of Cole Hill, arguing it was a crime of passion fueled by jealousy and betrayal. With no physical weapon recovered, the DA builds a circumstantial case based on her public threats."
    "Six months later, the charges are dropped due to lack of forensic evidence. The real killer walks free, and the town never speaks of Cole Hill again."
    ".:. BAD ENDING: A RUSHED VERDICT"
    return

label ending_julian:
    scene black with fade
    "You arrest Julian, claiming Cole wanted to go public and Julian silenced him out of fear of the town's backlash. Julian pleads his innocence, heartbroken and defeated."
    "Weeks later, Julian’s phone records prove he didn't leave his house until 12:15 AM, ten minutes after the gunshot was reported. By the time he is released, his reputation is ruined, and the true killer has vanished."
    ".:. BAD ENDING: BLINDED BY RUMORS"
    return

label ending_brooks:
    scene black with fade
    "You accuse Officer Brooks, citing her access to a department-issue 9mm and her argument with Cole moments before his death. She surrenders her badge in shock, broken by the loss of her son and the betrayal of her peers."
    "Internal Affairs eventually clears her when ballistics prove the bullet didn't match her service weapon. The department falls into disarray, and Cole's murder remains officially unsolved."
    ".:. BAD ENDING: FRIENDLY FIRE"
    return

label ending_mayor:
    scene black with fade
    "You arrest Mayor Hill, accusing him of murdering his own son to protect his political career and using his influence to cover his tracks. The scandal makes state-wide headlines, destroying his campaign overnight."
    "However, without a murder weapon or a link to a police firearm, the Mayor's high-priced lawyers dismantle your case in days. He walks free, and you are quietly dismissed from the town."
    ".:. BAD ENDING: POLITICAL CASUALTY"
    return

label ending_andy:
    p "I’m arresting you, Andy."

    hide mayor with dissolve
    show brooks annoyed at right
    show andy sad at center
    "The room goes dead silent. Brooks’s hand drops to her holster. Andy’s friendly demeanor vanishes, replaced by cold panic."

    andy "Are you out of your mind, Detective? He was practically family!"

    p "You told me your 9mm went missing a few days ago. A convenient excuse once you realized the casings at the scene were department-issue. And that torn baggie in the alley wasn't from local kids."

    "You hold up the evidence bag."

    p "Cole didn't go to Tia's Diner to meet Julian. He went there to cool off after fighting with his mom, and walked straight into you moving product behind the building. You couldn't let the Mayor’s son expose a dirty cop. So you pulled your service weapon, shot him, and volunteered to help me investigate so you could control the narrative."

    "Andy stares at you for a beat, his shoulders slumping. He reaches slowly for his belt, not for a gun, but to unclip his handcuffs, tossing them onto the dining table."

    andy "He wasn't even supposed to be there, man... I didn't have a choice."

    show brooks sad at right
    "Officer Brooks steps forward, tears streaming down her face as she cuffs her former partner."

    scene black with fade
    "Officer Andy was convicted of first-degree murder and narcotics trafficking. With the truth out in the open, Julian and Laura began the long road toward healing, while Officer Brooks resigned from the force to rebuild her life."
    "You packed your bags and left town before sunrise, leaving another quiet place with loud secrets finally put to rest."
    ".:. TRUE ENDING: CASE CLOSED"
    return