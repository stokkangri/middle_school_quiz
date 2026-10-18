"""Original questions: spores, flowers and seeds, growth, transport."""

from expansion_lib import bars, data, free, line, mc, multi, tf

# --- spores ---
mc(
    "spores", "easy",
    "A spore differs from a seed because a spore is usually",
    ["a single reproductive cell, while a seed contains a multicellular embryo", "always enclosed in a fruit", "a woody stem", "the same thing as a pollen tube"],
    "a single reproductive cell, while a seed contains a multicellular embryo",
    "Spores are tiny and often one-celled. A seed holds an embryo, stored food, and a seed coat.",
)
mc(
    "spores", "medium",
    "On many ferns, a sorus is a cluster of",
    ["sporangia", "seeds", "petals", "root hairs"],
    "sporangia",
    "Each sporangium makes spores. Sori are the brown or orange dots, often on the underside of a frond. An indusium may cover them.",
)
free(
    "spores", "medium",
    "What is the thin flap that covers the sorus on many ferns called?",
    "indusium",
    ["indusium", "an indusium"],
    "The indusium protects the developing sporangia. Not every fern has one.",
)
mc(
    "spores", "easy",
    "A fern leaf is called a",
    ["frond", "cone", "cotyledon", "tuber"],
    "frond",
    "The frond is the leaf. Its central stalk is the rachis, and the side divisions are pinnae.",
)
mc(
    "spores", "medium",
    "The small heart-shaped plant that grows from a fern spore is the",
    ["gametophyte", "woody trunk", "fruit", "seed coat"],
    "gametophyte",
    "That plant is a prothallus. It makes eggs and sperm. The familiar leafy fern grows later, from the fertilized egg, and is the sporophyte.",
)
tf(
    "spores", "medium",
    "The large leafy fern is the sporophyte generation.",
    True,
    "The sporophyte is the diploid plant that makes spores. In ferns it is the generation you notice. The gametophyte is small and short-lived.",
)
mc(
    "spores", "medium",
    "In a moss, the green carpet you walk on is mostly the",
    ["gametophyte", "seed", "fruit", "woody stem"],
    "gametophyte",
    "The moss gametophyte is the dominant, photosynthetic plant. The sporophyte is the capsule on a stalk that grows out of it.",
)
mc(
    "spores", "hard",
    "A moss sporophyte depends on the gametophyte because the sporophyte",
    ["grows attached to it and gets much of its food from it", "is a free-living tree", "makes flowers", "has true wood"],
    "grows attached to it and gets much of its food from it",
    "The capsule and its stalk stay attached to the green moss plant. They do not live on their own the way a fern sporophyte does.",
)
mc(
    "spores", "medium",
    "A moss spore first grows into a filament called a",
    ["protonema", "pollen tube", "taproot", "fruit"],
    "protonema",
    "The protonema looks a bit like a green thread. Buds on it grow into the leafy moss gametophytes.",
)
mc(
    "spores", "hard",
    "Gemmae cups on a liverwort are used for",
    ["asexual reproduction", "making seeds", "secondary wood", "nitrogen fixation"],
    "asexual reproduction",
    "Gemmae are little packets of tissue. Rain can splash them out of the cup, and each one can grow into a new plant without fertilization.",
)
mc(
    "spores", "medium",
    "A strobilus, or cone-like cluster, on a club moss or horsetail holds",
    ["sporangia", "fruits", "petals", "root nodules"],
    "sporangia",
    "Those plants are vascular but seedless. The strobilus is a compact shoot that bears spore cases, not seeds.",
)
tf(
    "spores", "easy",
    "Ferns need a film of water so sperm can swim to the egg.",
    True,
    "Fern sperm swim. That is why ferns are common in damp places even though the big sporophyte has vascular tissue.",
)
multi(
    "spores", "medium",
    "Select ALL that are seedless.",
    ["Moss", "Fern", "Horsetail", "Pine"],
    ["Moss", "Fern", "Horsetail"],
    "Mosses, ferns, and horsetails disperse by spores. A pine makes seeds in cones.",
)
mc(
    "spores", "hard",
    "Most common ferns are homosporous, which means",
    ["they make one kind of spore", "they make seeds of two colors", "they have no sporophyte", "they flower twice a year"],
    "they make one kind of spore",
    "One kind of spore grows into a gametophyte that can make both eggs and sperm. Some plants, including seed plants, make two kinds of spores.",
)
mc(
    "spores", "medium",
    "Spanish moss hanging from a tree is",
    ["a flowering plant, not a true moss", "a moss gametophyte", "a fern prothallus", "a fungus"],
    "a flowering plant, not a true moss",
    "Spanish moss is a bromeliad. It is an epiphyte with tiny flowers. True mosses do not make flowers.",
)
data(
    "spores", "easy",
    "Which patch released the most spores?",
    "Students tapped equal areas of four practice samples onto slides and counted spores. These counts are for practice.",
    ["Fern frond", "Moss cushion", "Pine needle", "Rose petal"],
    "Fern frond",
    bars("Sample", "Spores counted", [("Moss cushion", 40), ("Fern frond", 120), ("Pine needle", 0), ("Rose petal", 0)]),
    "The fern frond carried ripe sori, so it dropped the most spores. Pine needles and rose petals are not spore-making structures.",
)

# --- flowers, fruits, seeds ---
mc(
    "flowers_seeds", "easy",
    "A stamen is made of",
    ["an anther and a filament", "a stigma, style, and ovary", "a sepal and a petal", "a root and a hair"],
    "an anther and a filament",
    "The filament holds up the anther. Pollen forms in the anther. The stigma, style, and ovary belong to the pistil.",
)
mc(
    "flowers_seeds", "easy",
    "Pollination is the transfer of pollen",
    ["from an anther to a stigma", "from an egg to a sperm", "from a root to a leaf", "from a seed to a fruit"],
    "from an anther to a stigma",
    "Pollination moves pollen to the stigma. Fertilization is the later joining of sperm and egg inside the ovule.",
)
tf(
    "flowers_seeds", "easy",
    "Fertilization and pollination are the same event.",
    False,
    "Pollination delivers pollen to the stigma. Fertilization happens later, when a sperm nucleus joins the egg.",
)
mc(
    "flowers_seeds", "medium",
    "A perfect flower has",
    ["both stamens and a pistil", "only petals", "no reproductive parts", "seeds already formed"],
    "both stamens and a pistil",
    "Perfect means both male and female parts are in the same flower. A flower can be perfect even if it lacks petals.",
)
mc(
    "flowers_seeds", "medium",
    "A complete flower has",
    ["sepals, petals, stamens, and a pistil", "only a pistil", "only wind-blown pollen", "roots, stems, and leaves"],
    "sepals, petals, stamens, and a pistil",
    "Those are the four whorls. If any whorl is missing, the flower is incomplete. A perfect flower can still be incomplete.",
)
mc(
    "flowers_seeds", "medium",
    "Corn is monoecious because",
    ["separate male and female flowers grow on the same plant", "each flower has both stamens and a pistil", "it never flowers", "male and female plants are different individuals"],
    "separate male and female flowers grow on the same plant",
    "The tassel is a cluster of male flowers. The ear is female. Both are on one corn plant, so the species is monoecious.",
)
mc(
    "flowers_seeds", "hard",
    "A holly is often dioecious, which means",
    ["a plant has only male flowers or only female flowers", "every flower is perfect", "it reproduces only by spores", "it has no stems"],
    "a plant has only male flowers or only female flowers",
    "Only the female holly plants make berries. A male plant nearby can supply the pollen.",
)
mc(
    "flowers_seeds", "easy",
    "In botany, a fruit develops from",
    ["the ovary of a flower", "the root cap", "a fern sorus", "the cork cambium"],
    "the ovary of a flower",
    "After fertilization, the ovary wall becomes the fruit. The ovules inside become seeds. Some fruits also include other flower parts.",
)
multi(
    "flowers_seeds", "medium",
    "Select ALL that are fruits in the botanical sense.",
    ["Tomato", "Pea pod", "Cucumber", "Carrot"],
    ["Tomato", "Pea pod", "Cucumber"],
    "Tomatoes, pea pods, and cucumbers develop from ovaries and hold seeds, so they are fruits. A carrot is a root.",
)
mc(
    "flowers_seeds", "medium",
    "A peach, with one seed inside a hard pit and a fleshy outside, is a",
    ["drupe", "grain", "cone", "bulb"],
    "drupe",
    "A drupe has a fleshy outer layer and a stony inner layer around the seed. Cherries, olives, and peaches are drupes.",
)
mc(
    "flowers_seeds", "hard",
    "A tomato is a berry because",
    ["the whole ovary wall is fleshy and it has several seeds", "it grows on a tree and has a stone", "it is a root", "it is a dry fruit that splits"],
    "the whole ovary wall is fleshy and it has several seeds",
    "In botany a berry is a fleshy fruit from one ovary, with many seeds. Grapes and tomatoes fit. A strawberry does not, because its little 'seeds' are separate fruits on the surface.",
)
mc(
    "flowers_seeds", "hard",
    "The core of an apple is the ovary. The part you eat is mostly",
    ["swollen receptacle, so an apple is an accessory fruit", "root tissue", "a fern prothallus", "bark"],
    "swollen receptacle, so an apple is an accessory fruit",
    "An accessory fruit includes tissue that is not the ovary wall. An apple is also a pome.",
)
mc(
    "flowers_seeds", "medium",
    "A maple samara is a fruit adapted for",
    ["wind dispersal", "sticking to fur with no wing", "swimming sperm", "underground storage like a tuber"],
    "wind dispersal",
    "The wing of a samara spins as it falls, so the seed can travel away from the parent tree.",
)
mc(
    "flowers_seeds", "easy",
    "The scar where a seed was attached inside the fruit is the",
    ["hilum", "stoma", "lenticel", "node"],
    "hilum",
    "The hilum is the mark left by the stalk of the ovule. On a bean seed it is the oval scar on the seed coat.",
)
mc(
    "flowers_seeds", "medium",
    "In a bean seed, the two large halves that store food are",
    ["cotyledons", "root caps", "sepals", "anthers"],
    "cotyledons",
    "A bean is a dicot, so the embryo has two cotyledons. They take up most of the seed. The tiny plant axis lies between them.",
)
mc(
    "flowers_seeds", "medium",
    "In a corn grain, most of the stored food is",
    ["endosperm", "the seed coat alone", "a fruit wing", "bark"],
    "endosperm",
    "Corn is a monocot. The single cotyledon stays small, and the endosperm feeds the embryo. The grain is also a fruit, because the ovary wall is stuck to the seed coat.",
)
mc(
    "flowers_seeds", "hard",
    "Double fertilization in a flowering plant produces",
    ["a zygote and the endosperm", "two sporophytes and no food", "a spore and a cone", "only pollen"],
    "a zygote and the endosperm",
    "One sperm joins the egg and starts the embryo. A second sperm joins the central cell and starts the endosperm, the food tissue. This happens in angiosperms.",
)
free(
    "flowers_seeds", "easy",
    "Which part of the embryo becomes the first root?",
    "radicle",
    ["radicle", "the radicle"],
    "The radicle is the embryonic root. The hypocotyl is the stem region below the cotyledons, and the epicotyl is above them.",
)
data(
    "flowers_seeds", "medium",
    "Which flower shape in this practice count is most likely pollinated by wind?",
    "Students sorted 40 flowers of each kind. 'Tiny, no petals, dangling stamens' matches a grass-type flower. The other kinds are showy.",
    ["Tiny flowers with no petals and dangling stamens", "Large red flowers with nectar", "Blue flowers with a sweet scent", "Flowers with a landing platform and nectar guides"],
    "Tiny flowers with no petals and dangling stamens",
    bars("Flower type", "Pollen grains caught on a sticky slide nearby", [("Tiny, no petals", 90), ("Large red", 12), ("Blue, scented", 8), ("Landing platform", 10)]),
    "Wind-pollinated flowers shed a lot of pollen and do not spend resources on showy petals. The high count fits that type. Showy flowers advertise to animals.",
)

# --- growth ---
mc(
    "growth", "easy",
    "Meristem cells are",
    ["unspecialized cells that keep dividing", "dead cells that only store wood", "pollen grains", "fully grown root hairs"],
    "unspecialized cells that keep dividing",
    "Meristems are the growing places. Their cells can still divide and later become specialized tissues.",
)
mc(
    "growth", "easy",
    "Primary growth makes a plant",
    ["longer at the tips of shoots and roots", "thicker by adding wood", "produce only fruits", "lose its cuticle"],
    "longer at the tips of shoots and roots",
    "Apical meristems cause primary growth. Secondary growth, from lateral meristems, makes stems and roots thicker.",
)
mc(
    "growth", "medium",
    "Grasses can keep growing after the tips are mowed because they have",
    ["intercalary meristems above the nodes", "no meristems at all", "flowers in the roots", "a root cap on every leaf"],
    "intercalary meristems above the nodes",
    "Intercalary meristems sit between mature regions, often at the base of grass leaves and internodes. Mowing removes the tip, but those meristems remain.",
)
tf(
    "growth", "easy",
    "An annual plant completes its life cycle in one growing season.",
    True,
    "Annuals grow, flower, set seed, and die within a year. Biennials take two seasons. Perennials live and flower for many years.",
)
mc(
    "growth", "medium",
    "A carrot that grows a storage root the first year and flowers the second year is a",
    ["biennial", "annual that lives for decades", "fern", "gymnosperm"],
    "biennial",
    "Biennials usually store food in the first season and use it to flower in the second. Many garden carrots are pulled before that second year.",
)
mc(
    "growth", "medium",
    "Phototropism is growth",
    ["toward or away from light", "only in response to touch", "only downward, no matter the light", "that makes wood"],
    "toward or away from light",
    "Shoots usually bend toward light. Auxin collects on the shaded side and those cells elongate, so the tip curves.",
)
mc(
    "growth", "medium",
    "A root that turns downward is showing",
    ["positive gravitropism", "photoperiodism", "abscission", "double fertilization"],
    "positive gravitropism",
    "Positive gravitropism is growth toward gravity. Shoots usually show negative gravitropism and grow up.",
)
mc(
    "growth", "hard",
    "A vine that coils around a stake is responding by",
    ["thigmotropism", "only photoperiodism", "guttation", "spore release"],
    "thigmotropism",
    "Thigmotropism is growth in response to touch. Tendrils use it to wrap around a support.",
)
mc(
    "growth", "medium",
    "Which hormone is most closely tied to fruit ripening and to leaves dropping?",
    ["Ethylene", "Chlorophyll", "Cellulose", "Nitrogen gas"],
    "Ethylene",
    "Ethylene is a gas. Ripening fruit releases it, and it also plays a part in abscission. Auxin is more about elongation and apical dominance.",
)
mc(
    "growth", "hard",
    "Abscisic acid helps a plant",
    ["close stomata during drought and keep seeds dormant", "make wood rings", "attract pollinators", "fix nitrogen gas by itself"],
    "close stomata during drought and keep seeds dormant",
    "Abscisic acid is a stress and dormancy hormone. It is not the same thing as abscission, even though the names look alike. Ethylene is more directly tied to leaf drop.",
)
mc(
    "growth", "medium",
    "Gibberellins are known for",
    ["making stems elongate and helping some seeds germinate", "forming the Casparian strip", "building cellulose only", "carrying water in xylem"],
    "making stems elongate and helping some seeds germinate",
    "Gibberellins promote cell elongation and can break dormancy in some seeds. Dwarf plants may be short because they make less of this hormone.",
)
mc(
    "growth", "hard",
    "A 'short-day' plant such as a chrysanthemum flowers when",
    ["the night is long enough", "the soil is frozen", "it is kept in continuous light with no dark period", "root hairs are removed"],
    "the night is long enough",
    "Day length is sensed, but the length of uninterrupted darkness is what these plants measure. A brief flash of light in the middle of the night can stop a short-day plant from flowering.",
)
tf(
    "growth", "medium",
    "Many plant cells stay totipotent, so a cutting or a bit of tissue can grow into a whole new plant.",
    True,
    "Totipotent cells can still produce every kind of cell. That is why stem cuttings, leaf cuttings, and tissue culture can regenerate a plant.",
)
mc(
    "growth", "easy",
    "Differentiation is the process in which",
    ["cells take on special structures and jobs", "a seed coat forms annual rings", "pollen turns into wood", "all cells stay identical forever"],
    "cells take on special structures and jobs",
    "A meristem cell can become a vessel, a fiber, or a guard cell. As it differentiates, its shape and chemistry change to fit that job.",
)
free(
    "growth", "medium",
    "Name the plant hormone, made in the shoot tip, that causes stems to bend toward light.",
    "auxin",
    ["auxin", "auxins", "indoleacetic acid", "IAA"],
    "Auxin moves to the shaded side of a shoot tip. Cells there elongate more, so the shoot bends toward the light.",
)
data(
    "growth", "easy",
    "On which day was the seedling tallest?",
    "Height of one bean seedling was measured at the same time each day. Numbers are a practice record.",
    ["Day 10", "Day 2", "Day 4", "Day 6"],
    "Day 10",
    line("Day", "Height (cm)", "Seedling", [("2", 3), ("4", 6), ("6", 10), ("8", 13), ("10", 15)]),
    "The line keeps rising, and day 10 is the highest point. Primary growth at the shoot tip added length through the week.",
)

# --- transport ---
mc(
    "transport", "easy",
    "Xylem vessels and tracheids are",
    ["dead when they are mature and working", "alive and full of cytoplasm when they carry water", "the same cells as guard cells", "found only in flowers"],
    "dead when they are mature and working",
    "The living contents break down, leaving a hollow tube. Thick walls, often with lignin, keep the tube from collapsing.",
)
mc(
    "transport", "medium",
    "Sieve-tube members in the phloem",
    ["are alive but have no nucleus when they are mature", "are dead hollow tubes like vessels", "make pollen", "are the same as root hairs"],
    "are alive but have no nucleus when they are mature",
    "A companion cell next to each sieve-tube member keeps its nucleus and supports the sieve tube. Sugars move through the sieve tube.",
)
mc(
    "transport", "medium",
    "In the pressure-flow idea, sugar moves in the phloem from",
    ["a source, such as a leaf, toward a sink, such as a root or fruit", "the root cap up through the cuticle", "a sink toward a source only", "the heartwood to the cork"],
    "a source, such as a leaf, toward a sink, such as a root or fruit",
    "A source loads sugar into the phloem. Water follows, pressure rises, and the solution is pushed toward a sink that unloads the sugar.",
)
mc(
    "transport", "hard",
    "Cohesion of water in the xylem means water molecules",
    ["stick to one another", "repel one another so the column breaks", "turn into starch", "leave through the cork only"],
    "stick to one another",
    "Hydrogen bonds make water molecules cling. Adhesion is water sticking to the xylem wall. Together they help the water column stay continuous.",
)
tf(
    "transport", "medium",
    "Adhesion is water sticking to the cellulose walls of the xylem.",
    True,
    "Adhesion helps hold water in the narrow tubes. Cohesion holds the water molecules to each other. Transpiration supplies the pull.",
)
mc(
    "transport", "medium",
    "Guttation is",
    ["liquid water forced out of leaf tips when root pressure is high", "the same process as transpiration", "the making of pollen", "wood formation"],
    "liquid water forced out of leaf tips when root pressure is high",
    "On cool, damp nights, transpiration is low and root pressure can push xylem sap out special pores called hydathodes. The drops are liquid, not vapor.",
)
mc(
    "transport", "hard",
    "Hydathodes differ from stomata because hydathodes",
    ["release liquid water and do not open and close to regulate gases the way stomata do", "are root hairs", "make sugar", "are annual rings"],
    "release liquid water and do not open and close to regulate gases the way stomata do",
    "Guttation droplets come from hydathodes, often at leaf margins. Stomata are the gas pores between guard cells.",
)
mc(
    "transport", "easy",
    "Wilting happens when",
    ["cells lose turgor pressure", "the vacuole is so full that the cell is rigid", "the plant makes extra wood", "stomata turn into seeds"],
    "cells lose turgor pressure",
    "Turgor is the pressure of the vacuole against the wall. If water is scarce, that pressure falls and soft parts droop.",
)
mc(
    "transport", "medium",
    "Water enters a root hair by osmosis when",
    ["the soil solution is more dilute than the cell sap", "the soil is saltier than the cell", "the hair is full of air", "sugar is pumped out of the xylem into the soil"],
    "the soil solution is more dilute than the cell sap",
    "Osmosis moves water toward the side with more dissolved material. A salty soil can pull water out of roots instead.",
)
mc(
    "transport", "hard",
    "Mineral ions often enter root cells by",
    ["active transport, which uses energy", "osmosis, the same way water moves", "diffusion through the cuticle of a leaf only", "pollination"],
    "active transport, which uses energy",
    "Roots can take up ions even when those ions are scarcer in the soil than in the cell. That uphill movement needs membrane pumps and energy.",
)
mc(
    "transport", "medium",
    "The oxygen gas released in photosynthesis comes from",
    ["water", "the carbon in carbon dioxide", "nitrogen gas", "soil minerals"],
    "water",
    "Light reactions split water. The oxygen atoms from water become O2. The carbon in carbon dioxide ends up in sugar, not in the oxygen gas.",
)
tf(
    "transport", "easy",
    "Carbon dioxide enters a leaf mainly through open stomata.",
    True,
    "The cuticle blocks gases. Stomata are the controlled openings. When they shut to save water, carbon dioxide intake drops too.",
)
free(
    "transport", "medium",
    "Name the tissue made of dead, hollow cells that carries water up a plant.",
    "xylem",
    ["xylem"],
    "Vessels and tracheids are dead at maturity, so water can flow through them. Phloem, which carries sugar, is made of living cells.",
)
mc(
    "transport", "hard",
    "Why can root pressure not explain water reaching the top of a tall tree?",
    ["Root pressure is too weak, and it is lowest in the daytime when transpiration is highest", "Trees have no xylem", "Phloem carries all of the water", "Tall trees do not transpire"],
    "Root pressure is too weak, and it is lowest in the daytime when transpiration is highest",
    "Root pressure can push water a short way and can cause guttation. The cohesion-tension pull from transpiration is what supplies a tall crown.",
)
data(
    "transport", "medium",
    "On which day was the plant most water-stressed?",
    "A practice sensor recorded how firm the leaves were. Lower turgor means the plant is closer to wilting. The plant was watered only on day 1.",
    ["Day 4", "Day 1", "Day 2", "All days were equal"],
    "Day 4",
    line("Day", "Leaf turgor (relative)", "Turgor", [("1", 10), ("2", 8), ("3", 5), ("4", 2)]),
    "Turgor falls each day after watering. Day 4 is the lowest, so the cells are closest to wilting. Watering would raise turgor again.",
)
mc(
    "transport", "medium",
    "Phloem can move sugar",
    ["both up and down, toward whichever sink is using or storing it", "only upward, like xylem water", "only into the atmosphere as vapor", "only through stomata"],
    "both up and down, toward whichever sink is using or storing it",
    "A leaf is a source in summer. A growing bud, a fruit, or a storage root can be a sink. The direction depends on where sugar is loaded and unloaded.",
)
