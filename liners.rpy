init 5 python:
    addEvent(Event(persistent.event_database, eventlabel="ocean_liners", category=['misc'], prompt="The ocean liner", pool=True, unlocked=True))

    addEvent(Event(persistent.event_database, eventlabel="ocean_liners_two", category=['misc'], prompt="Talking Liners", pool=True, unlocked=False))

label ocean_liners:
    m 1eua "Hey [player], I found this book that I've been reading recently."
    m 1eub "It's called The Liner: Retrospective & Renaissance, written by Philip Dawson."
    m 5esa "It covers the evolution of the ocean liner across 200 years, from its days in mail service..."
    m 5eub "...to becoming the premier mode of transportation across the Atlantic during the 19th and early to mid-20th centuries."
    m 2esa "I've seen many pictures of cruise ships, and I thought they looked nice enough."
    m 4sub "But then I saw pictures of ocean liners in that book, and I thought they looked much more visually appealing."
    m 1tub "My interest was definitely piqued afterwards, so I did a bit of digging around."
    m 3sub "And as it turns out, there were dozens of ocean liners throughout your history, [player], and they all looked beautiful."
    m "Of course, they still can't hold a candle to the beauty I exude, but let's not get carried away."
    m 6eta "Of all the ships I've read about, there were so many I could choose from."
    m 4eub "I decided to pick the ones I felt were the most important plus some freebies."
    m 1eub "This will be under the Talking Liners topic in the Miscellaneous category, so I can educate you on them any time you want."
    $ mas_unlockEVL("ocean_liners_two", "EVE")
    return

label ocean_liners_two:
    m "Which ocean liner did you want to learn about, [player]?"
    jump ship_menu

label ship_menu:
    menu:
        "The Pioneers":
            menu pioneers:
                "Oceanic":
                    m "By the late 1800s, the ocean liner had made great leaps in its development, but the public still had their reservations."
                    m "And who could blame them? Conditions aboard these ships were pretty bad."
                    m "Being stuffed into tiny cabins, often with no lighting, with rolling and vibrations making the journey unbearable."
                    m "Like, imagine you and me on a cruise date, and were stuffed into a room that was dark and barely had space for us to move."
                    m "Needless to say, a new standard of oceangoing travel needed to be set, "
                    extend "and the up-and-coming White Star Line did just this when they introduced the SS Oceanic."
                    m "The first in a class of six, Oceanic was modestly sized at 421 ft in length and 3,707 gross register tons."
                    m "She was powered by a single compound steam engine which was supplemented with four sails in a barque configuration."
                    m "However, where Oceanic and her sisters really stood out was in their accommodations."
                    m "The ships were designed to attract a greater number of emigrants alongside a smaller first-class complement."
                    m "The first-class cabins were roomier and positioned amidships rather than at the stern as was the case on older vessels."
                    m "This moved passengers away from the rolling and engine noise, making for a much more comfortable journey."
                    m "Among other features introduced was running water and electric bells to summon stewards..."
                    m "...and the portholes were also much bigger to allow more light to enter."
                    m "For both first and third-class, these were huge improvements compared to other ships they may have sailed on."
                    m "Oceanic also featured a dining saloon that could accomodate all 166 of its first-class."
                    m "She departed for her maiden voyage on March 2, 1871, though it was marred by bearing issues and a low passenger count."
                    m "These setbacks were only temporary, as Oceanic would soon start turning in profits for White Star."
                    m "She served the Liverpool to New York route for four years until being supplanted in 1875 by the SS Britannic."
                    m "From there she was charted by by the Occidental and Oriental Steamship Company for service in the Pacific Ocean."
                    m "For 20 years she sailed between San Francisco, Yokohama, and Hong Kong, before being returned to White Star in 1895."
                    m "It was here though that White Star decided to pull the plug on Oceanic; "
                    extend "she was sold and scrapped on the River Thames in 1896."
                    jump ask_again

                "Umbria":
                    m "One of the established names that White Star was looking to compete against on the Liverpool-New York route was Cunard Line."
                    m "By the 1880s, the success of the Oceanic-class spurred Cunard to introduce a ship to maintain their competitiveness."
                    extend " That's how the RMS Umbria came to be."
                    m "At 521 ft in length and 7,129 gross register tons, she and her sister Etruria were the largest liners then in service."
                    m "The pair were also the last Cunard ships to mount sails; Umbria herself was also the last Atlantic liner powered by a compound steam engine."
                    m "Uniquely, there were several aspects of her design that could allow her to be converted into a merchant cruiser if needed by the Royal Navy."
                    m "Internally, she upped the standards set by Oceanic, with rich Victorian wood-paneled saloons and comfortable quarters for its second-class passengers."
                    m "She even boasted refrigeration machinery to ensure that perishable food would last throughout the voyage."
                    m "Umbria entered service in 1884 and would serve the Liverpool - New York route well into the 1900s."
                    m "In 1887, she won the prestigious Blue Riband, making the eastbound crossing in 6 days and 4 hours at a speed of 19 knots."
                    m "Funnily enough, the previous record was held by her sister Etruria, and she ended up taking it back the following year."
                    m "In 1900, Umbria was charted by the British government during the Second Boer War to carry troops and the wounded."
                    m "She returned to passenger service aftwards and continued sailing for 10 more years until she was finally retired and scrapped in Scotland."
                    jump ask_again

                "City of New York":
                    m "A big issue with early ocean liners was their reliance on a single propeller shaft."
                    m "Being prone to failure, this was why they carried all those extra sails and rigging as backup propulsion."
                    m "That all changed when Inman Line's City of New York entered service in 1888."
                    m "She was designed to be the largest ship for the time, and boy, she certainly was, measuring 560 ft and coming in at 10,508 gross register tons."
                    m "Outwardly, she still looked old-fashioned with her three masts and long spar protruding from the bow, "
                    extend "but where she really stood out was in her propulsion."
                    m "City of New York was the first ship to carry triple-expansion steam engines, and she had two of them, each driving their own propeller shaft."
                    m "These engines were far more powerful than the older compound engines, and became commonplace on future ocean liners that were far larger than City of New York was."
                    m "With a max speed of 20 knots, she earned the westbound Blue Riband with a time of 5 days, 19 hours, and 57 minutes."
                    m "She also had much improved safety measures, with a double bottom and 15 transverse bulkheads along with one fore-aft across the entire length."
                    m "The interiors were also eye-catching, with decorated public rooms for first-class and airy dining spaces and lounges lit with natural light."
                    m "City of New York served well throughout the late 1880s before being sold to American Line in 1893 alongside her sister ship, the City of Paris."
                    m "Now renamed just to New York, she continued to serve her new owners until 1898, when she was chartered as an auxiliary cruiser for Spanish-American War."
                    m "Returning to civilian service in 1899, New York underwent an extensive refit in 1901 that saw new machinery installed and one of her funnels removed."
                    m "In 1912, while New York was docked in Southampton, the wake of the larger departing RMS Titanic tore her free of her moorings and drew her in."
                    m "Thanks to some quick thinking from Titanic's captain, a collision was narrowly avoided."
                    m "She would then be called up again for wartime service, this time as a troop transport when the United States entered World War I in 1917."
                    m "Following the war, she jumped between owners until finally being sold for scrap in 1922."
                    jump ask_again

                "Campania":
                    m "Campania was launched in 1892 in Cunard's bid to take back the Blue Riband and dominate the transatlantic trade."
                    m "Along with her sister ship Lucania, she was designed to be a purely steam-powered ship and was every bit of a modern ocean liner for the day."
                    m "She was even larger than the City of New York was, coming in at 622 feet long and 12,950 gross register tons."
                    m "Deep within her hull, Campania carried the largest triple-expansion engines ever fitted to a Cunard ship."
                    m "Outputting 31,000 shaft horsepower to two screws, these engines gave her a then-blistering top-speed of 22 knots."
                    m "That speed propelled her to glory on her second voyage in 1893, when she earned the Blue Riband with a crossing lasting just under 6 days."
                    m "Her interiors were no less striking, with heavily wood-paneled public rooms and an Italian-style dining saloon with Spanish mahogany walls."
                    m "Campania sailed under the Cunard flag for 21 years before being pulled from service in 1914, destined from the scrappers."
                    m "However, when World War I broke out, she was saved and converted for use as a seaplane-carrying merchant cruiser."
                    m "Tragically, just six days before the war's end, she collided with the warship HMS Glorious and sank in the Firth of Forth."
                    m "Her wreck was ultimately blown up as it presented a potential hazard for the shipping that passed through."
                    jump ask_again

                "Kaiser Wilhelm der Grosse":
                    m "When Kaiser Wilhelm der Grosse entered service in 1897, she took the entire world by storm."
                    m "She was ordered by North German Lloyd as part of Germany's initiative to challenge Britain's maritime dominance."
                    m "Most liners of the day carried two funnels to convey their size and safety, but the Kaiser upped the ante."
                    m "She was the first ship to carry four funnels, a design trend that would dominate ocean liner aesthetics through the early 1900s."
                    m "Curiously, these funnels weren't evenly spaced, which was attributed to her only having two uptake shafts that each branched into two that connected to the funnels."
                    m "Despite being nearly 650 ft long and 14,349 gross register tons, she was exceptionally quick."
                    m "Her mechanical heart lay in a pair of triple expansion engines that gave her a maximum speed of 22.5 knots."
                    m "That impressive speed carried her to an Atlantic crossing that lasted just 5 days, thus landing the Blue Riband in German hands."
                    m "Being German-built, her interiors reflected the country's style, with lavish saloons for the wealthy and a palatial dining saloon, just to name a few."
                    m "Kaiser Wilhelm der Grosse was initially planned to be a one-off, but her unprecedented success led to the construction of three more larger sister ships."
                    m "She was a money-printer for North German Lloyd, dominating the express routes between Bremen, Southampton, Cherbourg, and New York."
                    m "In 1900, 100 of her crew perished in a fire that engulfed her wharf in New Jersey. Six years later, she collided with the RMS Orinoco in Cherbourg."
                    extend " The impact killed five of her passengers and tore a large hole in her starboard side."
                    m "Once larger, more advanced liners entered service, Kaiser Wilhelm der Grosse was relegated to carrying just third-class passengers, "
                    extend "with her interiors modified for such in 1913."
                    m "She was requisitioned for use as an auxiliary cruiser in World War I, and was spectacularly lost in a gunfight with the cruiser HMS Highflyer in August 1914."
                    jump ask_again

                "Back":
                    jump ship_menu

        "Triumph & Tragedy":
            menu triumph_tragedy:
                "Lusitania & Mauretania (1906)":
                    m "The success of Germany's four-funneled ocean liners meant Britain needed their own four-stackers of their own to regain their dominance in ocean travel."
                    m "Cunard was the first to answer the call with their superliners in Lusitania and Mauretania."
                    m "Both of these ships held the title of world's largest passenger ship, with Lusitania at 787 ft and 31,550 gross register tons, "
                    extend "and Mauretania at 790 ft and 31,938 gross register tons."
                    m "Where they really stood out though was in their speed, and let me tell you, [player], they were true greyhounds."
                    m "Unlike older ships which had triple expansion steam engines, Lusitania and Mauretania were driven by a new propulsion system: "
                    extend "the steam turbine."
                    m "These drove them to speeds previously thought impossible, with Lusitania able to crack just over 24 knots."
                    m "She earned the Blue Riband on her second voyage in 1907, the UK's first in over a decade, and would hold it in both directions for 2 years."
                    m "Then, Mauretania, with her 25 knot speed, captured the eastbound speed record on her return maiden voyage in December 1907, "
                    extend "then the westbound record in 1909, "
                    extend "and would hold both records for a staggering 20 years."
                    m "20 years, [player]. I actually had to double check to see if that wasn't an error, because that is mind boggling."
                    m "To put that into perspective, no other ship held the Blue Riband for that long before or since."
                    m "Of course, they still needed to provide their passengers with a comfortable experience, and they certainly didn't stray away from that."
                    m "Both of their interiors were the most luxurious, spacious, and comfortable at the time."
                    m "Although they had different architects working on them, the Edwardian style rang true in both ships."
                    m "For Lusitania, she was adorned with a glass-domed lounge and verandah cafe, "
                    extend "while Mauretania featured rich woodwork, grand staircases, and more refined lounges."
                    m "The duo enjoyed successful careers through the late 1900s and early 1910s, though Lusitania would meet a tragic end during WW1, being torpedoed and sunk in 1915 with the loss of nearly 1200."
                    m "Mauretania, meanwhile, surivived the war after serving as both a troopship and hospital ship."
                    m "She made considerable profit for Cunard during the 1920s, though her speed record would ultimately be broken in 1929 by a German newcomer in the sleek-looking SS Bremen."
                    m "With the onset of the Great Depression and the arrival of more modern liners, she began operating as a dedicated cruise ship, but that wouldn't be enough to save her."
                    m "When Cunard merged with White Star in 1934, Mauretania was pulled from service and laid-up before being sold for scrap and broken up at Scotland in 1935."
                    jump ask_again

                "Olympic":
                    m "The Olympic class trio was White Star Line's response to Cunard's duo of speed queens in Lusitania and Mauretania."
                    extend "They knew they couldn't outdo them in speed, so they decided to outdo them in luxury."
                    m "Olympic, the class leader, was launched in October 1910 and entered service in June 1911 under Captain Edward J. Smith."
                    m "She held the title of the largest British-built liner for over two decades aside from brief rival records."
                    m "She measured 882 ft 9 in long and was 45,324 GRT (52,067 tons displacement)."
                    m "Driven by two four-cylinder triple-expansion engines and one low-pressure turbine on three shafts, she could travel at a service speed of 22 knots, only 2 knots slower than the Mauretania."
                    m "Her interiors featured a grand staircase, oak and Georgian lounges, Turkish baths, and a swimming pool."
                    m "She collided with the cruiser HMS Hawke in 1911, and then served in WWI as troopship, where she rammed and sank the German U-boat U-103 in May 1918."
                    m "After a celebrated interwar career between Southampton and New York, she retired in 1935 and was broken up at Jarrow between 1935 and 1937."
                    jump ask_again

                "Titanic":
                    m "Ah, Titanic. There was no way I couldn't not include this one."
                    m "I'm sure you and many others have probably heard of Titanic, [player], especially thanks to James Cameron."
                    m "His 1997 masterpiece moved me so much. I still get teary-eyed no matter how many times I watch it."
                    m "But for all the media attention Titanic gets, she never really got to prove herself career-wise."
                    m "She was the second Olympic-class liner, launched on May 31, 1911, just a few weeks before Olympic embarked on her maiden voyage."
                    m "She improved upon her older sister's interiors, adding refinements like an enclosed forward A-Deck promenade and expanded restaurant and a Parisien café."
                    m "Although she was the same size as Olympic, the new additions increased her displacement to 46,329 gross register tons, allowing her to claim the title of world's largest ocean liner."
                    m "And just like Olympic, she was driven by a hybrid propulsion, with two triple-expansion steam engines driving the outboard screws and a steam turbine driving the centerline screw."
                    m "Titanic embarked on her maiden voyage to New York on April 10, 1912, making stops in Cherbourg and Queenstown along the way, but she would never make it to her destination."
                    m "On the night of April 14, she collided with an iceberg that opened her five forward compartments, more than the four she'd be designed to handle."
                    m "The lack of enough lifeboats and a chaotic evacuation spelled the death for over 1,500 lives when she foundered on the morning of April 15th after 2 hours and 40 minutes."
                    m "Titanic's loss sent shockwaves across the world. It led to major overhauls in maritime safety regulations and became a cautionary tale of tragedy and human hubris."
                    m "She may have cast an unfortunate shadow on the ocean liner, but if not for her loss, not many people would've been as interested in these spectacular ships, myself included."
                    jump ask_again

                "France (1910)":
                    m "The first SS France -"
                    extend " this was the first of two ships with that name -"
                    extend " was an interesting case."
                    m "Launched in 1910, she remains the only French representative of the four-funneled ocean liner."
                    m "She couldn't compete with the British in size, being only 711 ft long and 23,666 gross register tons at the time of her completion."
                    m "The speed department was also a no-go, with four turbines each directly driving a propeller that gave her a speed of 23.5 knots."
                    m "Where France really outdid her rivals was in luxury."
                    extend " The ship was dubbed the Versailles of the Atlantic for a very good reason."
                    m "Her interiors were nothing short of opulent, with palatial lounges, a grand staircase that put emphasis on the grand, and a celebrated dining room."
                    m "France embarked on her maiden voyage on April 20, 1912, just 5 days after White Star Line's Titanic was lost."
                    m "She would serve in World War I first as a merchant cruiser, then as a troopship and a hospital ship."
                    m "Returning to civilian service in 1919, she was a popular choice for the Atlantic crossings."
                    m "Once the larger Ile de France entered service, France herself was diverted to cruising."
                    m "Unfortunately, the Great Depression signaled the end for France."
                    extend " She was pulled from service in 1932 and remained idle until 1935 when she sailed off for the scrappers in Dunkirk."
                    jump ask_again

                "Back":
                    jump ship_menu

        "Nevermind":
            return

label ask_again:
    m "Would you like for me to talk about another ship?"
    menu yes_no:
        "Yes":
            jump ship_menu

        "No":
            m "I enjoyed talking about these magnificent ships with you, [player]. Let's do this again some other time."
            return