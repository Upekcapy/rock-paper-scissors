import random
import time
# add so that comp can ask to see the users input as a scam~!
print("So you want to 1v von me>?! U vill vegwet that decsisojn!")
option = ("rock","paper","scissors")
dialog = ("\nU VUST BE SO SHIT HA HAHA HA HAH HA HA!!!", "\nY HELlo THERE! TOO EASASSAASY VANNNNNNNN", "\nCASH CAHSHASHSHHHHH BOYOOYOYOYYYYYY wait unless ur a girl>? aint no way...",
          "\nbark bark!! THATS UUU!!", "🦁 - MEE \n🐷 - ZUOUUUU \nITS JUST THAT LIGHT MY G!!", "\nI MIGHT GO WORLD CHAMOPTION IN ROCK PAPER SCISCORDS!! TYPVE ROCK NEXT TIME AND SEE WVAT HAPPENDS BETA!!!", "\nA MEER PESEANT IN MY GRANDSCEME OF SELECTRING SCISSORS I THINK! \nGET COOKED UP GEREREEeTTtTTT!!!!",
          "\nHAHaHahAHagHHAH, TOO VEASY MY BETA GEREETTOO!!", "\nLiGHT AS SHIT BETAAAAAAHAHAHAHAHHHHHHH!!!", "\nUR jusst aSSS BETAAHAHHAHHAHAHAH!!!!!", "\nwait do you see that>? BECAUSE ITS JUST TOO VERESSYYY MANNNNNNNNNNNN!!!!", "\nIncorrect, little BETAARAAA GGEEETTTT!!!!", "\nUR TRASH BLASH AT THE VIDEO GAME HAHA HA HA HA HA HahaHHSAaQAA!!!!!!", "\n💀💀💀 get shit on", "\n😭 - u\n😈 - ME!!", "\n♛♛♛ - MEZ\n♟️♟️♟️ - VU!!!", "\n✈️✈️ - GEZ TO FLYING BETA!!!!!", "\nGEt DEPORTED ✈️✈️✈️✈️", "\nQuick dropped? a ZIT TO JEHEASY BETAAAAAAAAHAHHAHAAA!!!!!!!")


brainDialog = ("HVMM, VETT ME THNK!", "GIGGA BRVAIN INCOMKING!!!", "UR GOINGS AGAISNT THE SMARTEDWSST OF THE SMARTTESTT HERE!!\nTHIS IS GOING TO BEVE VERY VESY!!!", "AH, I VEW VET ALWESADY, I KNEW U CHOICE ROCK, HAHAHASNANSNASASAAAA, maybe>>? waitt..", "THAT IS TOO OBVOUISSS BETAAHHHH!!!", "TIME TO USE ALL TEH BRAIN AND ZA POWEER, UvE NOT STAND A CHANCE ANYMORETO!!", "I UDNERSTANDING IT KNOWW!!!!", "THIS VWILL BE THE EASYIEST WIN OF MY LIFEEE!!", "WHOAOIGGHHH, CHOICESING SO FAST RIGHT>?\nHMMMMMMMMM...", "THAT CHOICE QILL BE THE JEND OF UUUUU!!!", "SKibidI? OHOIOOOOO?>?", "OHIO?, OOHIHIOIIOOOOOOOOOOOOOOOO!!!","tlOOTLIET SKILBITOLITOOOOO!!", "WWW.exe\nur bad at za videogame vich is wat thE www.exed is Wery saying!!!", "👀👀👀 - I VEE ALLLLLLL!!!!!!", "🎱 - I NOW EVERZYTYHING, I VAM GODDDDD!!!!", "UR UNLCOKED BETAA!!!!", "I KNOW U PICKED sCIIzZZOrs BETA!!! maybe..wat.", "bonjour!, I VOW U SLECETED THE ROCK LITLE SHIT!!!", "comma ssa va? COMPLATLEPLTOU, I NOW ALLLL!!!!!", "salute! I NKOW U VUT THE SCIZZORS!! HAHAHAHHAHAHAAAAA!!!!!!!", "I HAVE A GRNAD MASTER PLANN\nHEheHEHEHEHEHH!!!!")
print("Battle tto za death in rock parper jizzors!")

dialogLose = ("\nTHIS JANT NOTO BE!! I VILL GET MY WEWGENGE!!!","\nHOW VAS JUIS HAPOPNED>?! THERE WVILL BE VO VEXT TIME BETA!!", "\nIMVOSSIPLETO! U MUST VE CHEATERING TO BE ZOING A THIS ONE!!!", "\nERROR ERROR EERROORRRRRRRR!!!", "\nYa gamez buzzgeded GG not WP u suck!!!AHAHHAHAH!", "\nARRGRGHRHHHHHHHH!!!! THERERE VILL BE ZO VEXT RIMEE!!!!!!!", "\nLIES LIESL EISISSESSSSSS!!! CHECK THE CODE!", "\nError, shutting program down. USer eneterd smthing invailid of course!'", "\nSO EAZ--... go shit yourself", "\nTHEDDY LATHERI CUTHI SALEYHA!!!", "\nTEDDY PANCHOD TO TEH BANCHOD!!!", "\nThe program had an error, could you restart it?","\nUninstall system 32, it very speedyweedy your comjupter!!", "\nYo restart the program trust!!", "\nERROR PROGRAM WONT CONTINUE. PLEASE RE-RUN PROGRAM!!!\n-> please?", "\nI zo wheer u vive, I vill hunt you if u donmt restart program right meow!!!", "\nIf your seeing this message, it means you entered something you cannot enter.\nPlease re-run the prowam to play proplery again!!!", "\nYEH I knoW U VOOKING AT THe CODe CHEETERINGERRRRRRR!!!", "\nur not GONNA WIN MAN\n WHO DO UT ACTUALYY THINKERING U ARE BETA G!!!???", "\nGO ZuCk mY 🍆🍆🍆🍆!!!", "\n🍀🍀🍀 - muST Ve U BETA GETET! Vill not happend again for surew!!!!", "\n🚔🚔🚔 - me\n🫏🫏🫏 - VU!!!", "\n💡💡💡 - Vights just turning on, KNPOW I CAN ACZUATLLY PLAY!!!", "\n💡 - PICKK JAPER VExT TImE AnD see VAT HANNWHEnDS BETATAAAAAAAAA!!!!!", "\n💡 - PICKK SIZZORS VExT TImE AnD see VAT HANNWHEnDS BETATAAAAAAAAA!!!!!", "\n🧢🧢🧢🧢🧢🧢🧢🧢🧢🧢🧢 - UNVEAL!!!!")

computerLife = 3
userLife = 3



while computerLife > 0 and userLife > 0:
    print()
    scamming = 0

    userChoice = input("Enter rock, paper, or scissors!!!: ").lower()

    while userChoice not in option:
        print("THe HELLINCTON did U type>? GEt to entering it again!!")
        userChoice = input("Enter rock, paper, or scissors!!!: ").lower()

    compChoice = random.choice(option)
    randomTime = random.randint(2, 3)
    randomSaying = random.choice(option)
    randomDialog = random.choice(dialog)
    randomBrain = random.choice(brainDialog)

    randomLoseDialog = random.choice(dialogLose)

    #scam
    # scam
    if computerLife == 1:
        scam = input("JEnter roCk, papeR, or scizzors!!!: ").lower()
        if scam not in option:
            time.sleep(1)
            print("FK VU!!!, U KNEW ABOUT VY GRANDOSA PLANNN....")
            time.sleep(2)
            print('NUUUUUUUUUUUUUUUUUUUOOOOOOOOOOOOOOOOOOOOOOO!!!!!!!!!!!!!!!!!!!!!!!!!!!')
            time.sleep(3)
        else:
            scamming = 1
            print("hehehe")
            time.sleep(1)
            print("AHHAHAH AHAHAHAH HAHAAAAAAAA!!!!!!")
            time.sleep(1)
            print(f"So you chose {scam} didn't you>??")
            time.sleep(2)

            if scam == "rock":
                compChoice = "paper"
                print(f"KNOWWW I WIKILL CHOSERING {compChoice}!!!!")
            elif scam == "paper":
                compChoice = "scissors"
                print(f"KNOOW I WIILL CHOSERING {compChoice}!!!")
            elif scam == "scissors":
                compChoice = "rock"
                print(f"KNLWOW I VIILL CHOSERING {compChoice}!!!!!!")
            else:
                print("wtf")








    if scamming != 1:

        print(randomBrain)
        time.sleep(2)
        for x in range(randomTime):

            time.sleep(1)
        print(f"I FELL like u thnking {randomSaying}>?!")
        time.sleep(2)

        print(f"So I VILL CHOOSE of JUOURcE tHe {compChoice}!!!")
        time.sleep(2)

        print()
        print(f"You chose: {userChoice}! He chose: {compChoice}!")
        print()
        time.sleep(3)



    if userChoice == compChoice:
        print("\nVAT WE vIED>?, I WILL NOT VET THIS ONE LIDE BETA GEETahjh!!")
        time.sleep(2)
        print("You tied! lock in and shit on this dumbass.")
        continue
    elif userChoice == "rock" and compChoice == "scissors":
        print(randomLoseDialog)
        time.sleep(2)
        computerLife -= 1
        print("Dumbass has lost a life!\n")
        time.sleep(2)
        print(f"You have {userLife} many lives left!\nHe has {computerLife} many lives left!")
        time.sleep(3)
    elif compChoice == "rock" and userChoice == "scissors":
        print(randomDialog)
        time.sleep(2)
        userLife -= 1
        print("You lost a life to a dumbass!\n")
        time.sleep(2)
        print(f"You have {userLife} many lives left!\nHe has {computerLife} many lives left!")
        time.sleep(3)
    elif userChoice == "rock" and compChoice == "paper":
        print(randomDialog)
        time.sleep(2)
        userLife -= 1
        print("You lost a life to a dumbass!\n")
        time.sleep(2)
        print(f"You have {userLife} many lives left!\nHe has {computerLife} many lives left!")
        time.sleep(3)
    elif userChoice == "paper" and compChoice == "rock":
        print(randomLoseDialog)
        time.sleep(2)
        computerLife -= 1
        print("Dumbass has lost a life!\n")
        time.sleep(2)
        print(f"You have {userLife} many lives left!\nHe has {computerLife} many lives left!")
        time.sleep(3)
    elif userChoice == "paper" and compChoice == "scissors":
        print(randomDialog)
        time.sleep(2)
        userLife -= 1
        print("You lost a life to a dumbass!\n")
        time.sleep(2)
        print(f"You have {userLife} many lives left!\nHe has {computerLife} many lives left!")
        time.sleep(3)
    elif userChoice == "scissors" and compChoice == "paper":
        print(randomLoseDialog)
        time.sleep(2)
        computerLife -= 1
        print("Dumbass has lost a life!\n")
        time.sleep(2)
        print(f"You have {userLife} many lives left!\nHe has {computerLife} many lives left!")
        time.sleep(3)
    else:
        print("wtf")





if userLife == 0 and computerLife == 3:
    print("GET 3 STOCKKKEDDDDD EASZZZZYZYZYZYYZYZYYYYYYYYYY!!!!!!")
elif userLife == 3 and computerLife == 0:
    print("Congrats, you just shit on a real dumbass! dumbass!")
elif userLife == 0:
    print("Congrats, you just lost to a real dumbass!")
else:
    print("Congrats, you just beat a real dumbass! dumbass!")