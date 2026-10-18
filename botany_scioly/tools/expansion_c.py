"""Original questions: groups, history, genetics, photosynthesis, taxonomy."""

from expansion_lib import bars, data, free, line, mc, multi, tf

# --- plant groups ---
mc(
    "plant_groups", "easy",
    "Land plants are called embryophytes because",
    ["the young embryo is protected in parent tissue", "they all live in the ocean", "they never make a multicellular body", "they lack chlorophyll"],
    "the young embryo is protected in parent tissue",
    "An embryophyte keeps the developing embryo inside the parent. Many algae release a zygote that develops on its own.",
)
mc(
    "plant_groups", "medium",
    "Kelp looks like a plant, but it is",
    ["a large alga, not a land plant", "a moss", "a conifer", "a flowering tree"],
    "a large alga, not a land plant",
    "Kelp is a brown alga. It has holdfasts, not true roots, and it does not protect an embryo the way land plants do.",
)
mc(
    "plant_groups", "easy",
    "Mosses are nonvascular, so they",
    ["have no true xylem and phloem", "make flowers", "add annual wood rings", "enclose seeds in fruit"],
    "have no true xylem and phloem",
    "Without vascular tissue, mosses stay low and live in damp places. Their 'roots' are rhizoids.",
)
mc(
    "plant_groups", "medium",
    "Ferns differ from mosses because ferns",
    ["have vascular tissue and a dominant sporophyte", "make flowers and fruit", "have no spores", "are algae"],
    "have vascular tissue and a dominant sporophyte",
    "Ferns have xylem and phloem, so they can grow taller than mosses. They still use spores and need water for sperm to swim.",
)
mc(
    "plant_groups", "easy",
    "A pine is a gymnosperm because its seeds are",
    ["not enclosed in a fruit", "formed inside a fleshy ovary", "actually spores", "made by a moss capsule"],
    "not enclosed in a fruit",
    "Gymnosperm means 'naked seed.' Pine seeds sit on cone scales. They are not wrapped in an ovary wall.",
)
mc(
    "plant_groups", "easy",
    "Angiosperms are the plants that",
    ["make flowers and enclose seeds in fruit", "only make spores", "have no leaves", "are all algae"],
    "make flowers and enclose seeds in fruit",
    "The flower is the reproductive shoot. After pollination and fertilization, the ovary becomes a fruit around the seeds.",
)
multi(
    "plant_groups", "medium",
    "Select ALL traits that are typical of monocots.",
    ["One cotyledon", "Flower parts in multiples of three", "Parallel leaf veins", "Vascular bundles in a ring in the stem"],
    ["One cotyledon", "Flower parts in multiples of three", "Parallel leaf veins"],
    "Monocots usually have one seed leaf, floral parts in threes, and parallel veins. A ring of stem bundles is the dicot pattern. Scattered bundles are typical of monocot stems.",
)
multi(
    "plant_groups", "medium",
    "Select ALL traits that are typical of dicots (eudicots).",
    ["Two cotyledons", "Netlike leaf veins", "Flower parts in fours or fives", "Seeds sitting open on a cone scale"],
    ["Two cotyledons", "Netlike leaf veins", "Flower parts in fours or fives"],
    "Those three traits fit many dicots. Naked seeds on a cone scale are a gymnosperm trait, not a dicot trait.",
)
mc(
    "plant_groups", "medium",
    "A cryptogam is a plant that reproduces with",
    ["spores, without flowers or seeds", "flowers only", "cones that hold fruit", "tubers only"],
    "spores, without flowers or seeds",
    "Mosses, ferns, and their relatives are cryptogams. The name refers to 'hidden' reproduction. Seed plants are not cryptogams.",
)
tf(
    "plant_groups", "hard",
    "Every embryophyte is a cryptogam.",
    False,
    "All land plants are embryophytes, including seed plants. Cryptogams are the spore-producing land plants. A sunflower is an embryophyte but not a cryptogam.",
)
mc(
    "plant_groups", "easy",
    "A herbaceous plant",
    ["has soft, nonwoody stems", "adds a thick cylinder of wood every year", "is always a moss", "never photosynthesizes"],
    "has soft, nonwoody stems",
    "Herbaceous stems stay green and soft. A woody plant has persistent stems thickened by secondary growth.",
)
mc(
    "plant_groups", "medium",
    "Ginkgo is",
    ["a gymnosperm", "an angiosperm", "a fern", "a brown alga"],
    "a gymnosperm",
    "Ginkgo has seeds that are not enclosed in a fruit, so it is a gymnosperm. The fleshy covering is part of the seed, not a true fruit.",
)
mc(
    "plant_groups", "hard",
    "Club mosses are lycophytes. They differ from true ferns because they",
    ["have small leaves with a single vein, and they are not ferns", "make flowers", "are brown algae", "lack chlorophyll"],
    "have small leaves with a single vein, and they are not ferns",
    "Lycophytes are an older lineage of vascular plants. Their leaves are microphylls. True ferns have larger, branching leaves called fronds.",
)
free(
    "plant_groups", "easy",
    "What group of seed plants encloses its seeds in a fruit?",
    "angiosperms",
    ["angiosperms", "angiosperm", "flowering plants", "anthophyta"],
    "Angiosperms are the flowering plants. The ovary wall becomes the fruit around the seeds.",
)
data(
    "plant_groups", "medium",
    "Which plant in the table is the monocot?",
    "Four practice specimens were scored. A check means the trait was present.",
    ["Plant C", "Plant A", "Plant B", "Plant D"],
    "Plant C",
    {
        "type": "bar",
        "xLabel": "Trait score (1 = present)",
        "yLabel": "Number of monocot-type traits",
        "points": [
            {"label": "A net veins, 5 petals", "value": 0},
            {"label": "B two cotyledons", "value": 0},
            {"label": "C parallel veins, 3 petals", "value": 2},
            {"label": "D cone, naked seeds", "value": 0},
        ],
    },
    "Plant C has two classic monocot traits: parallel veins and flower parts in threes. A and B fit dicots. D is a gymnosperm, not a monocot.",
)
mc(
    "plant_groups", "medium",
    "Reindeer moss is",
    ["a lichen, not a moss", "a true moss", "a conifer", "a fruit"],
    "a lichen, not a moss",
    "A lichen is a fungus living with an alga or a cyanobacterium. The common name 'moss' is misleading.",
)

# --- history ---
mc(
    "history", "easy",
    "Theophrastus, a student of Aristotle, is remembered because he",
    ["wrote early systematic books about plants", "invented the microscope", "discovered the Calvin cycle", "bred the first hybrid corn"],
    "wrote early systematic books about plants",
    "His works, including Enquiry into Plants, described plant form and classified plants. Later writers called him the Father of Botany.",
)
mc(
    "history", "medium",
    "Linnaeus published the two-word naming system still used for plants in",
    ["the 1700s", "ancient Egypt, about 3000 BCE", "2020", "the time of the first land plants"],
    "the 1700s",
    "Species Plantarum, in 1753, is the starting point for modern plant names. Each species gets a genus name and a species epithet.",
)
mc(
    "history", "medium",
    "Robert Hooke saw 'cells' in 1665 while looking at",
    ["cork, which is dead plant tissue", "a living chloroplast under an electron microscope", "DNA", "a pollen tube on a stigma"],
    "cork, which is dead plant tissue",
    "Cork cells were empty boxes. Hooke named the little rooms cells. He was seeing cell walls, not living cells at work.",
)
mc(
    "history", "hard",
    "van Helmont grew a willow in a pot of soil and concluded, partly incorrectly, that the added mass came from",
    ["water alone", "the soil minerals alone, with no water involved", "sunlight turning into wood with no water or air", "pollen"],
    "water alone",
    "The soil lost very little mass, so he decided water was the source. He missed carbon dioxide from the air, which supplies most of the dry mass.",
)
mc(
    "history", "medium",
    "Joseph Priestley's experiments in the 1770s showed that a plant can",
    ["restore air that a candle or an animal had 'spoiled'", "make nitrogen fertilizer from rock", "live without light forever", "turn lead into gold"],
    "restore air that a candle or an animal had 'spoiled'",
    "A mint plant kept a mouse alive, or let a candle burn, in air that combustion had changed. He had found that plants change the gases in air.",
)
mc(
    "history", "medium",
    "Jan Ingenhousz showed that plants refresh the air",
    ["only in light, and mainly from green parts", "only in the dark", "only from the roots, never the leaves", "only when they are flowering"],
    "only in light, and mainly from green parts",
    "In 1779 he linked oxygen release to sunlight and to green tissue. That connected plants, light, and the gas animals need.",
)
mc(
    "history", "hard",
    "Gregor Mendel's pea experiments were ignored for decades and then",
    ["rediscovered around 1900", "lost forever", "shown to work only for animals, not plants", "replaced by the idea that traits never pass to offspring"],
    "rediscovered around 1900",
    "Mendel published in 1866. About 1900, other biologists found the same patterns and his work became the start of genetics.",
)
mc(
    "history", "medium",
    "Melvin Calvin worked out",
    ["the path of carbon in the sugar-building reactions of photosynthesis", "the structure of DNA with Franklin, Watson, and Crick", "how to name plants with two words", "the cause of Dutch elm disease"],
    "the path of carbon in the sugar-building reactions of photosynthesis",
    "The Calvin cycle, in the chloroplast stroma, fixes carbon dioxide into sugars. Calvin received a Nobel Prize for that work.",
)
tf(
    "history", "easy",
    "The word cell was first used for the boxlike spaces in cork.",
    True,
    "Hooke coined the word in Micrographia in 1665. The cell theory, that living things are made of cells, came later.",
)
mc(
    "history", "hard",
    "Nehemiah Grew and Marcello Malpighi are important in botany because they",
    ["described plant anatomy, including vessels, in the 1600s", "invented binomial names in 1753", "discovered nitrogen fixation in 1901", "bred Golden Rice"],
    "described plant anatomy, including vessels, in the 1600s",
    "Both used early microscopes to study internal plant structure. They worked at about the same time as Hooke.",
)
mc(
    "history", "medium",
    "Charles Darwin and his son Francis studied",
    ["how grass seedlings bend toward light", "the genetic code", "how to edit genes with CRISPR", "the Calvin cycle"],
    "how grass seedlings bend toward light",
    "Their experiments in the 1880s showed that the tip of the coleoptile senses light. That work led toward the discovery of auxin.",
)
free(
    "history", "easy",
    "Who introduced the two-word scientific name for each species?",
    "Linnaeus",
    ["Linnaeus", "Carl Linnaeus", "Carolus Linnaeus", "Carl von Linne", "Linnaeus (Carl)"],
    "Linnaeus gave every species a genus name plus a species epithet, such as Quercus alba for white oak.",
)
mc(
    "history", "hard",
    "Which sequence matches history?",
    ["Hooke names cells, then Ingenhousz links light to oxygen release, then Mendel studies peas", "Mendel studies peas, then Hooke names cells, then Theophrastus writes his books", "Calvin describes the carbon cycle, then Theophrastus invents the microscope", "Linnaeus names cells in cork"],
    "Hooke names cells, then Ingenhousz links light to oxygen release, then Mendel studies peas",
    "Hooke published in 1665, Ingenhousz in 1779, and Mendel in 1866. Theophrastus lived in ancient Greece, long before any of them.",
)
data(
    "history", "easy",
    "Which scientist's work is earliest in this list?",
    "Bar height is how many years before 2000 the work was published. A taller bar is an older discovery. These are timeline markers, not measurements of importance.",
    ["Hooke, cells", "Linnaeus, two-word names", "Mendel, peas", "Calvin, carbon path"],
    "Hooke, cells",
    bars("Work", "Years before 2000", [("Hooke, cells", 335), ("Linnaeus, names", 247), ("Mendel, peas", 134), ("Calvin, carbon path", 50)]),
    "Hooke's bar is the tallest, so his work is the oldest of the four. He named cells in 1665, before Linnaeus, Mendel, and Calvin.",
)
mc(
    "history", "medium",
    "Binomial nomenclature means a species name has",
    ["two words: the genus and the species epithet", "a number for each chromosome", "only a common name", "four words, one for each flower whorl"],
    "two words: the genus and the species epithet",
    "Acer rubrum is a binomial. Acer is the genus. rubrum is the species epithet. Together they name the red maple.",
)

# --- genetics ---
mc(
    "genetics", "easy",
    "In alternation of generations, a plant switches between",
    ["a haploid gametophyte and a diploid sporophyte", "a root and a leaf, with no change in chromosomes", "two diploid sporophytes only", "a seed and a fruit only"],
    "a haploid gametophyte and a diploid sporophyte",
    "The gametophyte makes gametes. Fertilization starts the sporophyte. The sporophyte makes spores by meiosis, and the cycle repeats.",
)
mc(
    "genetics", "medium",
    "In a flowering plant, the pollen grain is",
    ["the male gametophyte", "the whole sporophyte", "a seed", "a fruit"],
    "the male gametophyte",
    "Pollen is tiny and haploid. It grows a tube and delivers sperm. The big plant you see is the sporophyte.",
)
mc(
    "genetics", "hard",
    "The female gametophyte of a flowering plant is",
    ["the embryo sac inside the ovule", "the whole flower", "the trunk of the tree", "the pollen grain"],
    "the embryo sac inside the ovule",
    "The embryo sac is a few haploid cells, including the egg. It is hidden inside the ovule, which is inside the ovary.",
)
tf(
    "genetics", "easy",
    "Meiosis cuts the chromosome number in half.",
    True,
    "Meiosis makes haploid spores or, in animals, gametes. Mitosis copies a cell without changing the chromosome number.",
)
mc(
    "genetics", "medium",
    "A plant with the genotype Tt for height, when T is tall and dominant, looks",
    ["tall", "short", "medium, halfway between the parents", "unable to grow"],
    "tall",
    "One dominant allele is enough to give the dominant trait. The plant is heterozygous, but its phenotype is tall.",
)
mc(
    "genetics", "medium",
    "Two heterozygous tall pea plants, Tt and Tt, are crossed. The expected phenotype ratio among many offspring is about",
    ["3 tall : 1 short", "1 tall : 1 short", "all short", "1 tall : 2 short : 1 medium"],
    "3 tall : 1 short",
    "The Punnett square gives TT, Tt, Tt, and tt. Three of the four genotypes have at least one T, so about three-fourths are tall.",
)
mc(
    "genetics", "easy",
    "An allele is",
    ["a version of a gene", "a kind of root", "a whole chromosome set from another kingdom", "a fruit type"],
    "a version of a gene",
    "A gene may come in different versions, such as purple flowers or white flowers. Those versions are alleles.",
)
mc(
    "genetics", "medium",
    "Genotype differs from phenotype because genotype is",
    ["the alleles the organism has, while phenotype is the trait you observe", "only the trait you see", "the soil type", "the scientific name"],
    "the alleles the organism has, while phenotype is the trait you observe",
    "Tt and TT can have the same tall phenotype and different genotypes. The environment can also affect the phenotype.",
)
mc(
    "genetics", "medium",
    "A runner that grows a new strawberry plant produces",
    ["a clone, genetically the same as the parent", "offspring that must be genetically unique", "seeds by meiosis in the stem", "a new species every time"],
    "a clone, genetically the same as the parent",
    "Vegetative reproduction copies the parent's cells by mitosis. The new plant is a clone, unless a mutation occurs.",
)
mc(
    "genetics", "hard",
    "In a graft, the scion and the rootstock",
    ["keep their own genes; the fruit matches the scion", "fuse into one new genotype in every cell", "become a fern", "exchange all of their chromosomes"],
    "keep their own genes; the fruit matches the scion",
    "Grafting joins tissues so water and sugar can move. It does not mix the DNA of the two plants. Apples are often a named scion grafted onto a sturdy rootstock.",
)
mc(
    "genetics", "hard",
    "Polyploidy means a plant has",
    ["more than two complete sets of chromosomes", "no nucleus", "only one cell", "flowers with no petals, by definition"],
    "more than two complete sets of chromosomes",
    "Many crops are polyploid. Modern bread wheat has six sets. Extra sets can make larger cells and are common in plant evolution.",
)
tf(
    "genetics", "medium",
    "Self-pollination means pollen comes from the same plant, often the same flower.",
    True,
    "Many pea flowers self-pollinate before they open. Cross-pollination brings pollen from a different plant.",
)
free(
    "genetics", "easy",
    "What word describes an organism with two identical alleles for a gene, such as TT or tt?",
    "homozygous",
    ["homozygous", "homozygote"],
    "Homozygous means both alleles match. Heterozygous means the two alleles differ, as in Tt.",
)
mc(
    "genetics", "medium",
    "In mosses the gametophyte is the plant you notice. In flowering plants the plant you notice is the",
    ["sporophyte", "spore", "protonema only", "pollen grain only"],
    "sporophyte",
    "The trend in land plants is toward a larger sporophyte and a smaller gametophyte. In flowers, the gametophytes are microscopic.",
)
data(
    "genetics", "medium",
    "A student crossed two heterozygous purple-flowered plants. Purple is dominant. Out of 400 offspring, about how many should have white flowers?",
    "The bars show a practice count from that cross. Purple is P and white is pp.",
    ["About 100", "About 400", "About 0", "About 300"],
    "About 100",
    bars("Flower color", "Number of offspring", [("Purple", 305), ("White", 95)]),
    "A heterozygous cross is expected to give about one-fourth recessive offspring. One-fourth of 400 is 100. The count of 95 is close to that prediction.",
)
mc(
    "genetics", "hard",
    "Sperm of a fern are made by the gametophyte using",
    ["mitosis, because the gametophyte is already haploid", "meiosis, which would cut the chromosome number again", "double fertilization", "grafting"],
    "mitosis, because the gametophyte is already haploid",
    "Meiosis already happened when the sporophyte made spores. The haploid gametophyte makes gametes by mitosis.",
)

# --- photosynthesis ---
mc(
    "photosynthesis", "easy",
    "A balanced summary of photosynthesis is",
    ["carbon dioxide + water + light → sugar + oxygen", "sugar + oxygen → carbon dioxide + water + light", "nitrogen + soil → sugar + oxygen", "oxygen + light → carbon dioxide + water"],
    "carbon dioxide + water + light → sugar + oxygen",
    "Chlorophyll captures the light. Carbon dioxide and water are the raw materials. Sugar stores energy, and oxygen is released.",
)
mc(
    "photosynthesis", "medium",
    "The light reactions happen in the",
    ["thylakoid membranes", "stroma only, with no membranes", "central vacuole", "seed coat"],
    "thylakoid membranes",
    "Chlorophyll in the thylakoids absorbs light, water is split, and ATP and NADPH are made. The Calvin cycle then runs in the stroma.",
)
mc(
    "photosynthesis", "medium",
    "The Calvin cycle needs ATP and NADPH from the light reactions. It occurs in the",
    ["stroma", "root cap", "cuticle", "cell wall"],
    "stroma",
    "The stroma is the fluid of the chloroplast. Carbon dioxide is fixed there and built into sugars. The cycle does not capture light itself.",
)
tf(
    "photosynthesis", "medium",
    "The Calvin cycle can continue for a short time in the dark if ATP and NADPH are already available.",
    True,
    "The cycle itself does not use light. It stops once the ATP and NADPH from the light reactions run out, so it cannot run all night.",
)
mc(
    "photosynthesis", "easy",
    "Leaves look green because chlorophyll",
    ["reflects green light and absorbs red and blue", "absorbs green light and reflects red and blue", "absorbs every color equally", "makes green light from sugar"],
    "reflects green light and absorbs red and blue",
    "The colors you see are the ones that bounce back to your eye. Green is used the least by chlorophyll.",
)
mc(
    "photosynthesis", "hard",
    "The oxygen gas from photosynthesis comes from",
    ["water molecules that are split", "the carbon dioxide, which loses its oxygen atoms as O2", "nitrogen gas", "the soil"],
    "water molecules that are split",
    "Experiments with labeled oxygen showed that O2 is released from water. Carbon dioxide's oxygen atoms end up in sugar and in water made by the cycle.",
)
mc(
    "photosynthesis", "medium",
    "If stomata close on a hot afternoon, photosynthesis often slows because",
    ["carbon dioxide cannot enter", "the leaf gets too much carbon dioxide", "xylem turns into phloem", "chlorophyll leaves the cell"],
    "carbon dioxide cannot enter",
    "Closed stomata save water. They also block the carbon dioxide the Calvin cycle needs, so sugar-making slows.",
)
mc(
    "photosynthesis", "medium",
    "Which factor can limit photosynthesis?",
    ["Light, carbon dioxide, or temperature", "Only the phase of the moon", "The color of the flower pot", "The plant's scientific name"],
    "Light, carbon dioxide, or temperature",
    "The rate is held back by whichever requirement is in shortest supply. Enzymes also work poorly if the leaf is too cold or too hot.",
)
mc(
    "photosynthesis", "hard",
    "At the compensation point,",
    ["photosynthesis and respiration exchange equal amounts of carbon dioxide", "the plant makes no ATP in any way", "the plant stops all respiration forever", "only roots photosynthesize"],
    "photosynthesis and respiration exchange equal amounts of carbon dioxide",
    "Below that light level, the plant uses more sugar than it makes. Above it, the plant gains sugar. Respiration continues either way.",
)
tf(
    "photosynthesis", "easy",
    "Plant cells respire in the daytime as well as at night.",
    True,
    "Respiration in mitochondria runs all the time to supply energy. Photosynthesis is added in the light. At night, only respiration continues.",
)
mc(
    "photosynthesis", "medium",
    "Extra sugar from photosynthesis is often stored in the leaf as",
    ["starch", "DNA", "cellulose only, with none stored", "nitrogen gas"],
    "starch",
    "Starch is a chain of glucose. Iodine turns it blue-black, which is a common test that photosynthesis has been storing sugar.",
)
mc(
    "photosynthesis", "hard",
    "C4 plants such as corn first attach carbon dioxide to a molecule in the mesophyll, then release it",
    ["in bundle-sheath cells, where the Calvin cycle runs", "in the root cap", "only at night in the vacuole, with stomata open all day", "outside the leaf as nitrogen"],
    "in bundle-sheath cells, where the Calvin cycle runs",
    "This Kranz anatomy concentrates carbon dioxide around the Calvin-cycle enzyme and reduces photorespiration in hot, bright places.",
)
mc(
    "photosynthesis", "hard",
    "CAM plants such as many cacti",
    ["open stomata at night and store carbon for use in the daytime", "never open stomata", "have no chlorophyll", "fix carbon only in the wood"],
    "open stomata at night and store carbon for use in the daytime",
    "Night opening reduces water loss. The stored acid releases carbon dioxide during the day while stomata stay shut and the light reactions run.",
)
free(
    "photosynthesis", "easy",
    "Name the organelle where photosynthesis happens.",
    "chloroplast",
    ["chloroplast", "chloroplasts", "a chloroplast"],
    "Chlorophyll and the enzymes of photosynthesis are in the chloroplast. Mitochondria handle respiration.",
)
data(
    "photosynthesis", "medium",
    "Which color gave the lowest rate?",
    "Equal intensities of colored light were shone on a water plant. Bubbles of oxygen were counted for one minute. These are practice numbers.",
    ["Green", "Blue", "Red", "They were all equal"],
    "Green",
    bars("Light color", "Oxygen bubbles per minute", [("Blue", 24), ("Green", 4), ("Red", 22), ("White", 30)]),
    "Green produced the fewest bubbles because chlorophyll absorbs green poorly. Blue and red drove much more photosynthesis. White light includes those useful colors.",
)
mc(
    "photosynthesis", "medium",
    "Chlorophyll a is",
    ["the main photosynthetic pigment; chlorophyll b helps collect extra light", "a soil mineral", "the gas released from stomata", "a kind of root"],
    "the main photosynthetic pigment; chlorophyll b helps collect extra light",
    "Chlorophyll a sits in the reaction center. Chlorophyll b and carotenoids pass extra energy to it. They are accessory pigments.",
)

# --- taxonomy ---
mc(
    "taxonomy", "easy",
    "In the name Quercus alba, Quercus is the",
    ["genus", "species epithet", "family", "kingdom"],
    "genus",
    "The first word is the genus and is capitalized. alba, the species epithet, is not capitalized. Both words are italicized or underlined.",
)
tf(
    "taxonomy", "easy",
    "In a handwritten scientific name, both words are underlined.",
    True,
    "Print and web pages use italics. Handwriting uses an underline instead. Only the genus is capitalized.",
)
mc(
    "taxonomy", "medium",
    "Which rank is the narrowest?",
    ["Species", "Kingdom", "Family", "Genus"],
    "Species",
    "A kingdom contains many species. The usual order from broad to narrow is kingdom, phylum, class, order, family, genus, species.",
)
mc(
    "taxonomy", "medium",
    "Two plants in the same genus are",
    ["more closely related than two plants that share only a family", "always the same species", "unrelated", "always able to make a fertile hybrid"],
    "more closely related than two plants that share only a family",
    "Sharing a genus is a closer grouping than sharing only a family. They are still different species if their species epithets differ.",
)
mc(
    "taxonomy", "easy",
    "A dichotomous key works by",
    ["offering two choices at each step", "listing plants in alphabetical order of common names only", "measuring only the height of the plant", "naming every plant after its discoverer"],
    "offering two choices at each step",
    "At each couplet you pick the statement that fits. The choices lead to the next couplet or to a name.",
)
mc(
    "taxonomy", "medium",
    "Common names are less reliable than scientific names because",
    ["one plant may have many common names, and one name may mean different plants", "scientific names never change", "common names include the genus", "plants do not have common names"],
    "one plant may have many common names, and one name may mean different plants",
    "Beargrass, for example, is not a grass. A scientific name is meant to point to one species everywhere.",
)
mc(
    "taxonomy", "easy",
    "Land plants are placed in kingdom",
    ["Plantae", "Animalia", "Fungi", "Bacteria"],
    "Plantae",
    "Kingdom Plantae includes mosses, ferns, conifers, and flowering plants. Many algae are classified outside this kingdom.",
)
mc(
    "taxonomy", "medium",
    "Plants are in domain Eukarya because their cells",
    ["have a nucleus", "have no nucleus", "are always prokaryotic", "lack DNA"],
    "have a nucleus",
    "Eukaryotic cells have a nucleus and other membrane-bound organelles. Bacteria and archaea do not.",
)
free(
    "taxonomy", "medium",
    "What is the species epithet in Acer saccharum, the sugar maple?",
    "saccharum",
    ["saccharum"],
    "Acer is the genus, shared with other maples. saccharum specifies the sugar maple. The epithet is not capitalized.",
)
mc(
    "taxonomy", "hard",
    "Which list is in the correct order from broader to narrower?",
    ["Kingdom, phylum, class, order, family, genus, species", "Species, genus, kingdom, atom", "Family, kingdom, species, genus", "Genus, kingdom, species, order"],
    "Kingdom, phylum, class, order, family, genus, species",
    "Each step is a smaller group. A helpful sentence is 'King Philip came over for good soup.' Domain sits above kingdom.",
)
mc(
    "taxonomy", "medium",
    "Vascular plants are called tracheophytes because they have",
    ["xylem and phloem", "flowers only, and no xylem", "no tissues at all", "seeds but never stems"],
    "xylem and phloem",
    "Tracheids are water-conducting cells. Ferns, conifers, and flowering plants are tracheophytes. Mosses are not.",
)
tf(
    "taxonomy", "medium",
    "All plants with seeds are vascular plants.",
    True,
    "Seed plants have xylem and phloem. The seedless nonvascular plants are the bryophytes. Some seedless plants, such as ferns, are vascular too.",
)
mc(
    "taxonomy", "hard",
    "Modern botanists often say eudicot instead of dicot because",
    ["the old dicot group mixed together plants that are not one natural branch", "monocots were renamed eudicots", "eudicots have one cotyledon", "dicot means 'with flowers'"],
    "the old dicot group mixed together plants that are not one natural branch",
    "Eudicots are the large natural group with three pollen pores and two cotyledons. A few former 'dicots,' such as magnolias in some schemes, sit outside that group. Middle-school keys still say dicot.",
)
data(
    "taxonomy", "easy",
    "Using the key counts below, which plant is the conifer?",
    "A practice key scored four plants. Higher bars mean more conifer traits: needle leaves, woody cone, naked seeds.",
    ["Plant 3", "Plant 1", "Plant 2", "Plant 4"],
    "Plant 3",
    bars("Plant", "Conifer traits present", [("1 broad leaves, flower", 0), ("2 frond and sori", 0), ("3 needles and a cone", 3), ("4 moss cushion", 0)]),
    "Plant 3 has the cone and needle traits. Plant 1 is a flowering plant, plant 2 is a fern, and plant 4 is a moss.",
)
mc(
    "taxonomy", "medium",
    "The scientific name of a species should be written so that",
    ["the genus is capitalized and the species epithet is not", "both words are capitalized", "neither word is capitalized", "only the species epithet is capitalized"],
    "the genus is capitalized and the species epithet is not",
    "Zea mays is correct. zea Mays and Zea Mays are not the standard form.",
)
