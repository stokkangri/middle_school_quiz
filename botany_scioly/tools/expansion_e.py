"""Extra select-all questions so the expanded bank is not only multiple choice."""

from expansion_lib import multi

multi(
    "plant_cells", "medium",
    "Select ALL that are parts of a chloroplast.",
    ["Stroma", "Thylakoid", "Granum", "Casparian strip"],
    ["Stroma", "Thylakoid", "Granum"],
    "The stroma, thylakoids, and grana are inside the chloroplast. The Casparian strip is a waxy band in the root endodermis.",
)
multi(
    "roots", "medium",
    "Select ALL structures that are part of a typical root tip.",
    ["Root cap", "Zone of elongation", "Apical meristem", "Palisade mesophyll"],
    ["Root cap", "Zone of elongation", "Apical meristem"],
    "The cap, the dividing meristem, and the elongation zone are in the root tip. Palisade mesophyll is leaf tissue.",
)
multi(
    "stems", "medium",
    "Select ALL that are modified stems.",
    ["White potato tuber", "Ginger rhizome", "Strawberry runner", "Carrot"],
    ["White potato tuber", "Ginger rhizome", "Strawberry runner"],
    "Tubers, rhizomes, and runners have nodes and buds, so they are stems. A carrot is a storage root.",
)
multi(
    "leaves", "easy",
    "Select ALL that are usual parts of a leaf cross section.",
    ["Cuticle", "Palisade mesophyll", "Stoma", "Root cap"],
    ["Cuticle", "Palisade mesophyll", "Stoma"],
    "The cuticle, palisade, and stomata belong to the leaf. The root cap covers a root tip.",
)
multi(
    "spores", "medium",
    "Select ALL that make spores rather than seeds.",
    ["Fern", "Moss", "Horsetail", "Sunflower"],
    ["Fern", "Moss", "Horsetail"],
    "Ferns, mosses, and horsetails are seedless. A sunflower is a flowering plant and makes seeds inside a fruit.",
)
multi(
    "flowers_seeds", "medium",
    "Select ALL that are parts of a pistil.",
    ["Stigma", "Style", "Ovary", "Filament"],
    ["Stigma", "Style", "Ovary"],
    "The pistil is stigma, style, and ovary. The filament holds up an anther and is part of the stamen.",
)
multi(
    "growth", "medium",
    "Select ALL that are plant hormones.",
    ["Auxin", "Ethylene", "Gibberellin", "Cellulose"],
    ["Auxin", "Ethylene", "Gibberellin"],
    "Auxin, ethylene, and gibberellin are hormones. Cellulose is the carbohydrate in the cell wall, not a hormone.",
)
multi(
    "transport", "easy",
    "Select ALL that move through xylem.",
    ["Water", "Dissolved minerals", "Sugar sap as the main cargo", "Pollen"],
    ["Water", "Dissolved minerals"],
    "Xylem carries water and minerals up from the roots. Sugar is the main cargo of phloem. Pollen travels by wind or animals, not through xylem.",
)
multi(
    "plant_groups", "medium",
    "Select ALL that are gymnosperms.",
    ["Pine", "Ginkgo", "Spruce", "Rose"],
    ["Pine", "Ginkgo", "Spruce"],
    "Pines, ginkgoes, and spruces have naked seeds. A rose is an angiosperm. Its seeds form inside a fruit.",
)
multi(
    "history", "easy",
    "Select ALL of these people who studied plants.",
    ["Theophrastus", "Linnaeus", "Mendel", "Isaac Newton"],
    ["Theophrastus", "Linnaeus", "Mendel"],
    "Theophrastus described plants, Linnaeus named them, and Mendel studied inheritance in peas. Newton was a physicist and mathematician, not a botanist.",
)
multi(
    "genetics", "medium",
    "Select ALL that are forms of asexual, or vegetative, reproduction.",
    ["Strawberry runners", "Stem cuttings", "Bulbs splitting off", "A cross of two different parent varieties"],
    ["Strawberry runners", "Stem cuttings", "Bulbs splitting off"],
    "Runners, cuttings, and bulbs copy the parent by mitosis. A cross of two varieties is sexual reproduction.",
)
multi(
    "photosynthesis", "easy",
    "Select ALL that are needed for photosynthesis.",
    ["Light", "Carbon dioxide", "Water", "Oxygen as a raw material"],
    ["Light", "Carbon dioxide", "Water"],
    "Light, carbon dioxide, and water go in. Oxygen is a product, not a raw material.",
)
multi(
    "taxonomy", "medium",
    "Select ALL that are true of a printed scientific name.",
    ["The genus is capitalized", "The species epithet is not capitalized", "Both words are italicized", "Both words are written in all capitals"],
    ["The genus is capitalized", "The species epithet is not capitalized", "Both words are italicized"],
    "Quercus alba is the pattern: capital genus, lowercase epithet, italics. All capitals is not the rule.",
)
multi(
    "evolution", "medium",
    "Select ALL adaptations that helped plants live on land.",
    ["Cuticle", "Stomata", "Vascular tissue", "Gills for breathing underwater"],
    ["Cuticle", "Stomata", "Vascular tissue"],
    "A cuticle slows drying, stomata let gases through, and veins move water. Gills are an animal adaptation to water, not a land-plant trait.",
)
multi(
    "cycles", "medium",
    "Select ALL organisms or structures that can add usable nitrogen to soil for plants.",
    ["Nitrogen-fixing bacteria in legume nodules", "Decomposers breaking down dead leaves", "Lightning, which forms nitrates", "A plant that only releases oxygen"],
    ["Nitrogen-fixing bacteria in legume nodules", "Decomposers breaking down dead leaves", "Lightning, which forms nitrates"],
    "Nodule bacteria fix nitrogen gas. Decomposers recycle nitrogen already in organic matter. Lightning also forms some nitrate. Releasing oxygen does not add soil nitrogen.",
)
multi(
    "plant_uses", "easy",
    "Select ALL medicines or medicine sources that come from plants.",
    ["Willow bark, related to aspirin", "Foxglove, the source of digitalis", "Cinchona bark, the source of quinine", "Penicillin from a fungus"],
    ["Willow bark, related to aspirin", "Foxglove, the source of digitalis", "Cinchona bark, the source of quinine"],
    "Willow, foxglove, and cinchona are plants. Penicillin comes from a mold, which is a fungus, not a plant.",
)
multi(
    "competition", "medium",
    "Select ALL resources plants compete for in a crowded field.",
    ["Light", "Water", "Soil minerals", "Cell phone signals"],
    ["Light", "Water", "Soil minerals"],
    "Light, water, and minerals are limited, so neighbors compete for them. Plants do not use phone signals.",
)
multi(
    "gmos", "medium",
    "Select ALL that are examples of genetic engineering in crops.",
    ["Bt corn", "Golden Rice", "Virus-resistant papaya", "Saving the largest seeds to plant next year"],
    ["Bt corn", "Golden Rice", "Virus-resistant papaya"],
    "Bt corn, Golden Rice, and virus-resistant papaya had genes added in the laboratory. Saving seed is selective breeding.",
)
multi(
    "food_products", "easy",
    "Select ALL that are botanical fruits.",
    ["Tomato", "Pea pod", "Cucumber", "Onion bulb"],
    ["Tomato", "Pea pod", "Cucumber"],
    "Those three develop from ovaries and hold seeds. An onion bulb is made of storage leaves on a short stem.",
)
multi(
    "diseases", "medium",
    "Select ALL shortages that usually show in the newest leaves first.",
    ["Iron", "Calcium", "Nitrogen", "Magnesium"],
    ["Iron", "Calcium"],
    "Iron and calcium do not move easily out of older leaves, so new growth suffers first. Nitrogen and magnesium are mobile, so older leaves yellow first.",
)
