# Created by Veronica Schmidt
# Last updated on December 6, 2026
# Simple program to randomly select a set of monster or creature traits; could be used for worldbuilding for a book or game

import random

yesOptions = ["y", "yes", "yep", "yeah", "yes please", "sure", "absolutely", "yeah sure", "yeah, sure", "yes, thank you", "why not"]
noOptions = ["n", "no", "nope", "nah", "no thanks", "not a chance", "no way", "absolutely not", "no thank you", "no, thank you", "what? no"]

environmentList = ["the forest", "the desert", "a cliff", "the ocean", "the tundra", "the plains", "the jungle", "the artic", "the clouds/sky", "the swamp", "lakes", "rivers", "caves"]
sizeList = ["tiny", "small", "medium", "large", "huge", "enormous"]
dietList = ["meat", "plants", "insects", "meat and plants", "sunlight", "emotions", "knowledge"]
skinList = ["fur", "scales", "skin", "gel", "plant matter", "elemental material"]
limbsList = ["0", "2", "4", "6", "8 or more"]
headsList = ["0", "1", "2", "3", "4 or more"]
intelligenceList = ["has animal-level intelligence", "is intelligent, for an animal", "has human-level intelligence", "is superintelligent"]
weaponsList = ["fists", "spikes", "horn(s)", "claws", "teeth/fangs/tusks", "venom", "a breath attack", "a mental attack", "a literal weapon", "a superpower", "a sound attack", "its physical weight"]
abilitiesList = ["flight", "telepathy", "night vision", "echolocation", "phasing through solid objects", "underwater breathing", "camouflage/invisibility", "telekinesis", "perfect mimicry", "mind reading"]
tacticsList = ["brute force", "hiding/stealth", "intelligent maneuvers", "intimidation", "pack tactics"]
sociabilityList = ["alone", "in pairs", "in small groups", "in large groups", "in a horde/swarm"]
predationList = ["the bottom of the food chain", "prey", "a predator", "a top predator"]
levelList = ["very low", "low", "medium", "high", "very high"]

keepGoing = "y"

while keepGoing in yesOptions:

    environment = random.choice(environmentList)
    size = random.choice(sizeList)
    diet = random.choice(dietList)
    skin = random.choice(skinList)
    limbs = random.choice(limbsList)
    heads = random.choice(headsList)
    physicalLevel = random.choice(levelList)
    mentalLevel = random.choice(levelList)
    intelligence = random.choice(intelligenceList)
    weapons = random.choice(weaponsList)
    abilities = random.choice(abilitiesList)
    tactics = random.choice(tacticsList)
    sociability = random.choice(sociabilityList)
    predation = random.choice(predationList)

    print("------------------------------")
    print("The creature lives in " + environment)
    print("It is " + size + " size")
    print("It eats " + diet)
    print("It has " + skin + " for skin")
    print("It has " + limbs + " limbs")
    print("It has " + heads + " head(s)")
    print("Its physical prowess is " + physicalLevel)
    print("Its mental prowess is " + mentalLevel)
    print("Within that mental prowess, it " + intelligence)
    print("In combat, it uses " + weapons)
    print("If it has a special ability, it is " + abilities)
    print("It prefers to use " + tactics)
    print("It lives " + sociability)
    print("It is considered " + predation)
    print("------------------------------")

    keepGoing = input("Generate another? ")
