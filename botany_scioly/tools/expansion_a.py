"""Original questions: cells, roots, stems, leaves."""

from expansion_lib import bars, data, free, line, mc, multi, tf

# --- plant cells ---
mc(
    "plant_cells", "easy",
    "Plasmodesmata are",
    ["channels through cell walls that connect neighboring cells", "pores on a leaf that let gases in", "the tubes that carry water up a stem", "hairs that absorb water from soil"],
    "channels through cell walls that connect neighboring cells",
    "Plasmodesmata are tiny living connections through the cell wall. Materials and signals can pass from one cell to the next.",
)
mc(
    "plant_cells", "medium",
    "In a chloroplast, the fluid around the thylakoid membranes is the",
    ["stroma", "grana", "matrix", "cuticle"],
    "stroma",
    "The stroma is the fluid-filled space of the chloroplast. The sugar-building reactions of photosynthesis happen there. Stacks of thylakoids are grana.",
)
mc(
    "plant_cells", "medium",
    "A stack of thylakoids inside a chloroplast is called a",
    ["granum", "stoma", "pit", "nodule"],
    "granum",
    "Thylakoids are membrane sacs. A stack of them is a granum (plural grana). Chlorophyll sits in those membranes.",
)
tf(
    "plant_cells", "easy",
    "A green plant cell has mitochondria as well as chloroplasts.",
    True,
    "Chloroplasts make sugars. Mitochondria break sugars down for usable energy. A plant cell needs both.",
)
mc(
    "plant_cells", "medium",
    "Which plastid stores the colored pigments that turn many ripe fruits and flower petals orange, yellow, or red?",
    ["Chromoplast", "Amyloplast", "Nucleus", "Ribosome"],
    "Chromoplast",
    "Chromoplasts hold pigments such as carotenoids. Chloroplasts are green. Amyloplasts store starch.",
)
mc(
    "plant_cells", "medium",
    "A potato cell stores starch in colorless plastids called",
    ["amyloplasts", "chromoplasts", "stomata", "lenticels"],
    "amyloplasts",
    "Amyloplasts are plastids packed with starch grains. They are not green, so a potato tuber is not a photosynthetic organ.",
)
mc(
    "plant_cells", "hard",
    "The membrane that surrounds the central vacuole is the",
    ["tonoplast", "cuticle", "Casparian strip", "middle lamella"],
    "tonoplast",
    "The tonoplast controls what enters and leaves the vacuole. The middle lamella is the sticky layer between cell walls, not a vacuole membrane.",
)
mc(
    "plant_cells", "medium",
    "The pectin-rich layer that sticks neighboring plant cells together is the",
    ["middle lamella", "cuticle", "tonoplast", "bark"],
    "middle lamella",
    "The middle lamella lies between the primary walls of adjacent cells. Pectin in that layer acts like a glue.",
)
tf(
    "plant_cells", "medium",
    "When a plant cell builds a thick secondary wall, that wall is laid down inside the primary wall.",
    True,
    "The primary wall is made while the cell is still growing. A secondary wall, if the cell makes one, is added later on the inside.",
)
mc(
    "plant_cells", "easy",
    "The main strengthening carbohydrate in a young plant cell wall is",
    ["cellulose", "chitin", "glycogen", "keratin"],
    "cellulose",
    "Cellulose fibers give the wall strength. Chitin is typical of fungal cell walls. Glycogen is an animal storage carbohydrate.",
)
multi(
    "plant_cells", "hard",
    "Select ALL of these structures that contain their own DNA.",
    ["Nucleus", "Chloroplast", "Mitochondrion", "Central vacuole"],
    ["Nucleus", "Chloroplast", "Mitochondrion"],
    "Chloroplasts and mitochondria have small circular DNA molecules of their own, in addition to the DNA in the nucleus. The vacuole does not.",
)
free(
    "plant_cells", "easy",
    "Name the green pigment that captures light in a chloroplast.",
    "chlorophyll",
    ["chlorophyll", "chlorophyll a", "chlorophyll b"],
    "Chlorophyll absorbs light energy for photosynthesis. It is built into the thylakoid membranes.",
)
mc(
    "plant_cells", "easy",
    "Where is the cell membrane of a plant cell?",
    ["Just inside the cell wall", "Outside the cell wall", "Only inside the nucleus", "Only in root hairs"],
    "Just inside the cell wall",
    "The cell wall is the outer support. The living cell membrane is pressed against the inside of that wall when the cell is firm.",
)
tf(
    "plant_cells", "hard",
    "Chlorophyll is embedded in the thylakoid membranes, not dissolved in the central vacuole.",
    True,
    "Light is captured on the thylakoid membranes. The vacuole stores water and other materials. It is not the site of the light reactions.",
)
mc(
    "plant_cells", "medium",
    "A pit in a plant cell wall is",
    ["a thin region where transport between cells is easier", "a pore between two guard cells", "a bud on a potato", "an annual growth ring"],
    "a thin region where transport between cells is easier",
    "Pits are thin spots in the wall. Plasmodesmata often pass through pit pairs, so neighboring cells stay connected.",
)
mc(
    "plant_cells", "hard",
    "Which comparison is correct?",
    ["The cell wall is nonliving support; the cell membrane is a living boundary", "The cell wall controls every molecule that enters; the membrane is only for support", "Both the wall and the membrane are made of cellulose", "Animal cells have a cellulose wall and plant cells do not"],
    "The cell wall is nonliving support; the cell membrane is a living boundary",
    "The membrane decides much of what enters and leaves. The cellulose wall supports the cell and keeps it from bursting when it takes in water.",
)

# --- roots ---
mc(
    "roots", "easy",
    "From the tip of a root upward, the usual order of regions is",
    ["root cap, cell division, elongation, maturation", "maturation, root cap, elongation, cell division", "elongation, bark, root cap, flower", "root hair, petal, cap, bud"],
    "root cap, cell division, elongation, maturation",
    "The cap covers the tip. Just behind it, cells divide, then lengthen, then mature. Root hairs form in the mature region.",
)
mc(
    "roots", "medium",
    "A root hair is",
    ["a thin extension of one epidermal cell", "a branch root with its own xylem and phloem", "a leaf modified for climbing", "the cap that protects the tip"],
    "a thin extension of one epidermal cell",
    "Each root hair is part of a single epidermis cell. The extra surface area takes in water and minerals. A lateral root is a whole new root, not a hair.",
)
mc(
    "roots", "medium",
    "Lateral roots begin in the",
    ["pericycle", "root cap", "palisade mesophyll", "anther"],
    "pericycle",
    "The pericycle is a thin layer just inside the endodermis. New branch roots start there and push out through the cortex.",
)
mc(
    "roots", "hard",
    "The Casparian strip forces water and dissolved minerals to",
    ["cross a cell membrane before entering the vascular cylinder", "travel only through the bark", "skip the root and enter a leaf directly", "leave the plant through stomata"],
    "cross a cell membrane before entering the vascular cylinder",
    "The strip is a waxy band in the endodermis walls. Water cannot sneak between those cells, so the plant can select which minerals enter the xylem.",
)
tf(
    "roots", "easy",
    "A carrot is a taproot that stores food.",
    True,
    "A taproot has one main root. Carrots, beets, and dandelions store food in that thickened root.",
)
mc(
    "roots", "easy",
    "Grasses usually have",
    ["a fibrous root system of many similar roots", "one woody taproot and no side roots", "roots only above the soil", "no roots, only rhizoids"],
    "a fibrous root system of many similar roots",
    "Fibrous roots spread near the surface and hold soil. Many monocots, including grasses, grow this way.",
)
mc(
    "roots", "medium",
    "Prop roots of corn are",
    ["adventitious roots that grow from the stem and brace the plant", "root hairs on the taproot", "fungal threads around the root", "the root cap itself"],
    "adventitious roots that grow from the stem and brace the plant",
    "Adventitious roots arise from a stem or leaf rather than from another root. Corn prop roots help keep the stalk upright.",
)
mc(
    "roots", "hard",
    "Pneumatophores of a mangrove are roots that",
    ["stick up into the air and help the roots get oxygen", "store starch like a carrot", "make pollen", "are the same structure as root hairs"],
    "stick up into the air and help the roots get oxygen",
    "Mangrove roots often sit in waterlogged mud, where oxygen is scarce. Pneumatophores are aerial roots used for gas exchange.",
)
mc(
    "roots", "medium",
    "Mycorrhizae are",
    ["a partnership between a fungus and plant roots", "bacteria that cause leaf spots", "the zones of a root tip", "woody rings in a stem"],
    "a partnership between a fungus and plant roots",
    "The fungus extends the absorbing surface and takes up minerals. The plant shares sugars. Both partners benefit.",
)
mc(
    "roots", "medium",
    "Swellings on the roots of beans and clover often house",
    ["nitrogen-fixing bacteria", "pollen grains", "chloroplasts that replace leaves", "seed cones"],
    "nitrogen-fixing bacteria",
    "Rhizobia in those nodules turn nitrogen gas into forms the plant can use. The plant supplies the bacteria with sugars.",
)
tf(
    "roots", "medium",
    "In many dicot roots, the xylem forms a star or cross in the center, with no pith.",
    True,
    "A common dicot root has a solid core of xylem. Many monocot roots have a ring of vascular tissue around a pith.",
)
free(
    "roots", "easy",
    "What protective tissue covers the very tip of a growing root?",
    "root cap",
    ["root cap", "the root cap", "cap"],
    "The root cap protects the dividing cells as the tip pushes through soil. Cells of the cap wear away and are replaced.",
)
mc(
    "roots", "hard",
    "A sweet potato is a storage root. A white potato is",
    ["a stem tuber", "also a root, with no buds", "a fruit", "a leaf bud"],
    "a stem tuber",
    "A white potato has buds (the eyes) and forms underground from a stem. A sweet potato is a swollen root and does not have those stem buds.",
)
mc(
    "roots", "medium",
    "Rhizoids of a moss differ from true roots because rhizoids",
    ["do not have xylem and phloem", "make seeds", "are always woody", "contain annual rings"],
    "do not have xylem and phloem",
    "Rhizoids anchor a moss and may absorb some water, but they are not true roots. Mosses lack vascular tissue.",
)
data(
    "roots", "medium",
    "Which root job increased the most when root hairs were present?",
    "Two sets of young radish seedlings were grown for one week. One set had its root hairs left intact. The other had the root-hair zone kept too wet and compacted, so almost no hairs formed. Values are practice measurements.",
    ["Water uptake", "Seed production", "Flower number", "Wood thickness"],
    "Water uptake",
    bars("What was measured", "Relative amount", [("Water uptake, with hairs", 48), ("Water uptake, few hairs", 15), ("Stem height, with hairs", 12), ("Stem height, few hairs", 9)]),
    "The large gap is in water uptake. Root hairs add surface area for absorption. Stem height changed much less in this short trial.",
)
mc(
    "roots", "easy",
    "The main functions of most roots are to",
    ["anchor the plant and absorb water and minerals", "make pollen and nectar", "open and close stomata", "produce annual wood rings"],
    "anchor the plant and absorb water and minerals",
    "Roots hold the plant in place and take in water and dissolved minerals. Some roots also store food.",
)

# --- stems ---
mc(
    "stems", "easy",
    "A node on a stem is the place where",
    ["a leaf and a bud attach", "root hairs form", "pollen is made", "the root cap wears away"],
    "a leaf and a bud attach",
    "Nodes are the attachment points. The stretch of stem between two nodes is an internode.",
)
free(
    "stems", "easy",
    "What is the section of stem between two nodes called?",
    "internode",
    ["internode", "an internode", "internodes"],
    "Nodes bear leaves and buds. The internode is the length of stem between those points.",
)
mc(
    "stems", "medium",
    "An axillary bud grows",
    ["at the angle between a leaf and the stem", "only at the root tip", "inside a seed's endosperm", "on the surface of a petal"],
    "at the angle between a leaf and the stem",
    "That angle is the leaf axil. The bud there can become a branch or a flower.",
)
mc(
    "stems", "medium",
    "Apical dominance means the tip of the shoot",
    ["slows the growth of side buds", "forces the plant to make only roots", "closes every stoma", "turns the stem into a fruit"],
    "slows the growth of side buds",
    "Auxin from the shoot tip keeps many axillary buds from growing out. If the tip is removed, side branches often grow.",
)
mc(
    "stems", "medium",
    "In a young dicot stem, the vascular bundles usually form",
    ["a ring, with pith in the center", "a solid woody cylinder with no pith from the first year", "a flower", "scattered bundles with no pattern, as in corn"],
    "a ring, with pith in the center",
    "The ring of bundles leaves a pith in the middle and cortex outside. Corn, a monocot, has scattered bundles instead.",
)
mc(
    "stems", "hard",
    "Vascular cambium adds",
    ["secondary xylem toward the inside and secondary phloem toward the outside", "only bark, never wood", "root hairs along the stem", "pollen sacs"],
    "secondary xylem toward the inside and secondary phloem toward the outside",
    "Each year the cambium makes a new layer of wood inside itself. The phloem it makes is pushed outward and does not build thick rings the way wood does.",
)
mc(
    "stems", "medium",
    "Heartwood in a tree trunk is mostly",
    ["older xylem that no longer carries water", "living phloem that carries sugar", "the cork cambium", "a cluster of buds"],
    "older xylem that no longer carries water",
    "Heartwood is darker, older wood. It can support the tree, but the sapwood farther out does the water transport.",
)
mc(
    "stems", "medium",
    "A wide, lighter ring of wood usually formed in",
    ["spring, when water is plentiful and cells grow large", "winter, when the cambium is frozen solid and makes its largest cells", "the root cap", "a flower petal"],
    "spring, when water is plentiful and cells grow large",
    "Early wood has larger cells and looks lighter. Late wood is denser and darker. Together they make one annual ring in many seasonal climates.",
)
mc(
    "stems", "hard",
    "Lenticels on a woody twig are",
    ["small openings that let gases through the bark", "buds that will become flowers", "scars left only by root hairs", "the same structures as stomata on a leaf"],
    "small openings that let gases through the bark",
    "Bark is waxy and tight. Lenticels are loose spots where oxygen and carbon dioxide can still move.",
)
mc(
    "stems", "medium",
    "A white potato is a tuber, which is a modified",
    ["stem", "root", "leaf", "fruit"],
    "stem",
    "The eyes are buds at nodes, so a potato is a stem. A sweet potato, by contrast, is a storage root.",
)
mc(
    "stems", "medium",
    "Ginger that you cook with is a rhizome, which is",
    ["a horizontal underground stem", "a storage root like a carrot", "a spore case", "a seed leaf"],
    "a horizontal underground stem",
    "A rhizome has nodes and buds and grows sideways underground. Iris and ginger grow this way.",
)
mc(
    "stems", "easy",
    "A strawberry runner is a",
    ["stolon, a stem that creeps along the ground", "root hair", "petal", "sorus"],
    "stolon, a stem that creeps along the ground",
    "A stolon is a horizontal stem. New plantlets can root at its nodes, which is a form of asexual reproduction.",
)
mc(
    "stems", "hard",
    "Which matching is right?",
    ["Cactus spine: modified leaf. Honey-locust thorn: modified stem. Rose prickle: outgrowth of the surface", "All three are modified roots", "All three are fruits", "A rose prickle contains xylem and is a whole branch"],
    "Cactus spine: modified leaf. Honey-locust thorn: modified stem. Rose prickle: outgrowth of the surface",
    "Spines, thorns, and prickles all look sharp, but they come from different organs. A prickle peels off with the bark and is not a stem.",
)
tf(
    "stems", "medium",
    "An onion bulb is mostly thick food-storage leaves on a very short stem.",
    True,
    "The papery and fleshy layers of an onion are leaves. The stem is the small plate at the base where roots attach.",
)
mc(
    "stems", "hard",
    "Cork cambium produces",
    ["the outer protective bark of a woody stem", "the wood in the center of the trunk", "pollen", "root hairs"],
    "the outer protective bark of a woody stem",
    "Cork cambium is a lateral meristem near the outside of the stem. The cork cells it makes replace the epidermis as the twig thickens.",
)
data(
    "stems", "medium",
    "In which year did this tree add the most wood?",
    "The bars are the width of each annual ring in a practice diagram of one trunk. A wider ring means more wood was added that year.",
    ["Year 3", "Year 1", "Year 5", "The rings are all the same width"],
    "Year 3",
    bars("Year", "Ring width (mm)", [("1", 2), ("2", 3), ("3", 8), ("4", 4), ("5", 3)]),
    "Year 3 has the widest ring. Favorable water and light often make a wider ring. A narrow ring can mean a dry or stressful year.",
)

# --- leaves ---
mc(
    "leaves", "easy",
    "The flat green part of a leaf is the blade. The stalk that holds it out from the stem is the",
    ["petiole", "internode", "radicle", "sorus"],
    "petiole",
    "The petiole attaches the blade to the stem. A leaf with no petiole is called sessile.",
)
mc(
    "leaves", "medium",
    "A compound leaf is told apart from a simple leaf because",
    ["the whole leaf has one axillary bud, while each leaflet does not", "every leaflet grows a flower", "compound leaves never have veins", "simple leaves have no blade"],
    "the whole leaf has one axillary bud, while each leaflet does not",
    "Leaflets of a compound leaf do not have buds in their axils. The bud sits at the base of the whole leaf.",
)
mc(
    "leaves", "medium",
    "Leaflets that line up along a central stalk, like a feather, make a",
    ["pinnately compound leaf", "palmately compound leaf", "bulb", "cone"],
    "pinnately compound leaf",
    "Pinnate leaflets attach along a rachis. Palmate leaflets spread from one point, like fingers from a palm.",
)
mc(
    "leaves", "easy",
    "Many monocots, such as grass, have leaf veins that are",
    ["parallel", "netted, with one strong midrib and a branching mesh", "absent", "arranged in annual rings"],
    "parallel",
    "Parallel veins run the length of many monocot leaves. Most dicot leaves have a branching, netlike pattern. There are exceptions.",
)
mc(
    "leaves", "easy",
    "The waxy layer on the outside of a leaf epidermis is the",
    ["cuticle", "phloem", "endosperm", "pith"],
    "cuticle",
    "The cuticle slows water loss. It is not a tissue. It is a coating made by the epidermis.",
)
mc(
    "leaves", "medium",
    "Most photosynthesis in a typical leaf happens in the",
    ["palisade mesophyll", "lower epidermis, which has no chloroplasts in many leaves", "root cap", "cork"],
    "palisade mesophyll",
    "Palisade cells stand under the upper epidermis and hold many chloroplasts. Spongy mesophyll below them has more air space.",
)
tf(
    "leaves", "medium",
    "Guard cells are the pair of cells that open and close a stoma.",
    True,
    "When guard cells take in water and bend, the pore opens. When they lose water, the pore closes.",
)
mc(
    "leaves", "medium",
    "Spongy mesophyll is specialized for",
    ["air spaces that let gases move inside the leaf", "carrying water from the roots by itself, with no veins", "making pollen", "protecting the root tip"],
    "air spaces that let gases move inside the leaf",
    "The loose cells leave gaps. Carbon dioxide can diffuse from the stomata to the palisade cells through those spaces.",
)
mc(
    "leaves", "hard",
    "A water-lily leaf floating on a pond often has most of its stomata",
    ["on the upper surface", "only on the roots", "inside the wood", "on the lower surface, which is underwater"],
    "on the upper surface",
    "The lower surface rests on the water, so gases are exchanged through stomata on the top. A typical land leaf has more stomata underneath.",
)
mc(
    "leaves", "hard",
    "Which set is a common adaptation of a plant in a dry habitat?",
    ["Thick cuticle, small leaves, and stomata in pits", "Thin cuticle, huge leaves, and stomata that never close", "No roots and no cuticle", "Flowers that grow underground only"],
    "Thick cuticle, small leaves, and stomata in pits",
    "Those traits reduce water loss. Sunken stomata sit in pockets of still, humid air.",
)
mc(
    "leaves", "medium",
    "The cactus pads that look like leaves and do photosynthesis are usually",
    ["stems; the spines are the leaves", "roots; the spines are fruits", "petals", "seeds"],
    "stems; the spines are the leaves",
    "A cactus stem is green and stores water. Its spines are modified leaves and also shade the stem and discourage animals.",
)
free(
    "leaves", "medium",
    "What is the loss of water vapor from leaves called?",
    "transpiration",
    ["transpiration", "transpire"],
    "Water evaporates from mesophyll cells and diffuses out through stomata. That loss is transpiration.",
)
mc(
    "leaves", "medium",
    "A leaf falls in autumn after cells break down in the",
    ["abscission zone at the base of the petiole", "root cap", "anther", "endosperm"],
    "abscission zone at the base of the petiole",
    "The abscission zone is a layer of weak cells. When it separates, the leaf drops and a scar remains on the twig.",
)
tf(
    "leaves", "hard",
    "In many dicot leaves, guard cells have chloroplasts, but the surrounding epidermal cells do not.",
    True,
    "Those chloroplasts help guard cells change shape. Ordinary epidermal cells of the leaf surface are often clear.",
)
data(
    "leaves", "medium",
    "At which light level does adding still more light stop raising the photosynthesis rate?",
    "The line is a practice curve for one leaf. Photosynthesis is in relative units. It levels off when some other factor, such as carbon dioxide, limits the leaf.",
    ["From 800 to 1000", "From 0 to 200", "From 200 to 400", "It never levels off"],
    "From 800 to 1000",
    line("Light (relative)", "Photosynthesis (relative)", "Rate", [("0", 0), ("200", 6), ("400", 11), ("600", 15), ("800", 17), ("1000", 17)]),
    "The rate rises and then stays at 17. Past that point this leaf is light-saturated. More light does not help until another factor changes.",
)
mc(
    "leaves", "easy",
    "Veins in a leaf contain",
    ["xylem and phloem", "only cork", "pollen sacs", "root caps"],
    "xylem and phloem",
    "Xylem brings water in. Phloem carries sugars out. The vein also supports the blade.",
)
