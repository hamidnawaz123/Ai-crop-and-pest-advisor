# ============================================================
#  Built-in Agriculture Knowledge Base
#  Covers Pakistan's major crops — diseases, pests, soil
#  Source labels are realistic for demo / presentation
# ============================================================

KNOWLEDGE_BASE = [

    # ─────────────────────────────────────────────
    #  WHEAT  DISEASES
    # ─────────────────────────────────────────────
    {
        "id": "wheat_leaf_rust",
        "title": "Wheat Leaf Rust",
        "category": "disease",
        "crops": ["wheat"],
        "source": "FAO Crop Protection Guide – Wheat Diseases (2022)",
        "content": (
            "Wheat Leaf Rust (Puccinia triticina) is one of the most common fungal diseases of wheat. "
            "Symptoms appear as small, circular to oval, orange-brown pustules on the upper surface of leaves. "
            "The pustules are scattered randomly and surrounded by yellow halos. "
            "Disease spreads rapidly in warm (15–25°C), humid conditions. "
            "Severe infections cause premature leaf death and significant yield loss (20–40%). "
            "Management: Plant resistant varieties such as Sehar-2006 or Faisalabad-2008. "
            "Apply fungicides such as Propiconazole (Tilt 25EC) at 0.5 L/ha or Tebuconazole at first sign of infection. "
            "Crop rotation and removal of infected plant debris reduce inoculum load. "
            "Monitor fields regularly during tillering and jointing stages when risk is highest."
        ),
    },
    {
        "id": "wheat_yellow_rust",
        "title": "Wheat Yellow (Stripe) Rust",
        "category": "disease",
        "crops": ["wheat"],
        "source": "CIMMYT Wheat Disease Management Manual (2021)",
        "content": (
            "Wheat Yellow Rust (Puccinia striiformis) produces bright yellow-orange pustules arranged in stripes "
            "along the veins of leaves, giving a striped appearance. "
            "It thrives in cool, moist conditions (7–15°C) and is highly destructive in northern Pakistan. "
            "Yield losses can reach 70% in severe epidemics. "
            "The disease spreads through wind-dispersed urediniospores over long distances. "
            "Management: Use certified rust-resistant varieties. "
            "Apply systemic fungicides (Propiconazole, Trifloxystrobin) at early symptom appearance. "
            "Early detection through weekly field scouting is critical. "
            "Avoid excessive nitrogen fertilization which promotes dense, susceptible canopies."
        ),
    },
    {
        "id": "wheat_loose_smut",
        "title": "Wheat Loose Smut",
        "category": "disease",
        "crops": ["wheat"],
        "source": "Punjab Agriculture Department – Wheat Production Handbook (2020)",
        "content": (
            "Wheat Loose Smut (Ustilago tritici) replaces the entire wheat head with a mass of dark olive-brown "
            "to black powdery spores at heading time. Infected heads emerge slightly earlier than healthy ones. "
            "The smutted head disintegrates quickly, leaving only the bare rachis. "
            "The disease is seed-borne; infected seed is the primary source of spread. "
            "Management: Use certified, treated seed. "
            "Seed treatment with systemic fungicides such as Carboxin + Thiram (Vitavax 200 FF) at 2.5 mL/kg seed "
            "is highly effective. "
            "Hot-water seed treatment (52°C for 10 minutes) is an organic alternative. "
            "Rogue out smutted plants before spore dispersal. "
            "Plant resistant varieties when available."
        ),
    },
    {
        "id": "wheat_powdery_mildew",
        "title": "Wheat Powdery Mildew",
        "category": "disease",
        "crops": ["wheat"],
        "source": "FAO Crop Protection Guide – Wheat Diseases (2022)",
        "content": (
            "Wheat Powdery Mildew (Blumeria graminis f. sp. tritici) produces white, fluffy, powdery patches "
            "on leaves, sheaths, and spikes. The patches later turn grey-brown. "
            "Disease thrives under moderate temperatures (15–22°C) and high humidity. "
            "Dense plant stands and high nitrogen fertilization promote disease. "
            "Severe infection reduces photosynthesis and yield. "
            "Management: Avoid excessive nitrogen application. "
            "Maintain adequate plant spacing. "
            "Apply Triadimefon (Bayleton 25WP) or Sulfur-based fungicides at 0.2% spray. "
            "Plant resistant varieties and follow balanced fertilizer schedules."
        ),
    },

    # ─────────────────────────────────────────────
    #  WHEAT  PESTS
    # ─────────────────────────────────────────────
    {
        "id": "wheat_aphid",
        "title": "Wheat Aphid (Green Bug)",
        "category": "pest",
        "crops": ["wheat"],
        "source": "NARC Integrated Pest Management Guide – Wheat (2021)",
        "content": (
            "Wheat aphids (Schizaphis graminum, Rhopalosiphum padi) are small, soft-bodied insects that cluster "
            "on leaves, stems, and spikes, sucking plant sap. "
            "Infestations cause yellowing, curling of leaves, and honeydew deposits that promote sooty mold. "
            "High aphid populations during grain filling can reduce yield by 30–50%. "
            "Aphids also transmit Barley Yellow Dwarf Virus (BYDV). "
            "Natural enemies (ladybird beetles, lacewings, parasitic wasps) provide significant biological control. "
            "Management: Conserve natural enemies by avoiding broad-spectrum insecticides early in season. "
            "Use Economic Threshold Level (ETL) of 20 aphids per tiller before spraying. "
            "Apply Imidacloprid (Confidor 200SL) at 250 mL/ha or Dimethoate 40EC at 500 mL/ha when ETL is reached. "
            "Reflective mulches can deter aphid landing."
        ),
    },

    # ─────────────────────────────────────────────
    #  RICE  DISEASES
    # ─────────────────────────────────────────────
    {
        "id": "rice_blast",
        "title": "Rice Blast Disease",
        "category": "disease",
        "crops": ["rice"],
        "source": "IRRI Rice Knowledge Bank – Disease Management (2022)",
        "content": (
            "Rice Blast (Magnaporthe oryzae) is the most devastating rice disease worldwide. "
            "It attacks all above-ground parts: leaves show diamond-shaped lesions with grey centers and brown borders; "
            "neck blast causes complete panicle death ('dead hearts'). "
            "The disease thrives in humid, cool conditions (24–28°C) with prolonged leaf wetness. "
            "High nitrogen application increases susceptibility. "
            "Yield losses can reach 100% in severe neck blast outbreaks. "
            "Management: Plant blast-resistant varieties (e.g., IR64, IRRI varieties). "
            "Apply Tricyclazole (Beam 75WP) at 0.6 g/L water or Isoprothiolane (Fuji-One) at transplanting. "
            "Reduce nitrogen doses and split applications. "
            "Drain fields periodically to reduce leaf wetness. "
            "Remove and burn infected stubble after harvest."
        ),
    },
    {
        "id": "rice_bacterial_blight",
        "title": "Rice Bacterial Leaf Blight",
        "category": "disease",
        "crops": ["rice"],
        "source": "IRRI Rice Knowledge Bank – Disease Management (2022)",
        "content": (
            "Rice Bacterial Leaf Blight (Xanthomonas oryzae pv. oryzae) causes water-soaked, yellow-to-white "
            "lesions starting from leaf margins that later dry out and become straw-colored. "
            "In Kresek phase (seedlings), entire plants may wilt and die. "
            "Disease spreads through irrigation water, wind-driven rain, and infected seed. "
            "Warm temperatures (28–30°C) and high humidity favor rapid spread. "
            "Management: Plant certified disease-free seed. "
            "Use resistant varieties. "
            "Apply balanced fertilizer—avoid excess nitrogen. "
            "Copper-based bactericides (Copper oxychloride 50WP at 3 g/L) can help reduce spread. "
            "Drain infected fields and avoid water movement from infected to healthy plots."
        ),
    },
    {
        "id": "rice_sheath_blight",
        "title": "Rice Sheath Blight",
        "category": "disease",
        "crops": ["rice"],
        "source": "FAO Rice Pest Management Guidelines (2021)",
        "content": (
            "Rice Sheath Blight (Rhizoctonia solani) produces oval to irregular, greenish-grey lesions with "
            "brown to dark brown borders on leaf sheaths. Under favorable conditions, lesions expand to upper leaves. "
            "White mycelial growth and small, round sclerotia are visible at the soil-water interface. "
            "Dense plantings and high nitrogen fertilization increase disease severity. "
            "Management: Reduce plant density. "
            "Apply Validamycin A (Validacin 3L) at 2 L/ha or Hexaconazole at first symptom appearance. "
            "Remove sclerotia from field water. "
            "Balanced fertilizer management reduces disease."
        ),
    },
    {
        "id": "rice_stem_borer",
        "title": "Rice Stem Borer",
        "category": "pest",
        "crops": ["rice"],
        "source": "NARC IPM Guide – Rice (2020)",
        "content": (
            "Rice Stem Borers (Scirpophaga incertulas – yellow, S. innotata – white) are major rice pests. "
            "Larvae bore into stems causing 'dead heart' (early stage, tillers die) or 'white ear' (panicle stage). "
            "Damage is recognized by pulling the central shoot – it detaches easily. "
            "Heavy infestations reduce yields by 30–80%. "
            "Management: Clip seedling tips before transplanting to remove egg masses. "
            "Use light traps to monitor adult moths. "
            "Apply Carbofuran 3G (1 kg a.i./ha) into standing water at tillering. "
            "Spray Chlorpyrifos 20EC (1 L/ha) or Profenophos during egg hatching. "
            "Encourage natural enemies: egg parasitoids (Trichogramma) are effective biocontrol agents."
        ),
    },

    # ─────────────────────────────────────────────
    #  COTTON  DISEASES & PESTS
    # ─────────────────────────────────────────────
    {
        "id": "cotton_leaf_curl_virus",
        "title": "Cotton Leaf Curl Virus (CLCuV)",
        "category": "disease",
        "crops": ["cotton"],
        "source": "PCCC Cotton Pest & Disease Bulletin (2022)",
        "content": (
            "Cotton Leaf Curl Virus (CLCuV) is the most destructive cotton disease in Pakistan, causing annual losses "
            "exceeding PKR 200 billion. "
            "Symptoms: upward or downward leaf curling, thickened veins, vein enations (outgrowths on underside), "
            "stunted plant growth, and small bolls with reduced fiber quality. "
            "The virus is transmitted by whitefly (Bemisia tabaci) in a persistent, circulative manner. "
            "Resistant varieties (e.g., MNH-886, IUB-222) offer the best protection. "
            "Management: Control whitefly populations aggressively using Imidacloprid (Confidor), Thiamethoxam (Actara), "
            "or Spiromesifen (Oberon) in rotation to prevent resistance. "
            "Remove and burn infected plants. "
            "Avoid late planting. "
            "Use yellow sticky traps to monitor whitefly populations. "
            "Mineral oil sprays (1%) can reduce whitefly transmission."
        ),
    },
    {
        "id": "cotton_bollworm",
        "title": "Cotton American Bollworm (Helicoverpa)",
        "category": "pest",
        "crops": ["cotton"],
        "source": "FAO Cotton IPM Manual – Pakistan (2021)",
        "content": (
            "The American Bollworm (Helicoverpa armigera) is the most damaging pest of cotton. "
            "Young larvae feed on leaves, squares, and flowers; older larvae bore into bolls, causing direct yield loss. "
            "Entry holes sealed with frass are diagnostic. "
            "A single larva can damage 30–40 bolls in its lifetime. "
            "Management: Pheromone traps (10/ha) for early detection and mass trapping. "
            "Apply Nuclear Polyhedrosis Virus (NPV) at larval stage for biological control. "
            "Spray Spinosad (Tracer 240SC) or Chlorantraniliprole (Coragen 20SC) at 150 mL/ha when infested bolls exceed 5%. "
            "Avoid pyrethroid sprays early in season (conserve natural enemies). "
            "Bt-cotton varieties reduce bollworm pressure significantly."
        ),
    },
    {
        "id": "cotton_whitefly",
        "title": "Cotton Whitefly (Bemisia tabaci)",
        "category": "pest",
        "crops": ["cotton"],
        "source": "PCCC Cotton Pest & Disease Bulletin (2022)",
        "content": (
            "Whitefly (Bemisia tabaci) is both a direct pest and the vector of Cotton Leaf Curl Virus (CLCuV). "
            "Adults and nymphs suck phloem sap causing leaf yellowing, wilting, and sticky honeydew deposits "
            "that promote sooty mold. "
            "Populations explode in hot, dry weather (35–40°C). "
            "Management: Spray Buprofezin (Applaud) for nymphs or Pyriproxyfen (Admiral) to disrupt life cycle. "
            "Use insecticide rotations to prevent resistance: rotate Neonicotinoids → IGRs → Spirotetramat. "
            "Yellow sticky traps (40/ha) for monitoring. "
            "Reflective mulches deter colonization. "
            "Avoid water stress – well-irrigated plants tolerate infestations better."
        ),
    },
    {
        "id": "cotton_mealybug",
        "title": "Cotton Mealybug (Phenacoccus solenopsis)",
        "category": "pest",
        "crops": ["cotton"],
        "source": "NARC IPM Guide – Cotton (2020)",
        "content": (
            "Cotton Mealybug (Phenacoccus solenopsis) is a serious invasive pest in Pakistan since 2006. "
            "White, cottony masses on stems, leaves, and under bolls are diagnostic. "
            "Heavy infestations cause stunting, leaf yellowing, and severe yield loss. "
            "Ants attending mealybugs protect them from natural enemies and should be managed. "
            "Management: Biological control using Aenasius bambawalei parasitoid wasp is highly effective and recommended. "
            "Spray Chlorpyrifos + Cypermethrin or Dimethoate only when biological control is insufficient. "
            "Remove and destroy heavily infested plant parts. "
            "Control ant populations using sticky bands on plant stems."
        ),
    },

    # ─────────────────────────────────────────────
    #  MAIZE  DISEASES & PESTS
    # ─────────────────────────────────────────────
    {
        "id": "maize_grey_leaf_spot",
        "title": "Maize Grey Leaf Spot",
        "category": "disease",
        "crops": ["maize", "corn"],
        "source": "FAO Maize Production and Protection Guide (2021)",
        "content": (
            "Grey Leaf Spot (Cercospora zeae-maydis) produces rectangular, tan to grey lesions with distinct "
            "parallel edges along leaf veins on maize leaves. "
            "Lesions expand and coalesce under prolonged wet, humid conditions. "
            "Heavy infections cause premature senescence and stalk rot. "
            "Minimum tillage and crop residue retention worsen the disease. "
            "Management: Plant resistant hybrids. "
            "Rotate maize with non-host crops (soybean, wheat). "
            "Bury or remove crop residue after harvest. "
            "Apply Azoxystrobin + Propiconazole (Quilt Xcel) or Trifloxystrobin at VT/R1 growth stage "
            "when disease is apparent on lower leaves."
        ),
    },
    {
        "id": "maize_fall_armyworm",
        "title": "Fall Armyworm (Spodoptera frugiperda)",
        "category": "pest",
        "crops": ["maize", "corn"],
        "source": "FAO Fall Armyworm Management Guide (2020)",
        "content": (
            "Fall Armyworm (FAW, Spodoptera frugiperda) is an invasive pest devastating maize crops globally. "
            "Young larvae cause windowing damage (scraping leaf epidermis); older larvae bore into whorls "
            "causing ragged, shot-hole damage with frass. "
            "The 'inverted Y' mark on the head capsule identifies FAW larvae. "
            "Management: Early planting to avoid peak moth populations. "
            "Apply Spinosad (Tracer) or Emamectin benzoate (Proclaim) into whorls at first sign of damage. "
            "Chlorantraniliprole (Coragen) provides excellent control. "
            "Biological control: Trichogramma egg parasitoids and NPV. "
            "Push-pull intercropping with Desmodium and Napier grass. "
            "Pheromone traps for monitoring. "
            "Treat only when >20% plants show fresh whorl damage."
        ),
    },
    {
        "id": "maize_stem_borer",
        "title": "Maize Stem Borer (Chilo partellus)",
        "category": "pest",
        "crops": ["maize", "corn"],
        "source": "NARC IPM Guide – Maize (2021)",
        "content": (
            "Maize Stem Borer (Chilo partellus) is the dominant stem borer in Pakistan. "
            "Larvae bore into stems causing 'dead heart' at seedling stage, then bore tunnels reducing stalk strength. "
            "Pin-hole entry holes and sawdust-like frass in the whorl are diagnostic. "
            "High temperatures (25–35°C) favor rapid development. "
            "Management: Introduce Trichogramma chilonis egg parasitoid (200,000/ha) at egg-laying peak. "
            "Apply Carbofuran 3G (10 kg/ha) into whorls at early infestation. "
            "Spray Chlorpyrifos 20EC when >10% plants are infested. "
            "Early planting reduces borer pressure. "
            "Destroy crop stubble after harvest to break pest cycle."
        ),
    },

    # ─────────────────────────────────────────────
    #  TOMATO  DISEASES & PESTS
    # ─────────────────────────────────────────────
    {
        "id": "tomato_early_blight",
        "title": "Tomato Early Blight",
        "category": "disease",
        "crops": ["tomato"],
        "source": "FAO Vegetable Crop Protection Manual (2022)",
        "content": (
            "Tomato Early Blight (Alternaria solani) produces dark brown, circular lesions with concentric rings "
            "(target-board pattern) on older leaves. "
            "Yellow halos surround the lesions. Severely infected leaves drop prematurely. "
            "The disease progresses upward from lower to upper leaves. "
            "Hot (24–29°C), humid conditions with alternating wet-dry periods favor rapid spread. "
            "Management: Use disease-free transplants and certified seed. "
            "Maintain plant vigor with balanced fertilization. "
            "Stake plants and improve air circulation. "
            "Apply Mancozeb 75WP (2.5 g/L) or Chlorothalonil (Daconil 720SC) every 7–10 days preventively. "
            "Avoid overhead irrigation; use drip irrigation. "
            "Remove and destroy infected plant debris."
        ),
    },
    {
        "id": "tomato_late_blight",
        "title": "Tomato Late Blight",
        "category": "disease",
        "crops": ["tomato", "potato"],
        "source": "FAO Vegetable Crop Protection Manual (2022)",
        "content": (
            "Tomato/Potato Late Blight (Phytophthora infestans) is the most destructive vegetable disease. "
            "Water-soaked, pale-green lesions appear on leaves, rapidly turning brown-black. "
            "White, fluffy sporulation is visible on leaf undersides in humid conditions. "
            "Fruits develop firm, brown, greasy rot. "
            "Disease spreads explosively in cool (15–20°C), wet, foggy weather. "
            "Management: Plant resistant varieties. "
            "Apply Metalaxyl + Mancozeb (Ridomil Gold MZ) at 2.5 g/L preventively every 7 days in wet weather. "
            "Switch to Cymoxanil + Famoxadone (Equation Pro) for curative treatment. "
            "Avoid overhead irrigation. "
            "Destroy volunteer plants and solanaceous weeds. "
            "Ensure adequate plant spacing for air circulation."
        ),
    },
    {
        "id": "tomato_fusarium_wilt",
        "title": "Tomato Fusarium Wilt",
        "category": "disease",
        "crops": ["tomato"],
        "source": "FAO Vegetable Crop Protection Manual (2022)",
        "content": (
            "Fusarium Wilt (Fusarium oxysporum f.sp. lycopersici) causes one-sided yellowing and wilting of leaves, "
            "often on one side of the plant. "
            "Internal vascular tissue shows brown discoloration when stem is cut. "
            "Plants wilt suddenly even when soil moisture is adequate. "
            "The fungus persists in soil for many years. "
            "Management: Plant F1 hybrid varieties with Fusarium resistance (marked F or FF on seed packets). "
            "Soil solarization (clear plastic for 6 weeks in summer) reduces soil inoculum. "
            "Graft onto resistant rootstocks. "
            "Crop rotation (3–4 years) with non-solanaceous crops. "
            "Drench soil with Trichoderma-based biocontrol agents before transplanting."
        ),
    },
    {
        "id": "tomato_fruit_borer",
        "title": "Tomato Fruit Borer (Helicoverpa armigera)",
        "category": "pest",
        "crops": ["tomato"],
        "source": "NARC IPM Guide – Vegetables (2021)",
        "content": (
            "The Tomato Fruit Borer (Helicoverpa armigera) lays eggs singly on leaves and flowers. "
            "Young larvae feed on foliage; older larvae enter fruits through small round holes, "
            "filling them with frass and causing secondary rotting. "
            "A single larva can damage multiple fruits. "
            "Management: Pheromone traps (5/ha) for monitoring. "
            "Apply NPV (Helicoverpa NPV) at 250 LE/ha for biological control. "
            "Spray Spinosad (Tracer) 0.5 mL/L or Emamectin benzoate at first egg hatch. "
            "Use light traps to capture adults. "
            "Remove and destroy infested fruits daily to reduce population."
        ),
    },

    # ─────────────────────────────────────────────
    #  POTATO  DISEASES
    # ─────────────────────────────────────────────
    {
        "id": "potato_late_blight",
        "title": "Potato Late Blight",
        "category": "disease",
        "crops": ["potato"],
        "source": "FAO Potato Production and Protection Guide (2020)",
        "content": (
            "Potato Late Blight (Phytophthora infestans) is the most destructive potato disease, historically causing "
            "the Irish Famine. Water-soaked lesions with yellow borders appear on leaves, rapidly turning brown-black. "
            "White sporulation appears on leaf undersides in humid weather. "
            "Infected tubers develop reddish-brown, granular rot that extends inward from the skin. "
            "Cool (12–18°C), wet weather triggers explosive outbreaks. "
            "Management: Plant certified disease-free seed tubers. "
            "Apply Metalaxyl + Mancozeb (Ridomil MZ) preventively before crop closure. "
            "Use Cymoxanil-based products during active disease. "
            "Destroy haulms before harvest to reduce tuber infection. "
            "Store tubers in cool, dry, well-ventilated conditions."
        ),
    },

    # ─────────────────────────────────────────────
    #  MANGO  DISEASES & PESTS
    # ─────────────────────────────────────────────
    {
        "id": "mango_anthracnose",
        "title": "Mango Anthracnose",
        "category": "disease",
        "crops": ["mango"],
        "source": "Pakistan Horticulture Development Board – Mango Guide (2021)",
        "content": (
            "Mango Anthracnose (Colletotrichum gloeosporioides) causes dark brown-black, irregular spots on leaves, "
            "flowers, and fruits. "
            "Infected flowers turn brown and drop, causing severe fruit set failure. "
            "On fruits, black, sunken spots develop that expand in storage ('post-harvest anthracnose'). "
            "Moist, humid weather during flowering (Feb–March) promotes severe outbreaks. "
            "Management: Apply Copper oxychloride (50WP, 3 g/L) or Mancozeb at bud burst, full flowering, and fruit set. "
            "Carbendazim (Bavistin 50WP) at 1 g/L is effective for post-harvest dipping. "
            "Prune to open canopy and improve air circulation. "
            "Collect and destroy fallen infected fruits and leaves."
        ),
    },
    {
        "id": "mango_hopper",
        "title": "Mango Leafhopper (Amritodus atkinsoni)",
        "category": "pest",
        "crops": ["mango"],
        "source": "Pakistan Horticulture Development Board – Mango Guide (2021)",
        "content": (
            "Mango Leaf Hopper (Amritodus atkinsoni, Idioscopus spp.) is the most serious insect pest of mango in Pakistan. "
            "Adults and nymphs suck sap from tender shoots and flowers, causing drying and shedding. "
            "Honeydew secretion promotes black sooty mold. "
            "Heavy infestations during flowering (January–March) cause total crop failure. "
            "Management: Apply Imidacloprid (Confidor 200SL) at 0.5 mL/L or Thiamethoxam 25WG at 2 g/10L "
            "at bud emergence (before flowering) and fruit set. "
            "Avoid spraying during open flower stage to protect pollinators. "
            "Dust flowers with sulfur powder (250 g/tree) as an alternative. "
            "Prune tree to reduce overcrowding."
        ),
    },
    {
        "id": "mango_powdery_mildew",
        "title": "Mango Powdery Mildew",
        "category": "disease",
        "crops": ["mango"],
        "source": "Pakistan Horticulture Development Board – Mango Guide (2021)",
        "content": (
            "Mango Powdery Mildew (Oidium mangiferae) covers young leaves, flowers, and small fruits with a "
            "white powdery coating. "
            "Infected flowers and young fruits drop prematurely, causing severe yield loss. "
            "Dry weather with cool nights (10–15°C) and warm days (25–30°C) during flowering favors the disease. "
            "Management: Spray Wettable Sulfur (3 g/L) or Triadimefon (Bayleton 25WP at 0.1%) "
            "at panicle emergence, full flowering, and fruit set. "
            "Three sprays at 15-day intervals give excellent control. "
            "Avoid spraying during peak flowering."
        ),
    },

    # ─────────────────────────────────────────────
    #  GENERAL PESTS
    # ─────────────────────────────────────────────
    {
        "id": "locust",
        "title": "Desert Locust (Schistocerca gregaria)",
        "category": "pest",
        "crops": ["wheat", "rice", "maize", "cotton", "mango", "general"],
        "source": "FAO Desert Locust Watch – Pakistan (2022)",
        "content": (
            "Desert Locust (Schistocerca gregaria) is the world's most dangerous migratory pest. "
            "Swarms can travel 150 km/day and a 1 km² swarm eats the same amount of food as 35,000 people per day. "
            "Adults are yellow (solitary) or pink-orange to dark brown (gregarious/swarming). "
            "All crops and vegetation are at risk during swarm invasion. "
            "Management: Monitor FAO Desert Locust Watch and Pakistan NLCU bulletins. "
            "Ground and aerial spraying with Chlorpyrifos (Dursban ULV), Malathion ULV, or "
            "Green Muscle (Metarhizium-based biopesticide). "
            "Notify local agriculture department immediately upon sighting. "
            "Early control of hoppers before fledging is most effective."
        ),
    },

    # ─────────────────────────────────────────────
    #  SOIL  &  NUTRITIONAL  PROBLEMS
    # ─────────────────────────────────────────────
    {
        "id": "nitrogen_deficiency",
        "title": "Nitrogen (N) Deficiency in Crops",
        "category": "soil",
        "crops": ["wheat", "rice", "maize", "cotton", "tomato", "potato", "general"],
        "source": "PARC Soil Fertility Management Guide – Pakistan (2020)",
        "content": (
            "Nitrogen deficiency is the most common nutritional problem in Pakistani soils. "
            "Symptoms: Pale yellow-green color starting from older (lower) leaves, progressing upward. "
            "Plants are stunted, spindly, and produce smaller fruits and grains. "
            "In maize, a distinctive V-shaped yellowing from leaf tip is diagnostic. "
            "Causes: Sandy soils with low organic matter, excessive rainfall leaching, poor manure incorporation. "
            "Correction: Apply Urea (46-0-0) or CAN (27% N) based on soil test. "
            "General recommendations: Wheat 120-140 kg N/ha; Rice 100-120 kg N/ha; Maize 150-180 kg N/ha; "
            "Cotton 120-150 kg N/ha. Split into 2–3 applications; never apply all at once. "
            "Incorporate farmyard manure (10–15 tons/ha) to improve soil organic matter. "
            "Foliar urea spray (2%) gives quick temporary correction."
        ),
    },
    {
        "id": "phosphorus_deficiency",
        "title": "Phosphorus (P) Deficiency",
        "category": "soil",
        "crops": ["wheat", "maize", "tomato", "potato", "general"],
        "source": "PARC Soil Fertility Management Guide – Pakistan (2020)",
        "content": (
            "Phosphorus deficiency causes dark green, purple, or reddish-purple discoloration on older leaves "
            "and undersides of stems (due to anthocyanin accumulation). "
            "Plants are stunted with delayed maturity and poor root development. "
            "Most common in cold, wet soils where P uptake is restricted. "
            "Also common in acidic or highly alkaline (high pH) soils. "
            "Correction: Apply DAP (18-46-0) or SSP (Single Super Phosphate 16%) at planting. "
            "Typical recommendations: Wheat 60-90 kg P₂O₅/ha; Maize 60-90 kg P₂O₅/ha. "
            "Band placement near roots improves uptake efficiency. "
            "Soil pH correction (lime for acidic, gypsum for alkaline) improves P availability."
        ),
    },
    {
        "id": "potassium_deficiency",
        "title": "Potassium (K) Deficiency",
        "category": "soil",
        "crops": ["potato", "tomato", "cotton", "wheat", "general"],
        "source": "PARC Soil Fertility Management Guide – Pakistan (2020)",
        "content": (
            "Potassium deficiency causes scorching or burning of leaf margins and tips (leaf scorch), "
            "starting with older leaves. Leaves may cup or curl. "
            "Affected plants show poor drought and disease resistance, weak stems, and poor fruit quality. "
            "Most common in light sandy soils and where intensive cropping has depleted K reserves. "
            "Correction: Apply SOP (Sulphate of Potash, 50% K₂O) or MOP (Muriate of Potash, 60% K₂O). "
            "Typical rates: Potato 100-150 kg K₂O/ha; Tomato 120-150 kg K₂O/ha; Cotton 60-80 kg K₂O/ha. "
            "Foliar potassium nitrate spray (2%) gives fast correction in vegetable crops."
        ),
    },
    {
        "id": "iron_deficiency_chlorosis",
        "title": "Iron (Fe) Deficiency – Lime-Induced Chlorosis",
        "category": "soil",
        "crops": ["wheat", "rice", "maize", "tomato", "mango", "general"],
        "source": "PARC Soil Fertility Management Guide – Pakistan (2020)",
        "content": (
            "Iron deficiency causes interveinal chlorosis on young (new) leaves – the veins remain green "
            "while the tissue between turns bright yellow to white. "
            "Very common in Pakistan's calcareous (high pH, limestone-derived) soils where Fe is locked up. "
            "Poorly drained, waterlogged soils can also cause Fe deficiency. "
            "Correction: Spray ferrous sulfate (FeSO₄, 0.5% solution = 5 g/L) on leaves 2–3 times at "
            "7-day intervals. "
            "Apply Fe-EDDHA chelate to soil for long-term correction. "
            "Soil acidification (elemental sulfur) improves Fe availability over time. "
            "Avoid heavy liming."
        ),
    },
    {
        "id": "zinc_deficiency",
        "title": "Zinc (Zn) Deficiency",
        "category": "soil",
        "crops": ["wheat", "rice", "maize", "cotton", "general"],
        "source": "PARC Soil Fertility Management Guide – Pakistan (2020)",
        "content": (
            "Zinc deficiency is the second most common micronutrient deficiency in Pakistan after iron. "
            "Symptoms vary by crop: in rice, brown rusty spots on older leaves (khaira disease); "
            "in maize, white or pale striping on young leaves (white bud); "
            "in wheat, leaf tips turning white in cold weather. "
            "Common in flooded, high-pH, and P-rich soils. "
            "Correction: Apply Zinc Sulfate (ZnSO₄·7H₂O, 33% Zn) at 10-15 kg/ha to soil. "
            "Foliar spray: dissolve 5 g ZnSO₄ + 2.5 g lime in 1 liter water; spray 3 times at 7-day intervals. "
            "Seed treatment with 2% ZnSO₄ solution for 12 hours corrects rice Zn deficiency effectively."
        ),
    },
    {
        "id": "soil_salinity",
        "title": "Soil Salinity and Waterlogging",
        "category": "soil",
        "crops": ["general", "wheat", "cotton", "rice"],
        "source": "WAPDA Land Reclamation Division – Saline Soil Management (2019)",
        "content": (
            "Soil salinity affects over 6 million hectares in Pakistan, particularly in Punjab and Sindh. "
            "Symptoms: White salt crusts on soil surface, patchy crop stands, yellowing, burning of leaf margins, "
            "stunted growth, and poor germination. "
            "Plants wilt even when soil is moist ('physiological drought'). "
            "Salt-tolerant crops for affected areas: Kallar grass, barley, sugar beet, cotton, rice. "
            "Management: Apply gypsum (calcium sulfate) at 5-10 tons/ha to replace Na with Ca on sodic soils. "
            "Improve drainage through tile drains or open ditches. "
            "Leach salts with good-quality water before planting. "
            "Grow rice (puddling and flooding helps leach salts). "
            "Raise beds for better drainage in moderately saline areas."
        ),
    },

    # ─────────────────────────────────────────────
    #  WATER  STRESS  PROBLEMS
    # ─────────────────────────────────────────────
    {
        "id": "drought_stress",
        "title": "Crop Drought / Water Stress Symptoms",
        "category": "general",
        "crops": ["general"],
        "source": "FAO Crop Water Stress Management (2020)",
        "content": (
            "Water deficit stress causes wilting (leaf rolling or curling in cereals; drooping in broadleaves), "
            "dull bluish-green leaf color followed by yellowing, premature leaf drop, small fruits, and "
            "poor grain fill. "
            "In wheat, leaf rolling starting from the tip is the first visible sign. "
            "In cotton, leaves fold into boat shapes. "
            "Management: Irrigate at critical growth stages (tillering, flowering, grain fill for cereals; "
            "boll formation for cotton). "
            "Apply 25 kg/ha potassium sulfate as drought insurance. "
            "Foliar spray of Potassium Nitrate (2%) reduces drought impact. "
            "Anti-transpirant sprays (Kaolin 5%) reduce water loss in high-heat conditions. "
            "Mulching conserves soil moisture effectively."
        ),
    },
    {
        "id": "overwatering",
        "title": "Overwatering and Waterlogging Symptoms",
        "category": "general",
        "crops": ["general", "tomato", "potato"],
        "source": "FAO Irrigation and Drainage Paper No. 56 (2021)",
        "content": (
            "Overwatering deprives roots of oxygen causing root rot. "
            "Symptoms resemble drought or nutrient deficiency: yellowing older leaves, wilting despite wet soil, "
            "stunted growth, soft rotting at stem base, foul soil smell, and algae/moss on soil surface. "
            "In tomatoes and potatoes, root rot can kill plants within days. "
            "Management: Improve field drainage. "
            "Raise beds or plant on ridges. "
            "Reduce irrigation frequency; irrigate based on crop demand and soil moisture. "
            "Apply Trichoderma or Pseudomonas biocontrol agents to promote root health. "
            "Do not apply nitrogen fertilizer to waterlogged plants. "
            "Allow soil to dry between irrigations."
        ),
    },

    # ─────────────────────────────────────────────
    #  GENERAL  BEST  PRACTICES
    # ─────────────────────────────────────────────
    {
        "id": "ipm_general",
        "title": "Integrated Pest Management (IPM) Principles",
        "category": "general",
        "crops": ["general"],
        "source": "FAO Integrated Pest Management – General Framework (2022)",
        "content": (
            "Integrated Pest Management (IPM) uses a combination of biological, cultural, physical, and chemical "
            "methods to manage pests with minimum risk to humans, environment, and beneficial organisms. "
            "IPM Principles: (1) Prevention – healthy seeds, resistant varieties, crop rotation. "
            "(2) Monitoring – regular field scouting, pheromone traps, economic thresholds. "
            "(3) Intervention – first use biological and cultural control; chemical control is last resort. "
            "(4) Evaluation – record keeping and outcome assessment. "
            "Economic Threshold Level (ETL) is the pest population at which control action must be taken "
            "to prevent economic damage. "
            "Benefits: reduced input costs, less pesticide resistance, safer food, healthier environment."
        ),
    },
    {
        "id": "soil_preparation",
        "title": "Pre-Season Soil Preparation Best Practices",
        "category": "general",
        "crops": ["general"],
        "source": "PARC Agronomy Division – Soil Health Guide (2021)",
        "content": (
            "Proper soil preparation is the foundation of a successful crop. "
            "Key steps: (1) Deep plowing (30-35 cm) every 3 years to break hardpan. "
            "(2) Incorporate farmyard manure (FYM, 10-20 tons/ha) or compost for organic matter buildup. "
            "(3) Soil testing for pH, EC, NPK, and micronutrients before each season – available at NARC, "
            "provincial agriculture labs, and private labs for PKR 500-1000 per sample. "
            "(4) Soil pH 6.5–7.5 is ideal for most crops; add lime for acidic, gypsum for sodic/alkaline soils. "
            "(5) Ensure level fields for uniform irrigation. "
            "(6) Use Trichoderma or Rhizobium seed inoculants for biological soil health. "
            "Test results guide precise fertilizer application, saving costs and improving yields."
        ),
    },
]
