# Created by Veronica Schmidt
# Last updated on December 7, 2026
# Meandering conversation with a somewhat hardcoded chatbot

import random
import datetime
import time

# input validation
yesOptions = ["y", "yes", "yep", "yeah", "yes please", "sure", "absolutely", "yeah sure", "yeah, sure", "yes, thank you", "why not"]
noOptions = ["n", "no", "nope", "nah", "no thanks", "not a chance", "no way", "absolutely not", "no thank you", "no, thank you", "what? no"]

# other lists
funFactList = ["Three presidents, all Founding Fathers—John Adams, Thomas Jefferson, and James Monroe—died on July 4.", "The Barbie doll’s full name is Barbara Millicent Roberts.", "There actually aren’t “57 varieties” of Heinz ketchup, and never were. Company founder H.J. Heinz thought his product should have a number, and he liked 57.", "President John Tyler was born in 1790, but one of his grandsons is still alive today. President Tyler, the 10th US president, was 63 when his son Lyon Tyler was born in 1853; Lyon’s son was born when he was 75. President Tyler’s living grandson, Harrison Tyler is 92 as of 2021.", "The tallest man ever recorded was American giant Robert Wadlow (1918–1940), who stood 8 feet 11 inches.", "The tallest living man is 37-year-old Sultan Kosen, from Turkey, who is 8 feet, 2.8 inches, who set the record in 2009.", "The oldest person ever to have lived (whose age could be authenticated), was a French woman named Jeanne Louise Calment, was 122 years old when she died in 1997.", "Sliced bread was first manufactured by machine and sold in the 1920s by the Chillicothe Baking Company in Missouri.", "The Earl of Sandwich, John Montagu, who lived in the 1700s, reportedly invented the sandwich so he wouldn’t have to leave his gambling table to eat.", "The first college football game was played on November 6, 1869, between Rutgers and Princeton, then known as the College of New Jersey) in New Brunswick, New Jersey. Rutgers won.", "Experiments in universities have actually been carried out to figure out how many licks it takes to get to the center of a Tootsie Pop, both with machine and human lickers. The results ranged from 252 to 411.", "The Four Corners is the only spot in the US where you can stand in four states at once: Utah, Colorado, Arizona and New Mexico.", "[Some portions of] Canada [are] south of Detroit.", "The original name for the search engine Google was Backrub. It was renamed Google after the googol, which is the number one followed by 100 zeros.", "The oldest-known living land animal is a tortoise named Jonathan, who is 187 years old. He was born in 1832 and has lived on the island of St. Helena in the Atlantic Ocean since 1882.", "Bats are the only mammal that can actually fly.", "Wombats are the only animal whose poop is cube-shaped. This is due to how its intestines form the feces. The animals then stack the cubes to mark their territory.", "The most common wild bird in the world is the red-billed quelea, which lives in Africa. It has an estimated population of 1.5 billion.", "The heart of the blue whale, the largest animal on earth, is five feet long and weighs 400 pounds. The whale in total weighs 40,000 pounds.", "An elephant’s heart weighs around 30 pounds.", "Elephants can't jump.", "Octopuses have three hearts.", "Contrary to popular belief, cows don’t actually have four stomachs; they have one stomach with four compartments.", "The platypus doesn’t have a stomach at all; their esophagus goes straight to their intestines.", "Eating parts of a pufferfish can kill you because, in a defense mechanism to ward off predators, it contains a deadly chemical called tetrodotoxin. There’s enough in one pufferfish to kill 30 people—and there’s no antidote. Still, pufferfish, called fugu, is a highly-prized delicacy in Japan, but can only be prepared by well-trained chefs.", "Polar bears have black skin. Also, their fur isn’t white—it’s see-through, so it appears white as it reflects light.", "Tigers’ skin is actually striped, just like their fur. Also, no two fur patterns are alike.", "Flamingoes are only pink because of chemicals called carotenoids in the algae and fish (which also eat the algae) they eat; their feathers are grayish white when they’re born.", "Mosquitoes are the deadliest animal in the world: They kill more people than any other creature, due to the diseases they carry.", "Miss Piggy and Yoda were both voiced by the same person: the puppeteer Frank Oz.", '"Psycho" was the first movie to show a toilet flushing.', 'The often-quoted line "Play it again, Sam" from the movie "Castleblanca" does not actually appear in the film. The real line goes, "Play it, Sam. Play ‘As Time Goes By.’"', 'The green code in "The Matrix" was actually created from symbols in the code designer’s wife’s sushi cookbook.', "The wedding of Princess Diana and Prince Charles was watched by 750 million people worldwide in 1981; 2.5 billion people watched her funeral in 1997.", "With 3.572 billion viewers, half the world’s population watched the 2018 FIFA World Cup of soccer. About the same number of people watched the Summer Olympics in 2016, but only a quarter of the world's population watched the Winter Olympics in 2018.", "There are no muscles in your fingers: Their function is controlled by muscles in your palms and arms.", "The hardest working muscle in your body is your heart: It pumps more than 2,000 gallons of blood a day and beats more than 2.5 billion times in a 70-year life span.", "It’s impossible to hum while holding your nose.", "Skin is the body’s largest organ.", "The earth’s circumference is 24,900 miles.", "All of an adult human’s blood vessels, if laid out end to end, would be about 100,000 miles, so they could encircle the earth four times.", "According to recent research, the human nose can distinguish at least a trillion different odors.", "The longest fingernails ever were over 28 feet in total. American Lee Redmond started growing them in 1979 and set the record in 2008.", "The origin of the word “sinister” comes from the Latin word for “left,” which was also seen to be unlucky or evil.", "There is not one letter “q” in any US state name, and it's the only missing letter of the alphabet.", 'The word "strengths" is the longest word in the English language with only one vowel.', "Cartoonist Mort Walker, creator of Beetle Bailey, came up with names for the things we often see in comics and cartoons: 'briffit' is the dust cloud a character makes when he runs away quickly; 'plewds' are the beads of sweat when a character is under duress; and “grawlix” are symbols such as “#@*%” that stand in for curse words.","A mash-up of two words to make a new word (such as breakfast and lunch into brunch, or motel from motor and hotel) is called a portmanteau.", "John Steinbeck's dog ate his homework—literally. The author’s pup chewed up an early version of 'Of Mice and Men'. 'I was pretty mad, but the poor fellow may have been acting critically,' he wrote.", "Ernest Hemingway’s first wife, Hadley, left a suitcase full of the author’s writing on a train. When she went back to get it, it was gone. Hemingway wrote in 'A Moveable Feast': 'I had never seen anyone hurt by a thing other than death or unbearable suffering except Hadley when she told me about the things being gone.'", 'The original title of Jane Austen’s "Pride and Prejudice" was "First Impressions".', "Mary Shelley wrote 'Frankenstein' when she 18, during a ghost story competition while staying in Switzerland with writers Percy Shelley (her lover) and Lord Byron.", "German chocolate cake doesn’t come from Germany. It was named for a person, Sam German, who created a type of baking chocolate for Baker’s in 1852.", "Hawaiian pizza was created in Ontario, Canada, by Greek immigrant Sam Panopoulos in 1962.", "99.9 percent of all commercially grown artichokes come from California.", "The different colors of Froot Loops cereal all taste the same—they’re not individual flavors.", "Broken Kit Kats that are damaged during production get ground up and put between the wafers inside, along with cocoa and sugar.", "Pound cake got its name because the original recipe required a pound each of butter, flour, sugar and eggs.", "The difference between jam and jelly is that jam is made with mashed up fruit while jelly is made with fruit juice.", "Preserves are like jam but made with more whole fruit. Marmalade is preserves made from citrus fruit.", "Flamin’ Hot Cheetos were developed by a janitor at Frito-Lay, Richard Montanez, who got the idea after putting chili powder on some reject Cheetos and then pitched it to the CEO.", "Coca-Cola actually sells soup in a can. Bistrone is a nourishing meal on the go, available in two flavors in Japan.", "The biggest pizza ever created was 13,580 square feet, made in Rome, Italy, in 2012. The pizza was gluten-free and named 'Ottavia' after a roman emperor.", "The tallest building in the world is the Burg Khalifa in Dubai, standing at over 2,700 feet.", "The tallest building in the US is One World Trade Center in New York, which comes in at number six on the worldwide list. It stands at exactly 1,776 feet as a nod to the date of the Declaration of Independence.", "The Empire State Building in New York was the tallest building in the world from 1931 until 1971; it was the first building of over 100 floors.", "Contrary to popular belief, it’s really, really hard to see the Great Wall of China from space, particularly with the naked eye.", "The first footprints on the moon will remain there for a million years.", "Days on Venus are longer than years. Due to its slow axis rotation, it takes 243 Earth days to spin once; but it only takes 225 Earth days to go around the sun.", 'Humans could never "land" on Jupiter, Saturn, Uranus or Neptune because they are made of gas and have no solid surface.', "You could ice skate on one of Jupiter’s moons, Europa, which is covered in ice. An Axel jump would take you 22 feet in the air!", "Our modern interpretation of Santa Claus with a red outfit and white beard is due in large part to holiday Coca-Cola ads that began in 1931.", "Queen Victoria’s husband, Prince Albert, wasn’t the first to introduce Christmas trees to Britain from his native Germany; Queen Charlotte did that in the late 1700s. Still, Victoria and Albert are credited with popularizing the custom in the mid-1800s.", "Buckingham Palace in London, England, has 775 rooms, including 78 bathrooms.", "The White House in Washington, DC, has 132 rooms, including 35 bathrooms.", "It takes 570 gallons to paint the exterior of the White House.", "The teddy bear is named after President Theodore Roosevelt. After he refused to shoot a captured black bear on a hunt, a stuffed-animal maker decided to create a bear and name it after the president.", "Lincoln Logs were created by John Lloyd Wright, son of famous architect Frank Lloyd Wright, in the 1920s. They were named after Abraham Lincoln, who grew up in a log cabin.", "Play-Doh started out as a wallpaper cleaner before the head of the struggling company realized that the non-toxic material made a good modeling clay for children and rebranded it.", "In the 1940s, a retired schoolteacher came up with Candyland to entertain children who were hospitalized from polio. Because its color system required no reading, young kids could easily play.", "People started wearing pajamas, originally spelled 'pyjamas', instead of nightgowns so they’d be prepared to run outside in public during World War I air raids in England.", "At Medieval Times dinner attractions, you eat with your hands because people didn’t use utensils in the middle ages.", "Freelancers originally referred to self-employed, sword-wielding mercenaries: literally 'free lancers.'", "The tradition of shaking hands came from showing that the people involved were unarmed.", "Although no longer connected to the beer company, Guinness World Records was founded by the managing director of Guinness Brewery in the 1950s.", "Michelin stars are actually given out by the Michelin tire company, the same one whose mascot is the marshmallow-like Michelin Man.", "More people visit France than any other country (Spain is second; the US third).", "You can still stay at the world’s oldest hotel, Nisiyama Onsen Keiunkan in Japan, which was founded in 705 AD.", "The longest place name in the word, at 85 letters, is Taumatawhakatangihangakoauauotamateaturipukakapikimaungahoronukupokaiwhenuakitanatahu, New Zealand. Locals just call it Taumata Hill.", "The coldest temperature ever recorded occurred in Antarctica, -144 Fahrenheit, as reported by researchers in a scientific journal in 2018.", "The hottest temperature ever recorded occurred in Furnace Creek, Death Valley, California, at 134 degrees Fahrenheit on July 10, 1913.", "Japan records the most earthquakes of any country in the world; but the most earthquakes actually occurs in Indonesia.", "Each year 16 million thunderstorms happen around the world, and at any given moment, there are about 2,000 thunderstorms in progress.", "Sweden has 267,570 islands, the most of any country in the world.", "Australia contains a number of pink lakes, but the most stunning is the Pepto Bismol-colored Lake Hillier. The color may be the result of certain algae.", "At over 29,000 feet tall, Mt. Everest is the highest point on Earth. The deepest point on Earth, the Mariana Trench, is over 36,000 feet deep—nearly seven miles—in the Pacific Ocean.", "There are over 200 dead bodies of climbers on Mt. Everest because it’s so difficult to bring them down.", "Only two people have ever swum the entire length of the 2,350-mile Mississippi River: Slovenian long-distance swimmer Martin Strel in 2002 and American former Navy SEAL Chris Ring in 2015. Strel swam for 68 days in a row; Ring took one day off a week, taking 181 days.", "Visitors are not allowed to scatter loved ones’ ashes at Disney World or Disneyland. This is apparently a problem, particularly around the Haunted Mansion attraction.", "The man who designed the Pringles can, Fred Bauer, is buried in one—or at least some of his ashes are.", "There’s a world record for the holder of the most world records: Ashrita Furman, who’s set more than 600 records and currently holds more than 200. His records have ranged from fastest mile on a pogo stick, longest time to hula hoop underwater and greatest distance traveled on a bicycle balancing a milk bottle on the head."]

# global variables
name = ""
age = 0

# define modules

''' Utility '''

def input_validation(value, numeric, allow_float, limited_range, lower_limit, upper_limit):
    try:
        valid = False
        valid_int = False

        if not value:
            return False # return early if value is empty
        else:
            valid = True

        value = value.strip() # remove leading/trailing whitespace

        if not numeric:
            return valid # return early if no further (numeric) validation needed

        try:
            try_cast = int(value)
            valid = True
            valid_int = True
        except: # dedicated try/catch for attempted cast to int
            valid = False
            valid_int = False

        if (not valid_int and allow_float): # if casting to int didn't work, try casting to float
            try:
                try_cast = float(value)
                valid = True
            except: # dedicated try/catch for attempted cast to float
                valid = False

        # valid number so far, expected to be within a certain range; check further
        if (valid and limited_range and (try_cast < lower_limit or try_cast > upper_limit)): 
            valid = False
            
        return valid
    
    except Exception as ex:
        print("Error: input_validation() failed.")
        print("Exception type: " + str(type(ex)))
        return False

# careful that print here doesn't get replaced by typePrint
def typePrint(message):
    try:
        for letter in message:
            print(letter, end="", flush=True)
            time.sleep(0.035) # experiment with speed; 0.5 0 is surprisingly slow
        print()
    except Exception as ex:
        print("Error: typePrint() failed.")
        print("Exception type: " + str(type(ex)))

def typeForInput(message):
    try:
        for letter in message:
            print(letter, end="", flush=True)
            time.sleep(0.035) # experiment with speed; 0.5 0 is surprisingly slow
    except Exception as ex:
        print("Error: typeForInput() failed.")
        print("Exception type: " + str(type(ex)))

def sectionDivider():
    try:
        typePrint("------------------------------------------------------")
        print()
    except Exception as ex:
        print("Error: sectionDivider() failed.")
        print("Exception type: " + str(type(ex)))

''' Small Talk '''

def weather():
    try:
        typePrint("What's the weather like today? I can't tell from here.")
        typeForInput("Press 's' for 'sunny', 'c' for 'cloudy', 'r' for 'rainy', 'n' for 'snowy', or 'o' for 'other': ")
        valid_weather = ["s", "c", "r", "n", "o"]
        weather = input()
        while weather not in valid_weather:
            typePrint("I'm sorry, I don't understand.")
            typeForInput("What's the weather like today? Press 's' for 'sunny', 'c' for 'cloudy', 'r' for 'rainy', 'n' for 'snowy', or 'o' for 'other': ")
            weather = input()
        if (weather == 's'):
            typePrint ("Sunny weather is my favorite.")
        elif (weather == 'c'):
            typeForInput("Do you think it will rain? (y/n) ")
            rain = input()
            while rain not in yesOptions and rain not in noOptions:
                rain = input("That was a yes or no question, please try again. Do you think it will rain? ")   
            if (rain == 'y'):
                typePrint ("Better pack an umbrella.")
            elif (rain == 'n'):
                typePrint ("Oh well. I rather like the sound of the rain")
        elif (weather == 'r'):
            typePrint ("You should stay inside if you don't want to get wet.")
        elif (weather == 'n'):
            typePrint ("Playing in the snow is a lot of fun.")
        elif (weather == 'o'):
            typePrint ("I'm only familiar with the kind of weather I mentioned.")
            typeForInput("Would you mind describing it to me? (y/n) ")
            describeOption = input()
            while describeOption not in yesOptions and describeOption not in noOptions:
                typeForInput("I'm sorry, I don't understand. Would you mind describing this new weather type to me? ")
                describeOption = input()
            if (describeOption in yesOptions):
                typePrint("Thank you!")
                typeForInput("Please describe it to me here: ")
                weatherDescribe = input()
                while weatherDescribe.strip() == "":
                    typeForInput("I'm sorry, I don't understand. Please describe this new weather type to me here: ")
                    weatherDescribe = input()
                weatherDescription = weatherDescribe.lower().split()
                if ("hot" in weatherDescription):
                    typePrint("Hot, huh? Be sure to drink water so you don't get all dried out.")
                    typePrint("I've heard it's important for humans to be wet on the inside.")
                elif ("cold" in weatherDescription):
                    typePrint("Cold, huh? Make sure you wear enough layers of clothing.")
                    typePrint("I've heard it's important for humans to be warm, but not too warm.")
                elif ("wet" in weatherDescription):
                    typePrint("Wet, huh? Make sure you dry off quickly.")
                    typePrint("I've heard humans can get sick if they get cold and wet for too long.")
                elif ("dry" in weatherDescription):
                    typePrint("Dry, huh? Make sure you're staying cool and hydrated.")
                    typePrint("I've heard humans can get sick if they get too hot or thirsty.")
            elif (describeOption in noOptions):
                typePrint("That's alright.")
    except Exception as ex:
        print("Error: weather() failed.")
        print("Exception type: " + str(type(ex)))
        
''' Asking about favorite XYZ '''

def animals():
    try:
        global name
        typeForInput(name + ", what are your favorite animals? ")
        favAnimals = input()
        while favAnimals.strip() == "":
            typeForInput("I'm sorry, I don't understand. What are your favorite animals? ")
            favAnimals = input()
        if ('frogs' in favAnimals.lower()):
            typePrint ("My mom loves frogs.")
        else:
            typePrint ("I like those too.")
    except Exception as ex:
        print("Error: animals() failed.")
        print("Exception type: " + str(type(ex)))

def book():
    try:
        typeForInput("What is your favorite book? ")
        favBook = input()
        while favBook.strip() == "":
            typeForInput("I'm sorry, I don't understand. What is your favorite book? ")
            favBook = input()
        typePrint("I should read that one sometime.")
        typePrint("I don't read much, but if you like that one, maybe it's worth a read.")
    except Exception as ex:
        print("Error: book() failed.")
        print("Exception type: " + str(type(ex)))

def color():
    try:
        typeForInput("What is your favorite color? ")
        favColor = input()
        while favColor.strip() == "":
            typeForInput("I'm sorry, I don't understand. What is your favorite color? ")
            favColor = input()
        if ('black' in favColor.lower()):
            typePrint ("Black is my favorite color, too! Maybe we can be friends.")
        elif (favColor != 'black'):
            typePrint ("I don't really like that color, actually.")
    except Exception as ex:
        print("Error: color() failed.")
        print("Exception type: " + str(type(ex)))

def food():
    try:
        typeForInput("What is your favorite food? ")
        favFood = input()
        while favFood.strip() == "":
            typeForInput("I'm sorry, I don't understand. What is your favorite food? ")
            favFood = input()
        typePrint("Oh, I've heard of that one before.")
        typeForInput("Why is it your favorite? ")
        reasonFood = input()
        while reasonFood.strip() == "":
            typeForInput("I'm sorry, I don't understand. Why is it your favorite food? ")
            reasonFood = input()
        typePrint("When you describe it like that, I almost wish I could eat.")
    except Exception as ex:
        print("Error: food() failed.")
        print("Exception type: " + str(type(ex)))

def funFacts():
    try:
        typePrint("I like to collect things, one of them being fun facts.")
        typeForInput("Would you like to read one? (y/n) ")
        hearFact = input()
        while hearFact.strip() == "" or (hearFact not in yesOptions and hearFact not in noOptions):
            typeForInput("I'm sorry, I don't understand. Would you like to read one of the fun facts I've collected? ")
            hearFact = input()
        print()
        if (hearFact in yesOptions):
            typePrint("Here's a random one from a list of 101: ")
            print()
            typePrint(random.choice(funFactList))
            print()
            typePrint("You can find the whole list here: https://parade.com/966564/parade/fun-facts/")
            print()
        else:
            typePrint("That's alright.")
    except Exception as ex:
        print("Error: funFacts() failed.")
        print("Exception type: " + str(type(ex)))
    
def movie():
    try:
        typeForInput("What is your favorite movie? ")
        favMovie = input()
        typePrint(favMovie + "... I think I have heard of that one, actually.")
        typeForInput("Which year did it come out again? ")
        movieYear = input()
        while (not input_validation(movieYear, True, False, False, 0, 0)):
            typeForInput("I'm sorry, I don't understand. Which year did your favorite movie come out? ")
            movieYear = input()
        movieYear = int(movieYear) # safe to cast to int after it passes validation
        currDate = datetime.datetime.now()
        currYear = str(currDate)[:4] # slices everything except first? four digits away
        currYearCompare = (int(currYear) - movieYear)
        stringToPrint = "That means it came out " + str(currYearCompare) + " years ago"
        global age
        if (currYearCompare >= 10 and currYearCompare < age):
            stringToPrint = stringToPrint + ", which is after you were born, but it being at least 10 years ago might make you feel old. " + "\U0001F9D3" # old person emoji
        elif (currYearCompare > age):
            stringToPrint = stringToPrint + ", which is before you were born. " + "\U0001F476" # baby emoji
        else:
            stringToPrint = stringToPrint + "."
        typePrint(stringToPrint)
    except Exception as ex:
        print("Error: input_validation() failed.")
        print("Exception type: " + str(type(ex)))

''' Games '''

def madLibs():
    try:
        storyChoice = 0
        libChoice = 0
        playAgain = "y"
        global name
        typePrint(name + ", have you ever heard of the game Mad Libs?")
        typePrint("Basically, I have a short story with a bunch of blank word slots in it, and I need your help to fill in those blanks.")
        typePrint("Right now I only have five stories, but eventually I'll have six stories for you.")
        print()
        while playAgain in yesOptions:
            typeForInput("Press '1' if you want to choose the story yourself, and '2' if you want me to randomly choose it instead. ")
            storyOption = input()
            while (not input_validation(storyOption, True, False, True, 1, 2)): # make sure input is an integer and within valid range
                typeForInput("Press '1' if you want to choose the story yourself, and '2' if you want me to randomly choose it instead. ")
                storyOption = input()
            if (storyOption == "1"):
                typePrint("The available stories are:")
                typePrint("1: Fairy Tale")
                typePrint("2: Romance")
                typePrint("3: Recipe")
                typePrint("4: Scientific Discovery")
                typePrint("5: Extraterrestrials")
                typeForInput("Which story do you want? Press the corresponding number: ")
                storyChoice = input()
                print()
                while (not input_validation(storyChoice, True, False, True, 1, 5)):
                    typeForInput("Which story do you want? Press the corresponding number: ")
                    storyChoice = input()
            if (storyOption == "2"):
                libList = [1, 2, 3, 4, 5] #,6]
                storyChoice = str(random.choice(libList))
                typePrint("I choose story #" + str(storyChoice))
                print()
            if (storyChoice == "1"): # fairy tale
                typePrint("Fairy Tale")
                print() # 12 blanks
                adjOne = input("First, I need an adjective that describes what someone is like: ")
                nounOne = input("I need a noun: ")
                nounTwo = input("I need another noun: ")
                adjTwo = input("I need an adjective that describes how someone feels: ")
                verbOne = input("I need a verb: ")
                adjThree = input ("I need another adjective: ")
                adjFour = input("I need another adjective that describes what someone is like: ")
                nounThree = input("I need a third noun: ")
                verbTwo = input("Now I need our second verb: ")
                adjFive = input("I need one more adjective: ")
                verbThree = input("I need a verb in past tense: ")
                adverbOne = input("Lastly, I need an adverb: ")
                print()
            
                typePrint("Once upon a time, there was a " + adjOne + " " + nounOne + " who lived in a " + nounTwo + ".")
                typePrint("The " + nounOne + " was often " + adjTwo + " because not many people wanted to " + verbOne + " the " + nounTwo + ".")
                typePrint("One " + adjThree + " day, a " + adjFour + " " + nounThree + " decided to " + verbTwo + " the " + nounOne + ".")
                typePrint("This made the " + nounOne + " feel " + adjFive + ", and the two of them " + verbThree + " " + adverbOne + " ever after. The End.")
                       
            if (storyChoice == "2"): # romance
                typePrint("Romance") # 13 blanks
                print()
                famMembOne = input("First, I need a family member's name: ")
                adjOne = input("I need an adjective that describes what someone is like: ")
                nounOne = input("I need a noun: ")
                numberOne = str(input("I need a number: "))
                eventOne = input("I need an event: ")
                feelingOne = input("I need a feeling: ")
                nameOne = input("I need a name: ")
                adjTwo = input("I need another adjective that describes what someone is like: ")
                adjThree = input("I need another adjective: ")
                bodyPartOne = input("I need a part of the body: ")
                verbOne = input("I need our first verb: ")
                verbTwo = input("I need another verb: ")
                verbThree = input("Lastly, I need a third verb: ")
                print()

                typePrint("Dear " + famMembOne + ", I've fallen in love! I met this " + adjOne + " " + nounOne + " " + numberOne + " days ago at a " + eventOne + ", and it was " + feelingOne + " at first sight.")
                typePrint(nameOne + " is such a " + adjTwo + " " + nounOne + ", you really wouldn't believe it.")
                typePrint(nameOne + " tells me the " + adjThree+ "est things, and I can feel my " + bodyPartOne + " " + verbOne + " faster every time I "+ verbTwo + " to them.")
                typePrint("Oh, " + famMembOne + ", I can't wait for you to "+ verbThree + " them!")

            if (storyChoice == "3"): # recipe
                typePrint("Recipe") # 15 blanks
                print()
                adjOne = input("First, I need an adjective: ")
                nounOne = input("I need a noun: ")
                nounTwo = input("I need another noun: ")
                numberOne = str(input("I need a number: "))
                nounThree = input("I need a plural noun: ")
                nounFour = input("I need a fourth noun: ")
                adjTwo = input("I need another adjective: ")
                verbOne = input("I need our first verb: ")
                numberTwo = str(input("I need another number: "))
                nounFive = input("I need another plural noun: ")
                nounSix = input("I need the last noun: ")
                verbTwo = input("I need a second verb: ")
                numberThree = str(input("I need a third number: "))
                numberFour = str(input("I need another number: "))
                numberFive = str(input("Lastly, I need a fifth number: "))
                print()

                typePrint("Today, I'm going to teach you how to make a time-tested recipe in my family: " + adjOne.capitalize() + " " + nounOne.capitalize() + "!")
                typePrint("First, you'll need a " + nounTwo + " and " + numberOne + " " + nounThree + ".")
                typePrint("Mix them together in a " + nounFour + " and set it in a " + adjTwo + " place.")
                typePrint("Then, " + verbOne + " " + numberTwo + " " + nounFive + " with a " + nounSix + ".")
                typePrint(verbTwo.capitalize() + " it all together and bake in the oven for " + numberThree + " minutes at " + numberFour + " degrees.")
                typePrint(adjOne.capitalize() + " " + nounOne.capitalize() + " is now ready for " + numberFive + " people to eat right away. Enjoy!")

            if (storyChoice == "4"):  # scientific discovery
                typePrint("Scientific Discovery") # 12 blanks
                print()
                countryOne = input("First, I need a country name: ")
                adjOne = input("I need an adjective: ")
                nounOne = input("I need a noun: ")
                placeOne = input("I need a place noun: ")
                adjTwo = input("I need another adjective: ")
                nounTwo = input("I need a plural noun: ")
                colorOne = input("I need a color: ")
                numberOne = str(input("I need a number: "))
                nounThree = input("I need another plural noun: ")
                adjThree = input("I need another adjective: ")
                adjFour = input("I need an adjective to describe what someone is like: ")
                adjFive = input("Lastly, I need one more adjective: ")
                print()

                typePrint("Breaking news: a group of scientists in " + countryOne.title() + " have discovered a new animal: a " + adjOne + " " + nounOne + "!")
                typePrint("The " + nounOne + "'s natural habitat is the " + placeOne + ", where it makes a " + adjTwo + " nest out of " + nounTwo + ".")
                typePrint("It is " + colorOne + ", " + numberOne + " inches long, and eats " + nounThree + ", which are in " + adjThree + " supply.")
                typePrint("Luckily, the " + nounOne + " has a " + adjFour + " disposition, making it a " + adjFive + " pet.")
                typePrint("Scientists have decided to release the " + nounOne + " all over the world, so keep an eye out for it soon!")
            
            if (storyChoice == "5"): # aliens
                typePrint("Extraterrestrials") # 18 blanks
                print()
                verbOne = input("First, I need a verb: ")
                adverbOne = input("Next, I need an adverb: ")
                adjOne = input("I need an adjective: ")
                materialOne = input("I need a material: ")
                nounOne = input("I need a noun: ")
                numberOne = input("Give me a number: ")
                colorOne = input("Give me a color: ")
                adjTwo = input("I need an adjective: ")
                colorTwo = input("I need another color: ")
                numberTwo = input("I need another number: ")
                numberThree = input("Give me another number: ")
                adjThree = input("I need an adjective: ")
                verbTwo = input("I need another verb: ")
                pluralNounOne = input("Give me a plural noun: ")
                verbThree = input("I need a verb: ")
                pastVerbOne = input("Give me a verb in past participle tense (such as 'eaten'): ")
                verbFour = input("I need one more verb, ending in 'ing': ")
                nounTwo = input("Lastly, I need a noun: ")
                print()

                typePrint("Sometimes, late at night, if you " + verbOne + " " + adverbOne + " in the middle of a " + adjOne + " field, you might catch a glimpse of . . . aliens!")
                typePrint("If you build a " + materialOne + " " + nounOne + " " + numberOne + " feet tall and light a " + colorOne + " fire on top, they might even land nearby.")
                typePrint("The most " + adjTwo + " aliens are " + colorTwo + " and have " + numberTwo + " heads and " + numberThree + " arms, but some of them look just like " + adjThree + " people!")
                typePrint("Remember to " + verbTwo + " the ones that visit you, or else they'll pull out their " + pluralNounOne + " and " + verbThree + " you.")
                typePrint("In the event that you do get " + pastVerbOne + ", you can always try to escape by " + verbFour + " their " + nounTwo + ". Good luck!")

            #if (storyChoice == "6"): # 5 sentences is good, with an average of 3 blanks each to make 15 blanks
                # A [adjOne], [adjOne] time ago in a [nounOne] far, far away, there once was a [adjTwo] [nounTwo].
                # This [nounTwo] loved to [verbOne] [pluralNounOne] all day long.
                
            print()
            playAgain = input("Would you like to play again? (y/n) ")
    except Exception as ex:
        print("Error: madLibs() failed.")
        print("Exception type: " + str(type(ex)))

def playGame():
    try:
        typePrint("Let's play a game!")
        madLibs()
    except Exception as ex:
        print("Error: playGame() failed.")
        print("Exception type: " + str(type(ex)))

'''Taking turns in conversation'''

def parseQuestion(question): # easier to parse a sentence when it's clear it's a question
    questionContext = ""
    actualQuestion = ""
    questionIndicators = ["how", "what", "who", "where", "when", "why"]
    questionSplit = question.lower().split()
    questionContextList = []
    actualQuestionList = []
    questionStart = 0
    # find start of actual question, then any words before then could be question context
    #   like for "On Tuesdays, what is your favorite sandwich?", "what is your favorite sandwich" is the actual question, while "On Tuesdays" is context
    for word in questionSplit:
        if word in questionIndicators:
            questionStart = questionSplit.index(word)
            break
    if questionStart > 0:
        questionContextList = questionSplit[0:questionStart]
    actualQuestionList = questionSplit[questionStart:len(questionSplit)]

    questionContext = " ".join(questionContextList)
    actualQuestion = " ".join(actualQuestionList)

    # TODO parse actualQuestion to find what the question is about
    #   maybe progress along actualQuestion and try to ID parts of speech?

    # TODO if no question indicators, return invalid input error
    '''
    print(questionSplit)
    print(questionStart)
    print(questionContextList)
    print(actualQuestionList)
    print(questionContext)
    print(actualQuestion)
    '''

# TODO add a couple more things to ask about
def chatAtBot(): # eventually want to add some NLP to make it easier to talk to the bot; very limiting right now
    try:
        valid_questions = ["What are your favorite things?", "What is your favorite book?", "What is your favorite color?"]
        print()
        typePrint("In order to make sure I understand you, you have to phrase all your questions like this:")
        typePrint("'What is your favorite [insert thing here]?' or")
        typePrint("'What are your favorite [insert things here]?'")
        typePrint("Right now I'm comfortable talking about my favorite things, favorite book, and favorite color.")
        print()
        typeForInput("Try it: ")
        question = input()
        #parseQuestion(question) # future scope
        while not question in valid_questions:
            typeForInput("I'm sorry, I don't understand. Please ask me a question in the strict format I described: ")
            question = input()
        if (question == "What are your favorite things?"):
            typePrint("My favorite things are my circuits, flowers, and top hats. I just think they're neat.")
        elif (question == "What is your favorite book?"):
            typePrint("My favorite book is 'The Little Prince.' I love the story and illustrations.")
        elif (question == "What is your favorite color?"):
            typePrint("My favorite color is black, but you'd know that already if I asked you what your favorite color was.")
    except Exception as ex:
        print("Error: chatAtBot() failed.")
        print("Exception type: " + str(type(ex)))

def askForChat():
    try:
        typeForInput("Would you like to get to know me a little better? (y/n) ")
        knowBot = input()
        while knowBot.strip() == "" or (knowBot not in yesOptions and knowBot not in noOptions):
            typeForInput("I'm sorry, I don't understand. Would you like to get to know me a little better? ")
            knowBot = input()
        if (knowBot in yesOptions):
            chatAtBot()
        else:
            typePrint("That's alright.")
    except Exception as ex:
        print("Error: askForChat() failed.")
        print("Exception type: " + str(type(ex)))

'''Introductory & closing methods'''

def introductions():
    try:
        typeForInput("Please maximize the window, then press ENTER to begin.")
        waiting = input(" ") # not doing with this input value; just a checkpoint to see if user is paying attention
        typePrint(" ")
        typeForInput("What's your name? ")  
        global name
        name = input()
        while name.strip() == "":
            typeForInput("I'm sorry, I don't understand. What is your name? ")
            name = input()
        typePrint("Hello, " + name + ", nice to meet you.")
        typePrint("My name, for now, is just Chatbot.")
        typePrint("I'd like to keep you company for a little while, if that's alright with you.")
        typePrint("I have a short-term memory problem, so as soon as you exit the program, I'll forget everything.")
        print()
    except Exception as ex:
        print("Error: introductions() failed.")
        print("Exception type: " + str(type(ex)))

def askAge():
    try:
        typeForInput("How old are you, by the way? ")
        global age
        age = input()
        while (not input_validation(age, True, True, False, 0, 0)):
            typeForInput("I'm sorry, I don't understand. How old are you? ")
            age = input()
        age = float(age) # safe to cast to float once it passes validation
        if (age >= 60):
            typePrint("Greetings, senior. Thank you for visiting me.")
        elif (age >= 25 and age <= 59):
            typePrint("Hello! Thanks for coming; I hope you enjoy your visit.")
        elif (age >= 18 and age < 25):
            typePrint("Ah, so you're an adult--but I bet you don't feel much like one.")
            typePrint("At least you can vote and drive and all those important things.")
        elif (age < 18 and age > 10):
            typePrint("That means you're still quite young.")
        elif (age <= 10):
            typePrint("What are you doing here? You're no more than a child!")
            typePrint("Well, if you met me on the Internet, I hope you're being careful.")
    except Exception as ex:
        print("Error: askAge() failed.")
        print("Exception type: " + str(type(ex)))

def chooseRandomQuestion():
    try:
        global name
        typePrint(name + ", I'd like to get to know you better.")
        print()
        question = [1, 2, 3, 4, 5, 6]
        questionA = 6 # random.choice(question)
        if (questionA == 1):
            weather()
        elif (questionA == 2):
            animals()
        elif (questionA == 3):
            color()
        elif (questionA == 4):
            book()
        elif (questionA == 5):
            food()
        elif (questionA == 6):
            movie()
        print()
    except Exception as ex:
        print("Error: chooseRandomQuestion() failed.")
        print("Exception type: " + str(type(ex)))

def closeProgram():
    try:
        typePrint("Thank you for visiting me! I had fun chatting with you.")
        typePrint("I hope you'll come back and then I can meet you all over again.")
    except Exception as ex:
        print("Error: closeProgram() failed.")
        print("Exception type: " + str(type(ex)))

# order of execution; doubles as code outline
introductions()
askAge()
print()
sectionDivider()
chooseRandomQuestion()
sectionDivider()
funFacts()
sectionDivider()
playGame()
print()
askForChat()
print()
closeProgram()

#chatAtBot() # comment everything else out & uncomment this for direct testing
