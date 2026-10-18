"""Original questions: evolution, cycles, uses, competition, GMOs, foods, diseases."""

from expansion_lib import bars, data, free, line, mc, multi, tf

# --- evolution ---
mc(
    "evolution", "easy",
    "The closest living relatives of land plants are",
    ["charophyte green algae", "brown kelp", "fungi", "cyanobacteria only, with no algal relatives"],
    "charophyte green algae",
    "Charophytes share chlorophylls, cell-division details, and DNA similarities with land plants. Kelp is a brown alga and is not that close relative.",
)
mc(
    "evolution", "medium",
    "A major problem for the first plants on land was",
    ["drying out", "too much water in the ocean", "a lack of sunlight above the water", "having too much vascular tissue before they needed it"],
    "drying out",
    "Air dries cells. A cuticle, stomata, and later vascular tissue and seeds helped descendants live away from standing water.",
)
mc(
    "evolution", "medium",
    "Sporopollenin is important because it",
    ["makes a tough coat on spores and pollen", "is the sugar made in the Calvin cycle", "is the wood of a tree", "is a plant hormone"],
    "makes a tough coat on spores and pollen",
    "Sporopollenin resists drying and decay. It let spores, and later pollen, survive a trip through the air.",
)
mc(
    "evolution", "easy",
    "Pollen was an advantage because",
    ["sperm no longer had to swim through outside water", "plants no longer needed light", "roots became unnecessary", "flowers could not evolve after pollen"],
    "sperm no longer had to swim through outside water",
    "A pollen tube carries sperm to the egg. Ferns and mosses still need a film of water. Seed plants do not.",
)
mc(
    "evolution", "medium",
    "A seed helps a young plant by",
    ["protecting the embryo and giving it stored food", "replacing the need for photosynthesis forever", "making the parent a moss", "removing the seed coat"],
    "protecting the embryo and giving it stored food",
    "The embryo can wait through a dry or cold season inside the seed, then germinate when conditions improve.",
)
mc(
    "evolution", "medium",
    "Flowers and fruits mainly helped angiosperms",
    ["use animals, and also wind, to move pollen and seeds", "live without chlorophyll", "return to the ocean", "stop making seeds"],
    "use animals, and also wind, to move pollen and seeds",
    "Showy flowers attract pollinators. Fleshy or hooked fruits move seeds. Some angiosperms still use the wind.",
)
tf(
    "evolution", "medium",
    "In the history of plants, vascular tissue appears before seeds, and seeds appear before flowers.",
    True,
    "Early land plants lacked veins. Vascular plants came next, then seed plants, then flowering plants. Fossils and the groups alive today agree on that order.",
)
mc(
    "evolution", "hard",
    "Much of the coal we burn formed from",
    ["ancient swamp forests of the Carboniferous", "modern annual herbs last year", "sea salt", "volcanic glass"],
    "ancient swamp forests of the Carboniferous",
    "Those forests were rich in lycophytes, horsetails, and early seed plants. Buried plant tissue became peat and then coal.",
)
mc(
    "evolution", "medium",
    "About when do fossils show the first land plants?",
    ["Roughly 470 million years ago", "Roughly 470 years ago", "After the first flowering plants", "After humans began farming"],
    "Roughly 470 million years ago",
    "Spores and plant fragments from the Ordovician are about 470 million years old. Flowers appear much later, in the Cretaceous.",
)
mc(
    "evolution", "hard",
    "Lignin helped early vascular plants because it",
    ["stiffened cell walls so stems could stand upright and carry water", "replaced chlorophyll", "made flowers", "fixed nitrogen"],
    "stiffened cell walls so stems could stand upright and carry water",
    "Lignin is the hard material in wood and in the walls of tracheids. It resists collapse when water is pulled through the xylem.",
)
mc(
    "evolution", "medium",
    "Coevolution of flowers and insects means",
    ["each changed in ways that affected the other", "insects invented photosynthesis", "flowers stopped needing pollination", "insects became plants"],
    "each changed in ways that affected the other",
    "A long nectar tube fits a long moth tongue. Flower shape, color, and scent, and insect mouthparts, changed together over time.",
)
free(
    "evolution", "easy",
    "What waxy leaf covering helped early land plants slow water loss?",
    "cuticle",
    ["cuticle", "the cuticle", "waxy cuticle"],
    "The cuticle is a wax layer on the epidermis. Stomata then became necessary so gases could still enter.",
)
mc(
    "evolution", "hard",
    "Endosperm is a food tissue of flowering plants. In a pine seed, the stored food is mostly",
    ["tissue of the female gametophyte", "a fruit", "bark", "pollen"],
    "tissue of the female gametophyte",
    "Gymnosperms do not do double fertilization, so they do not make triploid endosperm. The large food supply in a pine seed is haploid gametophyte tissue.",
)
data(
    "evolution", "medium",
    "Which trait appears latest on this timeline?",
    "The bars mark the first widespread appearance of each trait, in millions of years ago. Taller bars are older. These dates are rounded practice figures.",
    ["Flowers", "Cuticle and spores", "Vascular tissue", "Seeds"],
    "Flowers",
    bars("Trait", "Millions of years ago", [("Cuticle and spores", 470), ("Vascular tissue", 430), ("Seeds", 360), ("Flowers", 130)]),
    "The shortest bar is the most recent. Flowers at about 130 million years ago come after cuticle, veins, and seeds.",
)
mc(
    "evolution", "medium",
    "A fruit is an evolutionary advantage over a naked seed because it can",
    ["attract animals or catch the wind and carry seeds farther", "replace the embryo", "make the plant nonvascular", "stop germination forever"],
    "attract animals or catch the wind and carry seeds farther",
    "Dispersal reduces competition with the parent. Animals eat fleshy fruits and drop the seeds. Wings and hooks work without an animal eating them.",
)
mc(
    "evolution", "easy",
    "Mosses are used as a model of early land plants because they",
    ["lack vascular tissue and still need water for fertilization", "have flowers and wood", "are brown algae", "make fruit"],
    "lack vascular tissue and still need water for fertilization",
    "Living mosses are not unchanged fossils, but they keep several traits thought to be early: no xylem, a dominant gametophyte, and swimming sperm.",
)

# --- cycles ---
mc(
    "cycles", "easy",
    "In a food chain, plants are",
    ["producers", "decomposers only", "top carnivores", "unable to store energy"],
    "producers",
    "Producers build sugars from carbon dioxide and light. Animals and decomposers depend on that stored energy.",
)
mc(
    "cycles", "easy",
    "Photosynthesis moves carbon from the atmosphere into",
    ["plant sugars and tissues", "nitrogen gas", "the rock cycle only, with no plants involved", "pollen tubes"],
    "plant sugars and tissues",
    "Carbon dioxide is fixed in the Calvin cycle. The carbon becomes part of glucose and, later, of starch, cellulose, and other molecules.",
)
mc(
    "cycles", "medium",
    "Cellular respiration and decomposition return carbon to the air as",
    ["carbon dioxide", "nitrogen gas only", "solid limestone immediately", "oxygen with no carbon"],
    "carbon dioxide",
    "Breaking down sugar releases carbon dioxide. The same gas leaves decomposers as they consume dead plants.",
)
mc(
    "cycles", "medium",
    "Most plants cannot use nitrogen gas from the air. They take in nitrogen as",
    ["nitrate or ammonium from the soil", "pure N2 through stomata as their only source", "carbon dioxide", "oxygen"],
    "nitrate or ammonium from the soil",
    "Nitrogen-fixing bacteria, and fertilizer, supply usable forms. Legumes host some of those bacteria in root nodules.",
)
mc(
    "cycles", "hard",
    "Denitrification is the process in which bacteria",
    ["return nitrogen to the air as nitrogen gas", "turn nitrogen gas into ammonia", "build glucose", "make pollen"],
    "return nitrogen to the air as nitrogen gas",
    "Denitrification closes the nitrogen cycle. Fixation does the opposite: it captures nitrogen gas into ammonia.",
)
mc(
    "cycles", "medium",
    "Nitrification converts",
    ["ammonium into nitrite and then nitrate", "sugar into wood", "carbon dioxide into oxygen with no bacteria", "pollen into seeds"],
    "ammonium into nitrite and then nitrate",
    "Soil bacteria do these steps. Plant roots readily absorb nitrate.",
)
tf(
    "cycles", "medium",
    "Phosphorus has no major gas form in its cycle, unlike carbon and nitrogen.",
    True,
    "Phosphorus moves from rock into soil, into plants, and back through decay. It does not travel as a common atmospheric gas.",
)
mc(
    "cycles", "easy",
    "Transpiration connects plants to the water cycle by",
    ["returning water vapor to the air", "making rainfall inside the stem with no evaporation", "removing all water from the oceans", "freezing soil water"],
    "returning water vapor to the air",
    "Water taken up by roots can leave through stomata as vapor. That vapor can later condense and fall as rain.",
)
mc(
    "cycles", "medium",
    "Decomposers are essential because they",
    ["release minerals from dead bodies back into the soil", "photosynthesize for the whole forest", "fix carbon dioxide into wood", "pollinate flowers"],
    "release minerals from dead bodies back into the soil",
    "Fungi and bacteria break down litter. Without them, nutrients would stay locked in dead leaves and logs.",
)
mc(
    "cycles", "hard",
    "A legume rotation helps a field because",
    ["nitrogen fixed in the legume year is left for the next crop", "legumes remove all nitrogen from the soil", "legumes replace the need for sunlight", "legumes do not use water"],
    "nitrogen fixed in the legume year is left for the next crop",
    "When legume roots and nodules decay, usable nitrogen remains. Farmers have used clover and alfalfa this way for a long time.",
)
free(
    "cycles", "easy",
    "What gas do plants release as a product of photosynthesis and that animals use?",
    "oxygen",
    ["oxygen", "O2"],
    "The oxygen comes from splitting water. Animals and plants both use oxygen in cellular respiration.",
)
mc(
    "cycles", "medium",
    "Cutting a forest and burning the wood",
    ["sends stored carbon back to the atmosphere", "permanently removes carbon from the carbon cycle", "turns the carbon into nitrogen gas", "creates new fossil coal overnight"],
    "sends stored carbon back to the atmosphere",
    "Wood is stored carbon. Burning or decay releases it as carbon dioxide. Living forests keep taking carbon dioxide back in.",
)
multi(
    "cycles", "medium",
    "Select ALL processes that add carbon dioxide to the air.",
    ["Plant respiration", "Decomposition", "Burning wood", "Photosynthesis"],
    ["Plant respiration", "Decomposition", "Burning wood"],
    "Respiration, decay, and fire release carbon dioxide. Photosynthesis removes it from the air.",
)
data(
    "cycles", "medium",
    "In which month did this practice meadow store the most new carbon?",
    "The bars show net carbon taken into plants each month. Positive numbers mean the plants gained carbon. These are practice values.",
    ["June", "January", "November", "March"],
    "June",
    bars("Month", "Net carbon gain", [("January", 1), ("March", 4), ("June", 12), ("August", 9), ("November", 2)]),
    "June has the tallest bar. Long days and warm temperatures let photosynthesis run well ahead of respiration.",
)
mc(
    "cycles", "easy",
    "Plants are the usual base of a land food web because they",
    ["turn light energy into chemical energy", "eat carnivores", "recycle nitrogen without any bacteria", "do not contain carbon"],
    "turn light energy into chemical energy",
    "That chemical energy, in sugars and in plant bodies, is what herbivores eat. Carnivores get it one step later.",
)
mc(
    "cycles", "hard",
    "Why do farmers add phosphorus fertilizer if phosphorus is already in rock?",
    ["The phosphorus in rock is released too slowly for a heavy crop", "plants cannot use any phosphorus", "phosphorus is a gas plants breathe", "phosphorus replaces chlorophyll"],
    "The phosphorus in rock is released too slowly for a heavy crop",
    "Weathering frees phosphorus slowly. Harvesting crops removes it. Fertilizer replaces what the harvest took away.",
)

# --- plant uses ---
mc(
    "plant_uses", "easy",
    "Paper is made mainly from",
    ["cellulose fibers from wood or other plant stems", "animal bone", "sand", "metal ore"],
    "cellulose fibers from wood or other plant stems",
    "The fibers are pulped, washed, and pressed into sheets. Cotton and linen fibers are plant cellulose too.",
)
mc(
    "plant_uses", "easy",
    "Cotton cloth comes from",
    ["hairs on the seeds of the cotton plant", "the wood of pine trees only", "fern spores", "root hairs of grass"],
    "hairs on the seeds of the cotton plant",
    "The cotton boll is a fruit. The long white fibers are seed hairs, almost pure cellulose.",
)
mc(
    "plant_uses", "medium",
    "Aspirin was developed from a compound related to one in",
    ["willow bark", "granite", "table salt", "seaweed only, with no land plant involved"],
    "willow bark",
    "Willow bark contains salicin. Chemists later made acetylsalicylic acid, the aspirin used as a medicine. Do not chew bark as a substitute for medicine.",
)
mc(
    "plant_uses", "hard",
    "Digitalis, a heart medicine, comes from",
    ["foxglove", "the root cap of every plant", "kelp holdfasts only", "coal"],
    "foxglove",
    "Foxglove leaves contain cardiac glycosides. The dose used as a drug is carefully measured. The plant itself is poisonous.",
)
mc(
    "plant_uses", "medium",
    "Quinine, long used against malaria, was taken from the bark of",
    ["cinchona trees", "oak firewood with no special bark chemistry", "moss capsules", "corn tassels"],
    "cinchona trees",
    "Cinchona is a tropical tree in the coffee family. Its bark was the source of quinine.",
)
mc(
    "plant_uses", "medium",
    "Natural rubber is tapped from",
    ["the latex of rubber trees", "maple wood", "fern sori", "pollen"],
    "the latex of rubber trees",
    "Hevea brasiliensis makes a milky latex under its bark. The latex is collected and processed into rubber.",
)
mc(
    "plant_uses", "easy",
    "Plant roots reduce erosion because they",
    ["hold soil particles in place", "melt rock into sand overnight", "stop all rainfall", "remove the cuticle from the soil"],
    "hold soil particles in place",
    "A dense root mat, especially fibrous grass roots, binds soil so wind and water do not carry it away.",
)
multi(
    "plant_uses", "easy",
    "Select ALL of these products that come from plants.",
    ["Lumber", "Linen", "Cotton", "Wool"],
    ["Lumber", "Linen", "Cotton"],
    "Lumber is wood. Linen is flax fiber. Cotton is seed hair. Wool is animal hair from sheep.",
)
mc(
    "plant_uses", "medium",
    "Flax is grown for",
    ["fibers in the stem that are woven into linen", "its spores", "maple syrup", "a poisonous heart drug only"],
    "fibers in the stem that are woven into linen",
    "The stem fibers are retted, combed, and spun. Flax seeds are also pressed for linseed oil.",
)
mc(
    "plant_uses", "medium",
    "Indigo dye traditionally comes from",
    ["leaves of indigo plants", "the root cap", "animal shells only", "quartz"],
    "leaves of indigo plants",
    "Several plants make indigo precursors in their leaves. Fermenting the leaves produces the blue dye.",
)
tf(
    "plant_uses", "easy",
    "People and many animals depend on plants for food and for oxygen.",
    True,
    "Crops and wild plants are the producers in our food supply. Photosynthesis also releases the oxygen used in respiration.",
)
mc(
    "plant_uses", "hard",
    "Vincristine, a cancer drug, was developed from compounds in",
    ["Madagascar periwinkle", "table sugar", "granite", "nitrogen gas"],
    "Madagascar periwinkle",
    "The periwinkle is Catharanthus roseus. Its alkaloids were the starting point for medicines. That is one reason to protect plant diversity.",
)
free(
    "plant_uses", "easy",
    "What plant fiber, almost pure cellulose, is spun from hairs on a seed?",
    "cotton",
    ["cotton"],
    "The cotton boll opens to show the fibers. They are seed hairs, not stem fibers like linen.",
)
data(
    "plant_uses", "easy",
    "Which product used the most plant material in this practice tally?",
    "A class weighed the plant material that went into four products they used in a week. Masses are practice numbers.",
    ["Paper", "Cotton shirt sample", "Wooden pencil", "Apple"],
    "Paper",
    bars("Item", "Dry plant mass (g)", [("Paper", 80), ("Cotton shirt sample", 40), ("Wooden pencil", 15), ("Apple", 25)]),
    "Paper has the greatest mass on the chart. All four items still come from plants.",
)
mc(
    "plant_uses", "medium",
    "Wood is useful as a building material largely because of",
    ["lignin and cellulose in thick-walled xylem", "the nectar in flowers", "root hairs", "soft petals"],
    "lignin and cellulose in thick-walled xylem",
    "Cellulose fibers resist stretching. Lignin makes the walls hard. Together they make timber strong.",
)
mc(
    "plant_uses", "medium",
    "Plants provide habitat when they",
    ["offer food, shelter, and nest sites to other organisms", "remove all oxygen from a forest", "stop the water cycle", "replace soil with solid rock"],
    "offer food, shelter, and nest sites to other organisms",
    "A tree can feed insects, house birds, and shade the soil. Losing the plants removes that structure from the community.",
)

# --- competition ---
mc(
    "competition", "easy",
    "Plants in a crowded patch compete most directly for",
    ["light, water, minerals, and space", "telephone signals", "animal fur", "annual wood rings in animals"],
    "light, water, minerals, and space",
    "Those resources are limited. A plant that captures more of them can grow faster and leave more offspring.",
)
mc(
    "competition", "medium",
    "Allelopathy is",
    ["a plant releasing chemicals that slow nearby plants", "two plants sharing nectar", "a fungus disease", "pollination by wind"],
    "a plant releasing chemicals that slow nearby plants",
    "Black walnut is a classic case. Its roots and hulls release juglone, which stunts some neighboring plants.",
)
mc(
    "competition", "medium",
    "A shade-intolerant tree seedling under a closed canopy often",
    ["grows poorly until a gap lets light in", "grows fastest in the deepest shade", "becomes a moss", "stops needing water"],
    "grows poorly until a gap lets light in",
    "Species such as many pines need bright light. Shade-tolerant seedlings, such as hemlock or beech, can wait under a canopy.",
)
mc(
    "competition", "easy",
    "Primary succession starts on",
    ["bare rock or new land with no soil", "an abandoned farm that already has soil", "a mowed lawn only", "the ocean floor only, never on land"],
    "bare rock or new land with no soil",
    "After a lava flow or a retreating glacier, soil has to be built. Secondary succession starts where soil remains, such as after a fire or a field is abandoned.",
)
mc(
    "competition", "medium",
    "Secondary succession is faster than primary succession mainly because",
    ["soil and seeds are already present", "no plants are involved", "rock has no minerals at all in secondary succession", "it begins on the Moon"],
    "soil and seeds are already present",
    "The soil holds nutrients and often a seed bank. Plants do not have to wait for rock to weather into the first thin soil.",
)
mc(
    "competition", "easy",
    "A pioneer species is",
    ["among the first to colonize a disturbed or bare site", "always the tallest tree in an old forest", "a plant that only grows in deep shade", "an extinct fossil with no living role"],
    "among the first to colonize a disturbed or bare site",
    "Pioneers often grow fast, make many seeds, and tolerate poor soil. They change the site so later plants can grow.",
)
mc(
    "competition", "medium",
    "A climax community is",
    ["the later, more stable mix of species for that climate", "the first plant on bare rock", "a single weed", "a plant disease"],
    "the later, more stable mix of species for that climate",
    "Climax does not mean the community never changes. It means change is slower, and the species fit the local climate and soil.",
)
mc(
    "competition", "hard",
    "An invasive plant can harm a community when it",
    ["grows and spreads so well that it displaces native plants", "is always rare and never sets seed", "only grows in a laboratory", "fixes carbon dioxide"],
    "grows and spreads so well that it displaces native plants",
    "Without the animals or diseases that limited it at home, an introduced plant may take light, water, and space from native species.",
)
mc(
    "competition", "medium",
    "Mycorrhizal fungi can help a plant compete by",
    ["improving the uptake of water and minerals", "eating the leaves", "blocking all photosynthesis", "removing the cuticle"],
    "improving the uptake of water and minerals",
    "The fungal network reaches soil the root hairs miss. The plant pays with sugar. A plant with the partnership may outgrow a neighbor without it.",
)
mc(
    "competition", "hard",
    "Dodder is a competitor and a parasite because it",
    ["attaches to a host and draws water and sugar from it", "only shades its neighbors and never touches them", "is a nitrogen-fixing root nodule", "is a pioneer moss"],
    "attaches to a host and draws water and sugar from it",
    "Dodder is a yellow vine with little chlorophyll. Its haustoria penetrate the host stem. Mistletoe is a different plant that is only partly parasitic.",
)
tf(
    "competition", "medium",
    "Epiphytes such as many orchids grow on other plants but do not take food from them.",
    True,
    "An epiphyte uses the host as a perch to reach light. It is not a parasite unless it also taps the host's tissues. Spanish moss is an epiphyte.",
)
mc(
    "competition", "medium",
    "Weeds often succeed in gardens because they",
    ["grow fast and make many seeds in disturbed soil", "need deep shade and never set seed", "are all ferns", "cannot photosynthesize"],
    "grow fast and make many seeds in disturbed soil",
    "A garden is a disturbed habitat. Plants that sprout quickly and reproduce before they are pulled have an advantage there.",
)
free(
    "competition", "easy",
    "What resource are seedlings under a dense tree canopy most often short of?",
    "light",
    ["light", "sunlight"],
    "The canopy absorbs much of the light. Water and minerals can also be scarce, but the deep shade is the clearest limit for many seedlings.",
)
data(
    "competition", "medium",
    "Which species declined as the canopy closed?",
    "A practice plot was counted for 20 years after a field was abandoned. Counts are plants per square meter.",
    ["Sun grass", "Shade herb", "Both increased the same way", "Neither changed"],
    "Sun grass",
    {
        "type": "line",
        "xLabel": "Year",
        "yLabel": "Plants per square meter",
        "series": [
            {"name": "Sun grass", "points": [{"label": "1", "value": 40}, {"label": "5", "value": 25}, {"label": "10", "value": 8}, {"label": "20", "value": 1}]},
            {"name": "Shade herb", "points": [{"label": "1", "value": 1}, {"label": "5", "value": 6}, {"label": "10", "value": 14}, {"label": "20", "value": 18}]},
        ],
    },
    "Sun grass starts high and falls as taller plants shade the ground. The shade herb increases. That replacement is a common pattern in succession.",
)
mc(
    "competition", "hard",
    "Two forest herbs can both live under the same trees if they",
    ["use the resources differently, for example by rooting at different depths", "need exactly the same spot, same light, and same minerals at the same time", "are the same individual", "stop photosynthesizing"],
    "use the resources differently, for example by rooting at different depths",
    "This is resource partitioning. If their needs overlap completely, the stronger competitor tends to exclude the other.",
)
mc(
    "competition", "medium",
    "A treefall gap favors",
    ["seedlings that grow quickly in bright light", "only plants that die in sun", "algae that need deep ocean water", "plants with no seeds and no spores"],
    "seedlings that grow quickly in bright light",
    "The gap is a pulse of light on the forest floor. Fast-growing, shade-intolerant seedlings often win the race to fill it.",
)

# --- GMOs ---
mc(
    "gmos", "easy",
    "A genetically modified crop has",
    ["a gene inserted or edited by laboratory methods", "only been chosen by saving seed from the tallest plants", "no DNA", "been watered with fertilizer, which changes its genes"],
    "a gene inserted or edited by laboratory methods",
    "Selection and hybridization change crops too, but those methods mix genes through breeding. A GMO has a specific genetic change made with biotechnology.",
)
tf(
    "gmos", "easy",
    "A hybrid tomato, made by crossing two parent varieties, is not automatically a GMO.",
    True,
    "Hybrids are a breeding tool farmers have used for a long time. A hybrid is a GMO only if genetic engineering was also used.",
)
mc(
    "gmos", "medium",
    "Bt corn makes a protein from a bacterium that",
    ["harms certain caterpillars that eat the plant", "fixes nitrogen in every plant on Earth", "replaces chlorophyll", "turns the corn into a fern"],
    "harms certain caterpillars that eat the plant",
    "The gene comes from Bacillus thuringiensis. The protein is toxic to some insects and is used to reduce insect feeding on the crop.",
)
mc(
    "gmos", "medium",
    "Golden Rice was engineered to make",
    ["beta-carotene, which the body can turn into vitamin A", "extra caffeine", "animal wool protein as its main starch", "nitrogen gas"],
    "beta-carotene, which the body can turn into vitamin A",
    "The yellow color comes from beta-carotene in the grain. The goal is to reduce vitamin A deficiency where rice is the main food.",
)
mc(
    "gmos", "medium",
    "A herbicide-tolerant crop",
    ["survives a weed killer that the farmer uses to kill competing weeds", "cannot be killed by any chemical or drought", "no longer photosynthesizes", "makes its own insects"],
    "survives a weed killer that the farmer uses to kill competing weeds",
    "The crop carries a gene that lets it keep growing after the spray. Weeds without that gene die. Overuse can select for resistant weeds.",
)
mc(
    "gmos", "hard",
    "Agrobacterium is used in plant engineering because it",
    ["naturally moves a piece of DNA into a plant cell", "is a kind of chlorophyll", "is the fruit of corn", "replaces the need for a promoter"],
    "naturally moves a piece of DNA into a plant cell",
    "In nature this bacterium causes crown gall by inserting DNA. Scientists replace that DNA with a gene they want the plant to carry.",
)
mc(
    "gmos", "hard",
    "A gene gun",
    ["shoots tiny metal particles coated with DNA into plant cells", "is a fertilizer spreader", "pollinates flowers with gold dust that becomes a gene", "measures soil pH"],
    "shoots tiny metal particles coated with DNA into plant cells",
    "Some of those cells take up the DNA. It is another way to add a gene, used when Agrobacterium does not work well on that plant.",
)
mc(
    "gmos", "medium",
    "Papaya resistant to ringspot virus helped Hawaii because",
    ["the virus was destroying the crop, and a resistant variety let orchards recover", "papaya does not grow in Hawaii", "the virus is a plant nutrient", "resistance removed the need to harvest"],
    "the virus was destroying the crop, and a resistant variety let orchards recover",
    "Researchers added a piece of viral genetic material that keeps the virus from spreading in the plant. Farmers adopted the resistant papaya in the late 1990s.",
)
tf(
    "gmos", "medium",
    "Saving seed from the best plants each year is selective breeding, not genetic engineering.",
    True,
    "Selection changes which alleles become common. It does not insert a gene from another species in a laboratory.",
)
mc(
    "gmos", "hard",
    "One scientific concern about some GM crops is",
    ["the new gene could spread to wild relatives by pollen", "the plant will stop having DNA", "chloroplasts will turn into nuclei", "the crop can no longer be eaten by any animal because it is no longer a plant"],
    "the new gene could spread to wild relatives by pollen",
    "If a wild relative grows nearby and they can cross, pollen can move the trait. Isolation and sterile lines are among the ways this risk is studied.",
)
mc(
    "gmos", "medium",
    "Insect resistance to Bt is more likely if",
    ["Bt plants are grown everywhere and susceptible insects never survive", "farmers also plant a refuge of non-Bt corn", "the insects never eat the crop", "the gene is removed"],
    "Bt plants are grown everywhere and susceptible insects never survive",
    "A refuge of ordinary plants lets susceptible insects survive and mate with resistant ones. That slows the spread of resistance. Using Bt everywhere removes that refuge.",
)
free(
    "gmos", "easy",
    "What does GMO stand for?",
    "genetically modified organism",
    ["genetically modified organism", "genetically modified organisms"],
    "The organism's DNA has been changed by genetic engineering. In crops, the phrase usually means a specific added or edited gene.",
)
mc(
    "gmos", "hard",
    "CRISPR is a tool that can",
    ["edit a targeted place in a plant's own DNA", "water a field", "replace photosynthesis with batteries", "turn a plant into an animal"],
    "edit a targeted place in a plant's own DNA",
    "CRISPR guides an enzyme to a chosen DNA sequence. It can disable a gene or change a few letters. It is newer than the first Bt crops.",
)
data(
    "gmos", "medium",
    "In this practice trial, which corn had the least insect damage?",
    "Two varieties were grown side by side. Damaged leaves were counted on 50 plants of each. Numbers are for practice, not a published study.",
    ["Bt corn", "Non-Bt corn", "They were equal", "Neither was damaged"],
    "Bt corn",
    bars("Variety", "Plants with chewing damage", [("Bt corn", 6), ("Non-Bt corn", 38)]),
    "Fewer Bt plants were chewed. The Bt protein harms the caterpillars that would have eaten the leaves. This does not mean every insect in the field is affected.",
)
mc(
    "gmos", "medium",
    "Traditional breeding and genetic engineering both",
    ["can change the traits of a crop", "insert bacterial genes with a gene gun", "remove all DNA", "make a plant nonliving"],
    "can change the traits of a crop",
    "Breeding shuffles alleles that are already in plants that can cross. Engineering can add a specific sequence, sometimes from a different species. The goal in both cases can be a useful trait.",
)
mc(
    "gmos", "easy",
    "Fertilizer, pruning, and watering",
    ["change how a plant grows but do not rewrite its genes", "are forms of genetic engineering", "make every plant a new species", "remove the nucleus"],
    "change how a plant grows but do not rewrite its genes",
    "Those are environmental treatments. The DNA the plant inherited stays the same, aside from rare natural mutations.",
)

# --- foods ---
mc(
    "food_products", "easy",
    "Wheat, rice, and corn are",
    ["cereal grasses, and the grain is a fruit", "ferns", "cones", "root hairs"],
    "cereal grasses, and the grain is a fruit",
    "A grain is a caryopsis: the ovary wall is fused to the seed coat. All three crops are monocot grasses.",
)
mc(
    "food_products", "easy",
    "A white potato is a stem tuber. A sweet potato is a",
    ["storage root", "fruit", "flower", "leaf only, with no storage"],
    "storage root",
    "Sweet potatoes swell from root tissue. White potatoes have buds at nodes, which shows they are stems.",
)
mc(
    "food_products", "medium",
    "Table sugar comes mainly from",
    ["sugarcane stems and sugar-beet roots", "fern spores", "cotton fibers", "cork"],
    "sugarcane stems and sugar-beet roots",
    "Sugarcane stores sucrose in its stem. A sugar beet stores it in a swollen root. The purified sugar is the same sucrose.",
)
mc(
    "food_products", "medium",
    "Coffee 'beans' are",
    ["seeds of a fleshy fruit", "grains of a grass", "root tubers", "pieces of bark"],
    "seeds of a fleshy fruit",
    "The coffee fruit is a cherry-like drupe. Each fruit usually holds two seeds, which are roasted.",
)
mc(
    "food_products", "medium",
    "Cacao seeds, from which chocolate is made, grow",
    ["in pods on a tropical tree", "underground as tubers", "in pine cones", "on a moss capsule"],
    "in pods on a tropical tree",
    "The cacao pod is a fruit. The seeds are fermented, dried, and roasted before they become cocoa and chocolate.",
)
mc(
    "food_products", "medium",
    "Maple syrup is boiled down from",
    ["xylem sap of sugar maple trees", "phloem sap of corn", "fern sori", "cotton bolls"],
    "xylem sap of sugar maple trees",
    "In late winter, stored starch in the trunk is changed to sugar that moves in the xylem sap. Boiling drives off water and concentrates the sugar.",
)
mc(
    "food_products", "hard",
    "Vanilla flavor comes from the fruit of",
    ["an orchid", "a grass", "a pine cone", "a root hair"],
    "an orchid",
    "The vanilla 'bean' is a long capsule, a fruit. The orchid must be pollinated, and the pods are cured to develop the flavor.",
)
mc(
    "food_products", "medium",
    "Cinnamon is",
    ["bark", "a seed leaf", "pollen", "a root cap"],
    "bark",
    "The spice is the inner bark of cinnamon trees, rolled into quills as it dries.",
)
mc(
    "food_products", "medium",
    "A clove used in cooking is",
    ["an unopened flower bud", "a seed of a grass", "a piece of xylem only", "a fern spore"],
    "an unopened flower bud",
    "Clove buds are picked before they open and then dried. The clove tree is a tropical evergreen.",
)
mc(
    "food_products", "easy",
    "Cooking oil from soybeans, sunflowers, or olives comes from",
    ["seeds or fruits that store oil", "the cell wall of wood", "nitrogen gas", "heartwood only"],
    "seeds or fruits that store oil",
    "Many seeds store oil as food for the embryo. Olives are oily fruits. The oil is pressed or extracted from that tissue.",
)
tf(
    "food_products", "easy",
    "A peanut shell is a fruit, and the parts you eat are seeds.",
    True,
    "Peanuts are legumes. The pod is the fruit, and it matures underground. Each peanut inside is a seed.",
)
mc(
    "food_products", "hard",
    "A coconut is botanically a",
    ["drupe", "grain", "cone", "tuber"],
    "drupe",
    "It has a fibrous outer layer and a hard inner layer around the seed. The white meat and the coconut water are parts of the seed, not a tuber.",
)
free(
    "food_products", "easy",
    "Name the grass crop whose male flowers are the tassel and whose ears are the female flowers.",
    "corn",
    ["corn", "maize", "zea mays"],
    "Corn is monoecious. The tassel sheds pollen. Silks on the ear are the stigmas.",
)
data(
    "food_products", "easy",
    "Which food in this practice basket is a root?",
    "The chart sorts one basket by plant organ. Only one bar is a root.",
    ["Carrot", "Tomato", "White potato", "Pea pod"],
    "Carrot",
    bars("Food", "Organ code (1 = root, 0 = not a root)", [("Carrot", 1), ("Tomato", 0), ("White potato", 0), ("Pea pod", 0)]),
    "The carrot is a storage root. The tomato and pea pod are fruits. The white potato is a stem tuber, so its bar is zero.",
)
mc(
    "food_products", "medium",
    "Bread rises because yeast ferments sugars from",
    ["grain flour, which comes from grass fruits", "fern spores", "cellulose in the pan", "table salt"],
    "grain flour, which comes from grass fruits",
    "Wheat flour is ground grain. Yeast uses sugars in the dough and releases carbon dioxide, which makes the bubbles.",
)
mc(
    "food_products", "medium",
    "Black pepper is",
    ["a dried fruit", "a leaf vein", "a root hair", "bark of a cinnamon tree"],
    "a dried fruit",
    "Each peppercorn is a small dried drupe. White pepper is the same fruit with the outer layer removed.",
)

# --- diseases ---
mc(
    "diseases", "easy",
    "Chlorosis means",
    ["leaves are yellow because chlorophyll is lacking", "the stem has added a wood ring", "flowers are double", "roots have extra hairs"],
    "leaves are yellow because chlorophyll is lacking",
    "Chlorophyll makes leaves green. Disease, poor light, or a mineral shortage can all cause chlorosis. The pattern of yellowing is a clue to the cause.",
)
mc(
    "diseases", "medium",
    "Nitrogen is mobile in the plant, so a shortage shows first in",
    ["older leaves", "the youngest leaves only", "the root cap only", "pollen"],
    "older leaves",
    "The plant moves nitrogen from old leaves to new growth. The old leaves yellow. Iron and calcium are immobile, so their shortages show in new leaves.",
)
mc(
    "diseases", "medium",
    "A shortage of iron often yellows",
    ["young leaves, sometimes with green veins", "only the oldest leaves, because iron moves freely to new growth", "the wood in the center of the trunk", "seeds that have already been harvested"],
    "young leaves, sometimes with green veins",
    "Iron does not move well from old leaves. New leaves cannot get enough, so they turn yellow while older leaves stay greener.",
)
mc(
    "diseases", "hard",
    "Magnesium is part of the chlorophyll molecule. A shortage often causes",
    ["yellowing between the veins of older leaves", "purple flowers", "extra wood", "instant wilting with no color change"],
    "yellowing between the veins of older leaves",
    "Magnesium is mobile, so old leaves give it up to new growth. The tissue between veins loses chlorophyll first.",
)
mc(
    "diseases", "hard",
    "Blossom-end rot of tomato, a dark patch on the fruit tip, is tied to",
    ["calcium not reaching the young fruit", "a virus that only infects roots", "too much chlorophyll", "a shortage of sunlight on the roots"],
    "calcium not reaching the young fruit",
    "Calcium is immobile and must travel with the water stream. Uneven watering can keep calcium from the growing fruit even when the soil has some calcium.",
)
mc(
    "diseases", "medium",
    "Powdery mildew looks like",
    ["a white powdery fungus on the leaf surface", "orange pustules bursting through the epidermis", "a mosaic of light and dark green from a virus", "a clean nutrient shortage with no growth on the leaf"],
    "a white powdery fungus on the leaf surface",
    "The powder is the fungus and its spores. It sits on the surface. Rust fungi, by contrast, make orange or brown pustules.",
)
mc(
    "diseases", "medium",
    "Rust diseases are caused by",
    ["fungi", "a shortage of water only", "too much nitrogen", "insects chewing holes, with no pathogen"],
    "fungi",
    "Rust fungi are obligate parasites. They often need two different plant hosts to complete a life cycle. Wheat rust is a famous example.",
)
mc(
    "diseases", "hard",
    "Late blight of potato, linked to the Irish famine, is caused by",
    ["an oomycete, a water mold, not a true fungus", "a shortage of light", "a fern", "a GMO gene"],
    "an oomycete, a water mold, not a true fungus",
    "Phytophthora infestans is fungus-like but is in a different group. It spreads in cool, wet weather and rots leaves and tubers.",
)
mc(
    "diseases", "medium",
    "Fire blight of apple and pear is caused by",
    ["bacteria", "a nutrient shortage of iron only", "too much starch", "a lichen"],
    "bacteria",
    "The bacterium Erwinia amylovora blackens shoots so they look burned. It is not a fungus, so many fungicides do not control it.",
)
mc(
    "diseases", "medium",
    "Tobacco mosaic virus causes",
    ["a mottled pattern of light and dark green on leaves", "orange spore pustules", "a white powder on the surface only", "annual wood rings"],
    "a mottled pattern of light and dark green on leaves",
    "Viruses cannot be cured with a fungicide or an antibiotic the way some other infections can. Infected tools and hands can spread TMV.",
)
mc(
    "diseases", "hard",
    "Dutch elm disease is spread from tree to tree largely by",
    ["bark beetles", "honeybees collecting nectar", "windblown seeds", "root hairs"],
    "bark beetles",
    "The beetles carry the fungus when they feed and tunnel under the bark. The fungus clogs the xylem and the crown wilts.",
)
tf(
    "diseases", "easy",
    "A yellow leaf is not always proof of a virus.",
    True,
    "Poor drainage, drought, nitrogen shortage, and fungi can also yellow a leaf. The pattern, the host, and lab tests separate the causes.",
)
mc(
    "diseases", "medium",
    "Aphids can spread plant disease when they",
    ["carry viruses as they feed from plant to plant", "add nitrogen to root nodules", "pollinate wheat", "make annual rings"],
    "carry viruses as they feed from plant to plant",
    "An aphid's mouthparts pierce phloem. A virus picked up from one plant can be injected into the next. Aphids are vectors.",
)
multi(
    "diseases", "medium",
    "Select ALL that are infectious diseases rather than nutrient shortages.",
    ["Powdery mildew", "Wheat rust", "Tobacco mosaic", "Nitrogen deficiency"],
    ["Powdery mildew", "Wheat rust", "Tobacco mosaic"],
    "Mildew and rust are fungal infections. Tobacco mosaic is a virus. A nitrogen shortage is a nutritional problem and does not spread from plant to plant like a pathogen.",
)
data(
    "diseases", "medium",
    "Which treatment best fits a nitrogen shortage rather than a fungus?",
    "Four practice plots of yellowing beans were treated. The bars show how many plants turned green again after two weeks.",
    ["Added nitrogen fertilizer", "A fungicide spray", "Removing all leaves", "Keeping the soil flooded"],
    "Added nitrogen fertilizer",
    bars("Treatment", "Plants that regreened", [("Nitrogen fertilizer", 18), ("Fungicide", 2), ("Leaves removed", 0), ("Soil flooded", 1)]),
    "The plants recovered when nitrogen was supplied, so the yellowing was a shortage, not a fungus. A fungicide would have helped if mildew had been the cause.",
)
free(
    "diseases", "medium",
    "What mobile nutrient, needed for chlorophyll and proteins, yellows older leaves first when it is scarce?",
    "nitrogen",
    ["nitrogen", "N"],
    "The plant ships nitrogen from old leaves to the growing tip. Those older leaves lose chlorophyll and turn yellow.",
)
