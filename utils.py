
RENEWABLE_KEYWORDS = [

    # ===== SOLAR (HUMAN + TECH + MISTAKES) =====
    "solar", "soler", "solor", "sollar",
    "solar energy", "solar power",
    "solar panel", "solar panels", "solar pannel",
    "solar cell", "solar cells",
    "pv", "p v", "photovoltaic", "photo voltaic",
    "sun energy", "sun power",
    "sun panel", "sunlight energy",
    "rooftop solar", "solar roof",
    "solar plant", "solar farm",
    "solar battery", "solar inverter",
    "solar price", "solar cost",
    "is solar worth", "solar future",

    # ===== WIND =====
    "wind", "wind energy", "wind power",
    "windmill", "wind mill", "wind fan",
    "wind turbine", "wind turbin",
    "wind farm",
    "air energy", "air power",
    "why wind slow",

    # ===== HYDRO =====
    "hydro", "hydel", "hydro electric", "hydroelectric",
    "hydro power", "hydel power",
    "water energy", "water power",
    "river energy", "river power",
    "dam", "dams",
    "hydro plant",

    # ===== BIOMASS / BIO =====
    "biomass", "bio mass",
    "bioenergy", "bio energy",
    "biogas", "bio gas",
    "biofuel", "bio fuel",
    "cow dung gas",
    "organic waste",
    "waste to energy",
    "plant waste",

    # ===== GEOTHERMAL =====
    "geothermal", "geo thermal", "geothernal",
    "earth heat", "ground heat",
    "heat from earth",

    # ===== OCEAN =====
    "tidal", "tidle", "tidal energy",
    "wave", "wav", "wave energy",
    "ocean energy", "sea energy",

    # ===== ENERGY STORAGE =====
    "battery", "batteries",
    "power storage", "energy storage",
    "solar battery",
    "grid storage",
    "power backup",

    # ===== ELECTRICITY / POWER (USER THINKING) =====
    "electricity", "electric power",
    "power cut", "current",
    "light", "lights",
    "power generation",
    "energy production",
    "energy supply",

    # ===== ENVIRONMENT / CLIMATE =====
    "environment", "environmental",
    "climate", "climate change",
    "global warming", "global warmng",
    "carbon", "carbon emission", "carbon emissions",
    "co2", "carbon footprint",
    "pollution", "air pollution",
    "greenhouse gas",

    # ===== RENEWABLE / SUSTAINABILITY =====
    "renewable", "renewables",
    "renewable energy",
    "clean energy", "clean power",
    "green energy", "green power",
    "eco", "eco friendly", "eco-friendly",
    "sustainable", "sustainability",
    "alternative energy",
    "future energy",

    # ===== INDIA / REAL WORLD TERMS =====
    "electric bill", "power bill",
    "energy saving", "save electricity",
    "energy efficiency",
    "government solar",
    "subsidy solar",
    "green jobs",

    # ===== VERY COMMON USER WORDS (IMPORTANT) =====
    "energy",
    "power",
    "electric",
    "renew",
    "green",
]
def is_renewable_related(text: str) -> bool:
    text = text.lower()
    return any(k in text for k in RENEWABLE_KEYWORDS)
