"""Content and reading order for the Bermito journal. The first three entries feature on home."""
SHOP = "https://bermito.com/collections/roasted-beans"
SAMPLE = "https://bermito.com/collections/all?view=sample-box"
TRADE = "https://www.ploomi.in/"
TRIAL = TRADE + "samples/"
BEANS = "choosing-coffee-beans-india"
KERALA = "kerala-specialty-coffee"
BREW = "pour-over-coffee-ratio"
CAFE = "choosing-house-espresso"
BEACH = "coffee-by-the-sea"
NAGALAND = "tasting-tsiese"
COUNTERS = "two-coffee-bars"

def fig(file, alt, caption, cls=''):
    return f'<figure class="story-image {cls}"><img src="/assets/{file}" alt="{alt}" loading="lazy" decoding="async"><figcaption>{caption}</figcaption></figure>'

def link(slug, text):
    return f'<a href="/journal/{slug}/">{text}</a>'

def ritual():
    items = [('01-observe','Look','Hold the cup up to the light. Notice the colour and clarity.'),
             ('02-smell','Smell','Pause over the cup. Which fruit, flower or sweet comes to mind?'),
             ('03-sip-slurp','Sip','Take a small sip and notice the weight of the coffee on your tongue.'),
             ('04-enjoy-finish','Wait','After you swallow, which taste stays with you?')]
    return '<ol class="ritual">' + ''.join(f'<li><img src="/assets/tasting-{asset}.svg" width="64" height="64" loading="lazy" alt=""><div><strong>{title}</strong>{explanation}</div></li>' for asset,title,explanation in items) + '</ol>'

def story(slug, topic, title, seo, deck, cover, alt, keywords, lead, sections, cta, related):
    return dict(slug=slug, topic=topic, title=title, seo=seo, deck=deck, cover=cover, alt=alt, keywords=keywords, lead=lead, sections=sections, cta=cta, related=related)

posts = [
story(KERALA, "Origins", "Specialty coffee in Kerala, from three estates",
    "Specialty Coffee in Kerala | Three Estates Compared",
    "Explore Wayanad and Travancore, then compare Excelsa, Robusta and Arabica from Terra Vagamon, Silent Valley and Kuruvinakunnel.",
    "harvest.webp", "A hand lifting a branch heavy with ripe red coffee cherries", "kerala origins sample box specialty coffee canephora vagamon cupping robusta arabica excelsa India",
    """<p>There’s a particular kind of quiet at a coffee tasting. Everyone has a spoon, the names of the farms are still hidden, and someone is trying to decide if the sweetness in their cup reminds them of a plum or a piece of jaggery.</p>
    <p>At our Kerala Origins tastings in Kozhikode and Kochi, we wanted people to get to know the farms behind those cups. These three lots from our Kerala Origins releases make a good place to start. All three grew in the same state. Each left us with a very different memory.</p>
    <div class="lots">
    <table><caption>Our Kerala tasting notes</caption>
      <thead><tr><th scope="col">Estate</th><th scope="col">Coffee</th><th scope="col">What we tasted</th></tr></thead>
      <tbody>
        <tr><th scope="row"><a href="#terra-vagamon">Terra Vagamon</a></th><td>Excelsa</td><td>Plum, molasses, clove</td></tr>
        <tr><th scope="row"><a href="#silent-valley">Silent Valley</a></th><td>Robusta</td><td>Chocolate, cherry, nuts</td></tr>
        <tr><th scope="row"><a href="#kuruvinakunnel">Kuruvinakunnel</a></th><td>Arabica</td><td>Citrus, brown sugar, clove</td></tr>
      </tbody>
    </table></div>""",
    [
    ("growing-regions", "Where is coffee grown in Kerala?", """<p>Two names to look for on a bag are Wayanad and Travancore. The <a href="https://coffeeboard.gov.in/coffee-regions-india.html">Coffee Board of India’s regional guide</a> lists Robusta as the main coffee in both. It places Wayanad’s coffee at 600–900 metres above sea level and Travancore’s across a wider range, from 400 to 1,600 metres.</p>
    <p>On our bags, the place where the coffee grew and the place where we roasted it are two different details. “Roasted in Kozhikode” tells you where our roastery is. To find the origin, look for the estate name, then check which variety the farmer grew and how the cherries were processed.</p>
    <p>For a first tasting, start with a flavour you recognise. If you like chocolate, try the Silent Valley cup first. If you prefer citrus, start with Kuruvinakunnel. Then taste the Excelsa alongside it and see how the sweetness changes.</p>"""),
    ("terra-vagamon", "Terra Vagamon Conservancy", """<p><strong>Excelsa · 120-hour anoxic process</strong></p>
    <p>We kept coming back to plum. Then the sweetness felt darker, closer to molasses. Clove lingered at the end. If you’re tasting alongside a friend, try talking about the fruit first. Would you pick it straight off a tree, or spoon it out of a jar?</p>
    <p>The 120 hours on this label describe one step in the processing of this particular lot. Another Excelsa, even from the same estate, can take you somewhere quite different.</p>
    <p><a href="https://bermito.com/blogs/news/terra-vagamon-conservancy-forest-restored-specialty-coffee">Read about the forest at Terra Vagamon</a>.</p>"""),
    ("silent-valley", "Silent Valley’s Sweet Silence", """<p><strong>Canephora · Robusta</strong></p>
    <p>Chocolate, cherry and nuts were our reference points here. Try tasting it beside the Excelsa. Both cups bring fruit to mind, but the cherry in Sweet Silence sits alongside the familiar flavour of a roasted nut. Which cup leaves the heavier impression on your tongue?</p>
    <p>If your experience of Robusta has mostly been in a blend with milk, this is a good reason to try a single farm’s coffee black, even if you usually take milk.</p>"""),
    ("kuruvinakunnel", "Kuruvinakunnel Estate", """<p><strong>Arabica · SLN 5B × SLN 9 · Washed</strong></p>
    <p>Here the first impression was citrus. The sweetness reminded us of brown sugar, with a trace of clove. We found that same spice in the Excelsa. Going back to those two cups after the Robusta is the part of this comparison we like best.</p>
    <p>Three lots give us plenty to talk about, but they can’t tell us how every Arabica, Canephora or Excelsa will taste. The farms, varieties and processing differ as well.</p>"""),
    ("choosing-a-coffee", "Which Kerala coffee should I brew at home?", f"""<p>For a milk drink, we’d start with a coffee that reminds us of chocolate and nuts. Taste a spoonful black before adding milk. The cherry note we found in Sweet Silence is easier to pick out that way.</p>
    <p>For a paper filter, try the washed Arabica and the anoxic Excelsa side by side. Keep the recipe steady. In our cups, the difference between citrus and plum was easier to notice as the coffee cooled.</p>
    <p>These are past releases. If you’re choosing from a different harvest, use the tasting notes as a starting point and {link(BEANS,'check the details on the bag')} before ordering.</p>"""),
    ("taste-at-home", "Try a side-by-side tasting", f"""<p>Pick two coffees you have, even if they’re completely different from these three. Ask a friend to mark the cups A and B underneath. Use the same brewer, water, coffee dose and {link(BREW,'brewing ratio')} for both. Pour small servings and leave some for a second round.</p>
    <p>First, which smells sweeter? Next, which feels heavier? Finally, take another sip when both have cooled. Write down the one you’d refill before you turn the cups over. That answer is often the most useful thing to take home.</p>""")],
    ("Our sample selection changes and may differ from these three releases.", "Build a box from today’s coffees", SAMPLE), [NAGALAND, BEANS]),

story(BREW, "Brewing", "A pour-over recipe for one or two",
    "Pour-over coffee ratio and recipe for 1 or 2 cups",
    "Start with 15 g of coffee and 240 g of water. Scale the recipe for your brewer, then adjust the grind by taste.",
    "aroma-pour.webp", "Water pouring from a steel gooseneck kettle into a filter cone", "brew guide v60 filter water grind ratio calculator recipe drip coffee for two 1:16",
    """<p>Our starting point for a single pour-over is <strong>15 g of ground coffee and 240 g of water</strong>. That’s a ratio of one part coffee to sixteen parts water by weight. For two small cups, use 30 g and 480 g in a brewer big enough for both.</p>
    <p>The water figure is the total you pour, including the first splash to wet the grounds. Some of it stays in the coffee bed, so you’ll end up with a little less in the cup.</p>""",
    [
    ("recipe", "Scale the recipe", """<p>Use a paper filter, a cone dripper, a scale and a carafe. For a first try, aim for a medium-fine grind. <span data-recipe-intro>Choose a dose to update the three pours below.</span></p>
    <div class="ratio" data-recipe>
    <label for="dose">Ground coffee <output id="grams" for="dose">15 g</output></label>
    <input type="range" id="dose" min="10" max="40" step="1" value="15" aria-label="Ground coffee in grams">
    <div class="presets"><button data-dose="15" type="button" aria-pressed="true">One cup</button><button data-dose="30" type="button" aria-pressed="false">Two cups</button></div>
    <div class="water" aria-live="polite" aria-atomic="true"><span>Bloom to <strong id="wet">45 g</strong></span><span>Pour to <strong id="half">120 g</strong></span><span>Finish at <strong id="total">240 g</strong></span></div>
    <small>These are running totals on your scale. Leave it on throughout the brew.</small></div>"""),
    ("method", "Three pours, one scale", """<p>Rinse the paper with hot water and discard the rinse water. Add the ground coffee, give the brewer a gentle shake to level the bed and zero the scale. Start with water just off the boil.</p>
    <ol><li><strong>Wet the grounds.</strong> Start the timer and pour <span data-weight="3">45 g</span> for a <span data-weight="1">15 g</span> dose. Look for dry patches around the edge. Wet those gently, then let the coffee sit until the timer reaches 40 seconds.</li>
    <li><strong>Pour to <span data-weight="8">120 g</span>.</strong> Work in small circles. When the water drops close to the surface of the grounds, start the final pour.</li>
    <li><strong>Finish at <span data-weight="16">240 g</span>.</strong> Let the water drain through, remove the dripper and swirl the carafe before serving. Note the time so you can compare it with the next brew.</li></ol>"""),
    ("adjust", "What if it tastes too sharp?", f"""<p>If your first brew tastes thin and sharply sour, try a slightly finer grind next time. If the finish is dry and bitter, go a little coarser. Keep the coffee dose and water weight the same while you test the change.</p>
    <p>For a larger batch, the bed of coffee will be deeper. It may drain more slowly. If that second cup tastes harsher than the one-cup version, try a coarser grind or make two single brews.</p>
    <p>For a brew away from the kitchen, here’s {link(BEACH,'what we took to the beach in Kozhikode')}.</p>""")],
    ("Looking for your next filter coffee?", "Explore Bermito coffees", SHOP), [BEACH, NAGALAND]),

story(CAFE, "For cafés", "Choosing a house espresso for a café",
    "Choosing Café Espresso and Calculating Cost per Cup",
    "Test two blends in the drinks you sell most, then compare the cost of each espresso at the dose that tastes best.",
    "espresso.webp", "A barista distributing ground coffee in a portafilter", "wholesale coffee beans supplier india shop cost per cup calculator costing espresso roast cafe price drinks test blend milk menu business ploomi",
    """<p>If eight out of ten drinks leaving your bar are cappuccinos, save a little of your sample for the eighth cappuccino. An espresso you love on its own may disappear in the size of drink your guests order most often.</p>
    <p>Here’s a simple way to choose between two coffees using the machine, grinder, milk and cups already on your counter.</p>""",
    [
    ("orders", "Start with yesterday’s orders", """<p>Look at the till. Pick your most popular milk drink and your most popular black coffee. If you haven’t opened yet, choose two drinks from the proposed menu and write down their serving sizes. These are the drinks both coffees have to work in.</p>
    <p>Ask each roaster for a starting dose, espresso yield and suggested rest after roasting. Let the person who opens the café most mornings set up the grinder. Give each coffee its own chance to taste good.</p>"""),
    ("service", "Run the same short service twice", """<p>For each sample, taste a straight shot, make the two menu drinks and repeat the busiest drink. Use the same brand of milk and the usual takeaway cup. Put a lid on one and taste it a few minutes later.</p>
    <ul><li><strong>Black coffee.</strong> Is the finish pleasant after a few sips?</li><li><strong>Milk drink.</strong> Can you still taste the coffee in the largest size you sell?</li><li><strong>Repeat order.</strong> Can another barista make a similar cup from your recipe?</li></ul>
    <p>Have each person write down their first choice before you discuss it. Keep a note of how many shots it took to settle on each recipe.</p>"""),
    ("cost", "Compare the cost per drink", """<p>Take the delivered price per kilogram, multiply by the dose in grams and divide by 1,000. Say a hypothetical coffee costs ₹1,200 per kg. At 18 g it costs ₹21.60 per drink. A second coffee at ₹1,300 per kg that works well at 16 g costs ₹20.80.</p>
    <p>That example covers the coffee in the basket only. Add your observed dial-in waste, milk and other costs separately. The cheaper bag in this example costs 80 paise more per drink.</p>
    <div class="cost-box" data-costs>
    <h3>Espresso cost per cup</h3>
    <p>Try your own coffee prices and doses. These amounts cover beans only.</p>
    <div class="cost-pair">
    <fieldset><legend>Coffee A</legend>
    <label>Price (₹/kg)<input type="number" required min="0.01" step="0.01" max="1000000" inputmode="decimal" id="price-a" value="1200"></label>
    <label>Dose (g)<input type="number" required min="0.1" step="0.1" max="100" inputmode="decimal" id="dose-a" value="18"></label>
    <output for="price-a dose-a" aria-label="Coffee A cost per drink">₹21.60</output></fieldset>
    <fieldset><legend>Coffee B</legend>
    <label>Price (₹/kg)<input type="number" required min="0.01" step="0.01" max="1000000" inputmode="decimal" id="price-b" value="1300"></label>
    <label>Dose (g)<input type="number" required min="0.1" step="0.1" max="100" inputmode="decimal" id="dose-b" value="16"></label>
    <output for="price-b dose-b" aria-label="Coffee B cost per drink">₹20.80</output></fieldset>
    </div><div role="status" class="cost-result"></div>
    </div>"""),
    ("reorder", "Before the second order", f"""<p>Ask the roaster what happens when a component of the blend changes. Who will help you adjust the recipe? How much notice will you get? Ask how quickly the next order can reach your PIN code.</p>
    <p>Once you’ve settled on a dose, use the <a href="{TRADE}#weekly-order">Ploomi weekly coffee calculator</a> to plan a first order around the number of drinks you serve.</p>""")],
    ("Taste the options on your own machine.", "Request paid samples from Ploomi", TRIAL), [COUNTERS, KERALA]),

story(NAGALAND, "Origins", "Tasting Tsiese, a coffee from Nagaland",
    "Nagaland coffee from Tsiese Farm in Tsiesema",
    "At Tsiese Coffee Farm, a local rice yeast culture is part of the story behind a coffee that reminded us of melon and mosambi.",
    "tsiese-farm.webp", "Blue processing drums at Tsiese Coffee Farm in Nagaland", "rice yeast anoxic natural India SL13 citrus melon sweet lime fermentation Nagaland Kohima north east",
    """<p>What does a rice yeast coffee taste like? For us, the first surprise was the smell of ripe melon. The next was how long the taste of mosambi stayed with us after the cup was empty.</p>
    <p>The coffee came from Tsiese Coffee Farm in Tsiesema, Nagaland. On the label, you’ll find the name of the variety, SL13, and an elevation of about 1,350 metres. The name of this release comes from what happens after the cherries are picked.</p>""",
    [
    ("from-cherry-to-drying-bed", "From cherry to drying bed", """<p>At Tsiese, the team uses a local rice yeast culture during fermentation. For this anoxic natural lot, the ripe cherries spent that stage in a low-oxygen environment. The team followed the progress of the fruit through sensory checks, so there’s no fixed hour count on this bag.</p>
    <p>The coffee then spent about 25 days drying on raised beds. The team turned it regularly to help it dry evenly. That’s the other half of the process behind a coffee described in just three words on a pack.</p>"""),
    ("three-moments-in-the-cup", "Three moments in the cup", """<p>Smell the coffee just after brewing. That’s when the melon was clearest to us. Let the first sip cool enough to taste comfortably. We found a bright citrus quality and the sweetness of a boiled sweet.</p>
    <p>After a few minutes, our notes changed to pink fruit. The sweet lime came through most clearly in the finish. If you remember a different fruit from growing up, write down its local name. It’s a much better tasting note if you know exactly what it means.</p>"""),
    ("taste-along", "A tasting exercise for your next cup", f"""<p>Pour a little coffee into a second cup. The smaller portion will cool sooner, giving you two temperatures to compare from the same brew. Try these four steps with each.</p>{ritual()}
    <p>Cover the notes on the bag until you’ve written yours down. Compare the two cups first, then compare your words with ours.</p>""")],
    ("See the original lot details.", "Explore the Nagaland coffee", "https://bermito.com/products/nagaland-rice-yeast-naturals?variant=67809233305758"), [KERALA, BREW]),

story(BEANS, "Roastery", "Choosing coffee beans for your first home brew",
    "How to choose specialty coffee beans in India",
    "A guide to the details worth reading on a coffee bag, from grind and roast date to the flavours you like.",
    "dose.webp", "Whole coffee beans being weighed on a scale at the Bermito brew bench", "specialty coffee roasters India buying single origins specialty whole beans home grinder label roast date filter espresso",
    """<p>When someone asks us which coffee to buy first, we usually ask what they drank this morning. A long black coffee before work? A small steel tumbler of filter coffee with milk? That tells us where to start.</p>
    <p>Here’s the order we’d read a bag in if we were choosing between two coffees for the same kitchen.</p>""",
    [
    ("equipment", "Check what your brewer needs", """<p>Look for the words <strong>whole beans</strong> or <strong>ground coffee</strong>. Bermito packs whole beans, so you’ll need a grinder. If you’re ordering pre-ground elsewhere, tell the roaster exactly which brewer you use. “Filter” can mean a South Indian metal filter or a paper pour-over cone. Send a photo if you’re unsure.</p>
    <p>Look next for the roaster’s brewing recommendation. If your daily cup is an espresso with milk, ask which coffee they’ve tried that way and which dose they use. A recipe you can repeat is a useful thing to get with a bag.</p>"""),
    ("flavour", "Find one familiar flavour", f"""<p>Think of one flavour you’d enjoy tasting tomorrow morning. For a chocolate reference with a little fruit, our Santa Lúcia espresso roast from Brazil pairs chocolate with orange and stone fruit. For a lighter, fruit-led cup, our {link(NAGALAND,'Nagaland coffee')} reminded us of citrus and melon.</p>
    <p>Those are things the coffees reminded us of at the tasting table. If you want to know whether a coffee has been flavoured, read the ingredients and processing description or ask the roaster directly.</p>"""),
    ("origin", "Read past the country name", f"""<p>Look for a farm or producer, a variety and a process. Write them down with the name of the roaster if you like the coffee. The next harvest might taste different, but those details give you a way to ask for something similar.</p>
    <p>For an example close to our roastery, try comparing {link(KERALA,'three lots grown in Kerala')}. One was citrusy, one reminded us of chocolate and the third took us straight to dark fruit.</p>"""),
    ("quantity", "Work out how much to buy", """<p>A 250 g bag gives you sixteen full brews at 15 g each, with 10 g left over. At one cup a day that’s just over two weeks. If you make a coffee only on Sundays, you might prefer a smaller pack.</p>
    <p>Check the roast date and the roaster’s suggested resting period for that coffee. When the first bag arrives, keep the recipe steady for a couple of mornings. It’s much easier to choose the second one when you can describe what you’d change about the first.</p>""")],
    ("Start with the flavours you already enjoy.", "Shop Bermito whole beans", SHOP), [BREW, COUNTERS]),

story(BEACH, "Brewing", "Coffee by the sea",
    "Brewing pour-over coffee on the beach in Kozhikode",
    "A folding table, a hand grinder and the last light on the Kerala coast. Watch our short film and pack for a brew outdoors.",
    "hero-desktop.jpg", "A brewer seated under the yellow umbrella beside the sea at sunset", "Kozhikode Calicut film outdoor beach brew video Kerala coast manual brewing",
    """<p>Under the yellow umbrella there’s a chair and a folding table. We’ve brought a hand grinder, a scale, a kettle, a dripper and a glass carafe down to the water. There’s enough time for one cup before the sun goes down.</p>""",
    [
    ("a-brew-in-a-few-frames", "A brew in a few frames", """<figure class="story-image film"><video aria-label="A silent film of our beach brew in Kozhikode" controls playsinline muted preload="none" poster="/assets/beach-brew.jpg"><source src="/assets/hero-mobile.mp4" media="(max-width: 540px)" type="video/mp4"><source src="/assets/hero-desktop.mp4" type="video/mp4"><a href="/assets/hero-desktop.mp4">Watch the film</a></video><figcaption>Kozhikode, Kerala · A silent short film by Bermito</figcaption></figure>
    <p>The beans tumble out of the tin onto the scale. A few turns of the hand grinder, then a narrow stream of water falls into the dripper. The carafe slowly fills.</p>
    <p>Our favourite moment comes just before the cup is full. The sun catches the thinner stream leaving the glass and for a second you can see right through the coffee. Then we’re back under the umbrella.</p>"""),
    ("taking-your-coffee-outdoors", "Taking your coffee outdoors", f"""<p>The easiest way to pack is in reverse. Put a container for the wet paper and spent grounds at the bottom of the bag. Then the cup, dripper and filters. Wrap the things that might rattle and leave the coffee on top.</p>
    <p>For a smaller kit, weigh the beans at home and take a flask of hot water. Bring enough for a quick rinse as well as the brew. A reusable metal cup travels a little more easily than the glass in our film.</p>
    {fig('pour.jpg','Amber coffee pours from the carafe into a small cup in the sunset light','The last pour of the evening.')}
    <p>Set the brewer down on a firm surface, find a little shelter from the wind and follow the same {link(BREW,'pour-over recipe')} you use at home. Once you’ve poured the cup, pack away the filter and grounds. Leave the chair out a little longer.</p>""")],
    ("Planning a brew for two?", "Scale the pour-over recipe", f"/journal/{BREW}/?dose=30#recipe"), [BREW, BEANS]),

story(COUNTERS, "Roastery", "From our roastery to your bar",
    "Bermito and Ploomi Coffee in Kozhikode, Kerala",
    "Two counters, two different ways to choose coffee. Why we roast for home brewers and café teams under separate names.",
    "cooling.webp", "Freshly roasted coffee turning in a cooling tray", "Bermito coffee roasters Ploomi wholesale specialty coffee India private label private labelling roasting home coffee shops Kerala Kozhikode",
    """<p>On one counter there’s a hand grinder and a dripper set out for a morning cup. On the other a barista has the espresso machine warming up and a queue forming at the door. We roast coffee for both in Kozhikode, Kerala.</p>
    <p>The difference becomes clearer when you hear the questions people ask us before they order.</p>""",
    [
    ("coffee-to-open-at-home", "Coffee to open at home", f"""<p>Say you liked our coffee from Nagaland. How would you choose your next bag? With Bermito Coffee Roasters, we can start there and work backwards. Was it the citrus, the sweetness, or the way it tasted after it cooled?</p>
    <p>Our selection changes as we roast through individual lots. We put the farm, the process and our tasting notes on the pack, so you can follow the detail that interested you across different origins.</p>
    <p>If you’re new to brewing, {link(BEANS,'our guide to choosing whole beans')} starts with what you already have in the kitchen.</p>
    <p><a href="{SHOP}">Browse the coffees at Bermito</a>.</p>"""),
    ("coffee-to-serve-at-a-cafe", "Coffee to serve at a café", f"""<p>Can the opening shift and the evening shift make the same flat white? For Ploomi Coffee by Bermito, that’s a good starting question. We want to know your cup size, the milk you use and what each shift has to work with.</p>
    {fig('ploomi-barista.webp','A barista behind a white espresso machine at a café counter','A house coffee has to work through a whole day of service.')}
    <p>For a café, bakery or hotel, <a href="{TRADE}">Ploomi Coffee</a> offers <a href="{TRIAL}">paid samples</a>, house blends, barista training and private labelling. Bring a list of the drinks you sell most often, a rough weekly volume and the name of your grinder.</p>
    <p>If you’re switching coffees, keep some of your current blend aside for a {link(CAFE,'side-by-side test on your bar')}.</p>""")],
    ("Putting together a café menu?", "Explore Ploomi wholesale", TRADE), [CAFE, BEANS])
]


# Preserve first publication when updating an existing guide.
next(p for p in posts if p["slug"] == KERALA)["modified"] = "2026-12-18"
