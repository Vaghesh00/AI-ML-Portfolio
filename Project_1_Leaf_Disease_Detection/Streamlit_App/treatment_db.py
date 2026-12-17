"""
treatment_db.py
---------------
Complete treatment + dosage database for all 39 PlantVillage classes.
Keys must EXACTLY match what is in your classes.json file.
"""

TREATMENT_DB = {
    # ── APPLE ──────────────────────────────────────────────────────────────
    "Apple___Apple_scab": {
        "common_name": "Apple Scab",
        "pathogen": "Venturia inaequalis (Fungus)",
        "symptoms": "Olive-green to black scab-like lesions on leaves and fruit.",
        "treatments": [
            {
                "product": "Captan 50 WP (Captan)",
                "type": "Fungicide",
                "dosage": "2.5 g per litre of water",
                "frequency": "Every 7–10 days during wet weather",
                "method": "Foliar spray",
                "timing": "Start at green-tip bud stage",
            },
            {
                "product": "Mancozeb 75 WP",
                "type": "Fungicide",
                "dosage": "2.0 g per litre of water",
                "frequency": "Every 10–14 days",
                "method": "Foliar spray",
                "timing": "Preventive — before infection periods",
            },
        ],
        "cultural_tips": "Rake and destroy fallen leaves. Prune for air circulation.",
    },
    "Apple___Black_rot": {
        "common_name": "Apple Black Rot",
        "pathogen": "Botryosphaeria obtusa (Fungus)",
        "symptoms": "Brown leaf spots with purple margins; black mummified fruit.",
        "treatments": [
            {
                "product": "Thiophanate-methyl 70 WP",
                "type": "Fungicide",
                "dosage": "1.5 g per litre of water",
                "frequency": "Every 10 days from petal fall",
                "method": "Foliar spray",
                "timing": "Petal fall through harvest",
            },
            {
                "product": "Captan 50 WP",
                "type": "Fungicide",
                "dosage": "2.5 g per litre of water",
                "frequency": "Every 10–14 days",
                "method": "Foliar spray",
                "timing": "Throughout growing season",
            },
        ],
        "cultural_tips": "Remove mummified fruit and dead wood. Improve tree spacing.",
    },
    "Apple___Cedar_apple_rust": {
        "common_name": "Cedar Apple Rust",
        "pathogen": "Gymnosporangium juniperi-virginianae (Fungus)",
        "symptoms": "Bright yellow-orange spots on leaves and fruit.",
        "treatments": [
            {
                "product": "Myclobutanil (Rally 40 WSP)",
                "type": "Fungicide",
                "dosage": "0.4 g per litre of water",
                "frequency": "Every 7–10 days",
                "method": "Foliar spray",
                "timing": "From pink bud to 3rd cover",
            },
            {
                "product": "Propiconazole 25 EC",
                "type": "Fungicide",
                "dosage": "1.0 ml per litre of water",
                "frequency": "Every 10–14 days",
                "method": "Foliar spray",
                "timing": "Preventive at early bloom",
            },
        ],
        "cultural_tips": "Remove nearby juniper/cedar host plants. Apply sprays during infection periods.",
    },
    "Apple___healthy": {
        "common_name": "Healthy Apple",
        "pathogen": "None",
        "symptoms": "No disease symptoms observed.",
        "treatments": [],
        "cultural_tips": "Continue regular scouting, balanced fertilization, and proper irrigation.",
    },

    # ── BLUEBERRY ───────────────────────────────────────────────────────────
    "Blueberry___healthy": {
        "common_name": "Healthy Blueberry",
        "pathogen": "None",
        "symptoms": "No disease symptoms observed.",
        "treatments": [],
        "cultural_tips": "Maintain soil pH 4.5–5.5. Mulch to conserve moisture.",
    },

    # ── CHERRY ──────────────────────────────────────────────────────────────
    "Cherry_(including_sour)___Powdery_mildew": {
        "common_name": "Cherry Powdery Mildew",
        "pathogen": "Podosphaera clandestina (Fungus)",
        "symptoms": "White powdery coating on leaves, shoots, and fruit surface.",
        "treatments": [
            {
                "product": "Sulfur 80 WP",
                "type": "Fungicide",
                "dosage": "3.0 g per litre of water",
                "frequency": "Every 10–14 days",
                "method": "Foliar spray",
                "timing": "From shuck fall onwards",
            },
            {
                "product": "Trifloxystrobin 25 WG",
                "type": "Fungicide",
                "dosage": "0.5 g per litre of water",
                "frequency": "Every 14 days (max 3 sprays/season)",
                "method": "Foliar spray",
                "timing": "At first sign of disease",
            },
        ],
        "cultural_tips": "Avoid excess nitrogen. Prune crowded branches for airflow.",
    },
    "Cherry_(including_sour)___healthy": {
        "common_name": "Healthy Cherry",
        "pathogen": "None",
        "symptoms": "No disease symptoms observed.",
        "treatments": [],
        "cultural_tips": "Scout regularly. Ensure proper drainage and fertilization.",
    },

    # ── CORN (MAIZE) ────────────────────────────────────────────────────────
    "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot": {
        "common_name": "Corn Gray Leaf Spot",
        "pathogen": "Cercospora zeae-maydis (Fungus)",
        "symptoms": "Rectangular gray-brown lesions parallel to leaf veins.",
        "treatments": [
            {
                "product": "Azoxystrobin 23 SC",
                "type": "Fungicide",
                "dosage": "1.0 ml per litre of water",
                "frequency": "Once at VT/R1 stage (tasseling/silking)",
                "method": "Foliar spray",
                "timing": "Preventive application at early season",
            },
            {
                "product": "Propiconazole 25 EC",
                "type": "Fungicide",
                "dosage": "1.0 ml per litre of water",
                "frequency": "Every 14–21 days if disease pressure is high",
                "method": "Foliar spray",
                "timing": "From V6 stage onwards",
            },
        ],
        "cultural_tips": "Plant resistant hybrids. Rotate crops. Reduce crop residue.",
    },
    "Corn_(maize)___Common_rust_": {
        "common_name": "Corn Common Rust",
        "pathogen": "Puccinia sorghi (Fungus)",
        "symptoms": "Small, oval, brick-red pustules on both leaf surfaces.",
        "treatments": [
            {
                "product": "Mancozeb 75 WP",
                "type": "Fungicide",
                "dosage": "2.5 g per litre of water",
                "frequency": "Every 7–10 days when disease is active",
                "method": "Foliar spray",
                "timing": "Early season; before tasseling",
            },
            {
                "product": "Trifloxystrobin + Propiconazole (Stratego)",
                "type": "Fungicide",
                "dosage": "0.75 ml per litre of water",
                "frequency": "Single application at VT stage",
                "method": "Foliar spray",
                "timing": "VT/R1 (tasseling to early silking)",
            },
        ],
        "cultural_tips": "Plant resistant varieties. Early planting helps avoid peak spore loads.",
    },
    "Corn_(maize)___Northern_Leaf_Blight": {
        "common_name": "Northern Corn Leaf Blight",
        "pathogen": "Exserohilum turcicum (Fungus)",
        "symptoms": "Long, cigar-shaped tan lesions (5–15 cm) on leaves.",
        "treatments": [
            {
                "product": "Azoxystrobin + Propiconazole (Quilt Xcel)",
                "type": "Fungicide",
                "dosage": "1.5 ml per litre of water",
                "frequency": "Once at V8–VT stage",
                "method": "Foliar spray",
                "timing": "Preventive before visible symptoms",
            },
        ],
        "cultural_tips": "Use resistant hybrids. Rotate with non-host crops. Till to reduce residue.",
    },
    "Corn_(maize)___healthy": {
        "common_name": "Healthy Corn",
        "pathogen": "None",
        "symptoms": "No disease symptoms observed.",
        "treatments": [],
        "cultural_tips": "Monitor regularly. Ensure adequate spacing and balanced NPK.",
    },

    # ── GRAPE ───────────────────────────────────────────────────────────────
    "Grape___Black_rot": {
        "common_name": "Grape Black Rot",
        "pathogen": "Guignardia bidwellii (Fungus)",
        "symptoms": "Brown leaf spots with black borders; mummified black berries.",
        "treatments": [
            {
                "product": "Mancozeb 75 WP",
                "type": "Fungicide",
                "dosage": "2.5 g per litre of water",
                "frequency": "Every 7–10 days during critical period",
                "method": "Foliar spray",
                "timing": "From bud break to 4–5 weeks post-bloom",
            },
            {
                "product": "Myclobutanil 20 EW",
                "type": "Fungicide",
                "dosage": "0.5 ml per litre of water",
                "frequency": "Every 10–14 days",
                "method": "Foliar spray",
                "timing": "Pre-bloom through bunch closure",
            },
        ],
        "cultural_tips": "Remove all mummified berries. Ensure good canopy management.",
    },
    "Grape___Esca_(Black_Measles)": {
        "common_name": "Grape Esca (Black Measles)",
        "pathogen": "Phaeomoniella chlamydospora & Phaeoacremonium spp. (Fungi)",
        "symptoms": "Tiger-stripe pattern on leaves; dark spots on berries.",
        "treatments": [
            {
                "product": "Sodium arsenite (pruning wound paste — where registered)",
                "type": "Wound protectant",
                "dosage": "Apply undiluted to pruning cuts",
                "frequency": "Every pruning season",
                "method": "Wound painting",
                "timing": "Immediately after pruning",
            },
            {
                "product": "Trichoderma harzianum (biological)",
                "type": "Biocontrol",
                "dosage": "5 g per litre of water",
                "frequency": "Annual pruning wound application",
                "method": "Wound spray/drench",
                "timing": "Post-pruning",
            },
        ],
        "cultural_tips": "Avoid large pruning cuts. Remove and burn infected wood immediately.",
    },
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)": {
        "common_name": "Grape Isariopsis Leaf Spot",
        "pathogen": "Pseudocercospora vitis (Fungus)",
        "symptoms": "Angular dark-brown spots; premature defoliation.",
        "treatments": [
            {
                "product": "Copper hydroxide 77 WP",
                "type": "Fungicide",
                "dosage": "2.5 g per litre of water",
                "frequency": "Every 10–14 days",
                "method": "Foliar spray",
                "timing": "Start when symptoms appear",
            },
        ],
        "cultural_tips": "Prune for airflow. Avoid overhead irrigation.",
    },
    "Grape___healthy": {
        "common_name": "Healthy Grape",
        "pathogen": "None",
        "symptoms": "No disease symptoms observed.",
        "treatments": [],
        "cultural_tips": "Maintain regular canopy management and proper fertilization.",
    },

    # ── ORANGE ──────────────────────────────────────────────────────────────
    "Orange___Haunglongbing_(Citrus_greening)": {
        "common_name": "Citrus Greening (HLB)",
        "pathogen": "Candidatus Liberibacter asiaticus (Bacterium)",
        "symptoms": "Blotchy yellowing (huanglongbing), lopsided fruit, bitter taste.",
        "treatments": [
            {
                "product": "Oxytetracycline HCl (trunk injection)",
                "type": "Antibiotic",
                "dosage": "10 g per tree via trunk injection",
                "frequency": "Every 4–6 months",
                "method": "Trunk injection",
                "timing": "Early detection; not curative",
            },
            {
                "product": "Imidacloprid 200 SL (vector control)",
                "type": "Insecticide (for Asian citrus psyllid)",
                "dosage": "0.5 ml per litre of water",
                "frequency": "Every 30 days for psyllid flushes",
                "method": "Foliar spray or soil drench",
                "timing": "New flush emergence",
            },
        ],
        "cultural_tips": "⚠️ No cure — manage vector (psyllid). Remove severely infected trees. Use certified disease-free nursery stock.",
    },

    # ── PEACH ───────────────────────────────────────────────────────────────
    "Peach___Bacterial_spot": {
        "common_name": "Peach Bacterial Spot",
        "pathogen": "Xanthomonas arboricola pv. pruni (Bacterium)",
        "symptoms": "Water-soaked spots turning angular brown lesions; fruit cracking.",
        "treatments": [
            {
                "product": "Copper hydroxide 77 WP",
                "type": "Bactericide",
                "dosage": "2.0 g per litre of water",
                "frequency": "Every 7–10 days in wet weather",
                "method": "Foliar spray",
                "timing": "Dormant through shuck fall",
            },
            {
                "product": "Oxytetracycline 200 SP",
                "type": "Antibiotic",
                "dosage": "1.0 g per litre of water",
                "frequency": "Every 5–7 days during bloom",
                "method": "Foliar spray",
                "timing": "Pre-bloom through petal fall",
            },
        ],
        "cultural_tips": "Plant resistant varieties. Avoid overhead irrigation. Prune infected twigs.",
    },
    "Peach___healthy": {
        "common_name": "Healthy Peach",
        "pathogen": "None",
        "symptoms": "No disease symptoms observed.",
        "treatments": [],
        "cultural_tips": "Maintain proper thinning, irrigation, and annual pruning.",
    },

    # ── PEPPER ──────────────────────────────────────────────────────────────
    "Pepper,_bell___Bacterial_spot": {
        "common_name": "Pepper Bacterial Spot",
        "pathogen": "Xanthomonas euvesicatoria (Bacterium)",
        "symptoms": "Small water-soaked lesions turning brown with yellow halos on leaves; scabby fruit spots.",
        "treatments": [
            {
                "product": "Copper oxychloride 50 WP",
                "type": "Bactericide",
                "dosage": "3.0 g per litre of water",
                "frequency": "Every 5–7 days in warm wet conditions",
                "method": "Foliar spray",
                "timing": "Preventive from transplanting onwards",
            },
            {
                "product": "Copper hydroxide + Mancozeb (Fixed Copper)",
                "type": "Bactericide + Fungicide",
                "dosage": "2.5 g per litre of water",
                "frequency": "Every 7–10 days",
                "method": "Foliar spray",
                "timing": "At first sign of infection",
            },
        ],
        "cultural_tips": "Use disease-free seed. Avoid overhead irrigation. Rotate crops.",
    },
    "Pepper,_bell___healthy": {
        "common_name": "Healthy Bell Pepper",
        "pathogen": "None",
        "symptoms": "No disease symptoms observed.",
        "treatments": [],
        "cultural_tips": "Ensure adequate calcium, consistent moisture, and good drainage.",
    },

    # ── POTATO ──────────────────────────────────────────────────────────────
    "Potato___Early_blight": {
        "common_name": "Potato Early Blight",
        "pathogen": "Alternaria solani (Fungus)",
        "symptoms": "Dark brown concentric ring lesions (target-board pattern) on older leaves.",
        "treatments": [
            {
                "product": "Mancozeb 75 WP",
                "type": "Fungicide",
                "dosage": "2.5 g per litre of water",
                "frequency": "Every 7–10 days",
                "method": "Foliar spray",
                "timing": "Start when plants reach 15–20 cm height",
            },
            {
                "product": "Azoxystrobin 23 SC",
                "type": "Fungicide",
                "dosage": "1.0 ml per litre of water",
                "frequency": "Every 10–14 days (max 3 applications)",
                "method": "Foliar spray",
                "timing": "At first sign of disease",
            },
        ],
        "cultural_tips": "Use certified seed. Avoid over-irrigation. Maintain plant nutrition.",
    },
    "Potato___Late_blight": {
        "common_name": "Potato Late Blight",
        "pathogen": "Phytophthora infestans (Oomycete)",
        "symptoms": "Water-soaked pale-green spots turning brown; white sporulation on underside in humid conditions.",
        "treatments": [
            {
                "product": "Chlorothalonil 75 WP",
                "type": "Fungicide",
                "dosage": "2.0 g per litre of water",
                "frequency": "Every 5–7 days in high-risk weather",
                "method": "Foliar spray",
                "timing": "Preventive; start before infection forecast",
            },
            {
                "product": "Cymoxanil + Mancozeb (Curzate M8)",
                "type": "Systemic + Contact Fungicide",
                "dosage": "2.5 g per litre of water",
                "frequency": "Every 5–7 days",
                "method": "Foliar spray",
                "timing": "Curative; within 72 hrs of infection",
            },
            {
                "product": "Dimethomorph + Mancozeb",
                "type": "Fungicide",
                "dosage": "2.5 g per litre of water",
                "frequency": "Every 7 days",
                "method": "Foliar spray",
                "timing": "Alternate with other modes of action",
            },
        ],
        "cultural_tips": "⚠️ Very destructive. Destroy infected haulms immediately. Do NOT compost infected material.",
    },
    "Potato___healthy": {
        "common_name": "Healthy Potato",
        "pathogen": "None",
        "symptoms": "No disease symptoms observed.",
        "treatments": [],
        "cultural_tips": "Use certified disease-free seed tubers. Ensure adequate hilling.",
    },

    # ── RASPBERRY ───────────────────────────────────────────────────────────
    "Raspberry___healthy": {
        "common_name": "Healthy Raspberry",
        "pathogen": "None",
        "symptoms": "No disease symptoms observed.",
        "treatments": [],
        "cultural_tips": "Prune old canes after harvest. Maintain proper trellising.",
    },

    # ── SOYBEAN ─────────────────────────────────────────────────────────────
    "Soybean___healthy": {
        "common_name": "Healthy Soybean",
        "pathogen": "None",
        "symptoms": "No disease symptoms observed.",
        "treatments": [],
        "cultural_tips": "Monitor for soybean cyst nematode. Rotate with non-legume crops.",
    },

    # ── SQUASH ──────────────────────────────────────────────────────────────
    "Squash___Powdery_mildew": {
        "common_name": "Squash Powdery Mildew",
        "pathogen": "Podosphaera xanthii (Fungus)",
        "symptoms": "White powdery patches on upper leaf surfaces; leaves yellow and wither.",
        "treatments": [
            {
                "product": "Potassium bicarbonate (Milstop)",
                "type": "Fungicide (organic)",
                "dosage": "5 g per litre of water",
                "frequency": "Every 7 days",
                "method": "Foliar spray",
                "timing": "At first appearance of symptoms",
            },
            {
                "product": "Sulfur 80 WP",
                "type": "Fungicide",
                "dosage": "3.0 g per litre of water",
                "frequency": "Every 7–10 days",
                "method": "Foliar spray",
                "timing": "Preventive; before humid conditions",
            },
        ],
        "cultural_tips": "Do NOT apply sulfur when temperatures exceed 32°C. Improve air circulation.",
    },

    # ── STRAWBERRY ──────────────────────────────────────────────────────────
    "Strawberry___Leaf_scorch": {
        "common_name": "Strawberry Leaf Scorch",
        "pathogen": "Diplocarpon earlianum (Fungus)",
        "symptoms": "Irregular dark purple spots on leaves; scorched leaf appearance.",
        "treatments": [
            {
                "product": "Captan 50 WP",
                "type": "Fungicide",
                "dosage": "2.5 g per litre of water",
                "frequency": "Every 7–10 days in wet weather",
                "method": "Foliar spray",
                "timing": "Early season preventive and curative",
            },
            {
                "product": "Myclobutanil 20 EW",
                "type": "Fungicide",
                "dosage": "0.5 ml per litre of water",
                "frequency": "Every 10–14 days",
                "method": "Foliar spray",
                "timing": "At early symptom detection",
            },
        ],
        "cultural_tips": "Use drip irrigation. Remove old infected leaves after harvest.",
    },
    "Strawberry___healthy": {
        "common_name": "Healthy Strawberry",
        "pathogen": "None",
        "symptoms": "No disease symptoms observed.",
        "treatments": [],
        "cultural_tips": "Replace plants every 3–4 years. Use mulch to prevent soil splash.",
    },

    # ── TOMATO ──────────────────────────────────────────────────────────────
    "Tomato___Bacterial_spot": {
        "common_name": "Tomato Bacterial Spot",
        "pathogen": "Xanthomonas vesicatoria (Bacterium)",
        "symptoms": "Small water-soaked spots turning brown with yellow halo on leaves and fruit.",
        "treatments": [
            {
                "product": "Copper oxychloride 50 WP",
                "type": "Bactericide",
                "dosage": "3.0 g per litre of water",
                "frequency": "Every 5–7 days",
                "method": "Foliar spray",
                "timing": "Preventive from transplanting; increase in wet weather",
            },
        ],
        "cultural_tips": "Use disease-free transplants. Avoid working in wet fields. Drip irrigation.",
    },
    "Tomato___Early_blight": {
        "common_name": "Tomato Early Blight",
        "pathogen": "Alternaria solani (Fungus)",
        "symptoms": "Concentric ring target-board spots on older leaves; stems may show collar rot.",
        "treatments": [
            {
                "product": "Chlorothalonil 75 WP",
                "type": "Fungicide",
                "dosage": "2.0 g per litre of water",
                "frequency": "Every 7 days",
                "method": "Foliar spray",
                "timing": "Begin 2 weeks after transplanting",
            },
            {
                "product": "Azoxystrobin 23 SC",
                "type": "Fungicide",
                "dosage": "1.0 ml per litre of water",
                "frequency": "Every 10–14 days",
                "method": "Foliar spray",
                "timing": "At first sign of disease",
            },
        ],
        "cultural_tips": "Stake plants. Remove lower infected leaves. Mulch to reduce soil splash.",
    },
    "Tomato___Late_blight": {
        "common_name": "Tomato Late Blight",
        "pathogen": "Phytophthora infestans (Oomycete)",
        "symptoms": "Large water-soaked olive-green to brown lesions; white mold on leaf undersides in humid conditions.",
        "treatments": [
            {
                "product": "Cymoxanil 8% + Mancozeb 64% WP (Curzate)",
                "type": "Systemic + Contact Fungicide",
                "dosage": "2.5 g per litre of water",
                "frequency": "Every 5–7 days",
                "method": "Foliar spray",
                "timing": "Immediate curative; within 48–72 hrs of infection",
            },
            {
                "product": "Copper hydroxide 77 WP",
                "type": "Fungicide (Protectant)",
                "dosage": "2.0 g per litre of water",
                "frequency": "Every 5–7 days",
                "method": "Foliar spray",
                "timing": "Preventive before infection",
            },
        ],
        "cultural_tips": "Destroy infected plants immediately. Avoid overhead watering. Monitor blight forecast apps.",
    },
    "Tomato___Leaf_Mold": {
        "common_name": "Tomato Leaf Mold",
        "pathogen": "Passalora fulva (Fungus)",
        "symptoms": "Pale yellow spots on upper leaf surface; olive-green to brown velvety mold on underside.",
        "treatments": [
            {
                "product": "Chlorothalonil 75 WP",
                "type": "Fungicide",
                "dosage": "2.0 g per litre of water",
                "frequency": "Every 7–10 days",
                "method": "Foliar spray",
                "timing": "At first appearance; especially in greenhouse",
            },
            {
                "product": "Copper oxychloride 50 WP",
                "type": "Fungicide",
                "dosage": "3.0 g per litre of water",
                "frequency": "Every 7 days in humid conditions",
                "method": "Foliar spray",
                "timing": "Preventive and curative",
            },
        ],
        "cultural_tips": "Reduce humidity below 85%. Increase greenhouse ventilation. Use resistant varieties.",
    },
    "Tomato___Septoria_leaf_spot": {
        "common_name": "Tomato Septoria Leaf Spot",
        "pathogen": "Septoria lycopersici (Fungus)",
        "symptoms": "Circular spots with dark border and light center, often with black specks (pycnidia) inside.",
        "treatments": [
            {
                "product": "Mancozeb 75 WP",
                "type": "Fungicide",
                "dosage": "2.5 g per litre of water",
                "frequency": "Every 7–10 days",
                "method": "Foliar spray",
                "timing": "Begin when lower leaves show first spots",
            },
            {
                "product": "Chlorothalonil 75 WP",
                "type": "Fungicide",
                "dosage": "2.0 g per litre of water",
                "frequency": "Every 7 days in wet weather",
                "method": "Foliar spray",
                "timing": "Alternate with Mancozeb to prevent resistance",
            },
        ],
        "cultural_tips": "Remove affected leaves. Avoid leaf wetness. Rotate crops with non-solanaceous crops.",
    },
    "Tomato___Spider_mites Two-spotted_spider_mite": {
        "common_name": "Tomato Two-Spotted Spider Mite",
        "pathogen": "Tetranychus urticae (Mite — not a fungus or bacterium)",
        "symptoms": "Fine stippling on leaves; yellowing; webbing on underside of leaves.",
        "treatments": [
            {
                "product": "Abamectin 1.8 EC",
                "type": "Acaricide",
                "dosage": "0.5 ml per litre of water",
                "frequency": "Every 7 days (max 2 consecutive)",
                "method": "Foliar spray (underside coverage critical)",
                "timing": "At first detection; repeat after 7 days",
            },
            {
                "product": "Spiromesifen 22.9 SC (Oberon)",
                "type": "Acaricide",
                "dosage": "0.75 ml per litre of water",
                "frequency": "Once or twice per season",
                "method": "Foliar spray",
                "timing": "When mite population begins increasing",
            },
        ],
        "cultural_tips": "Maintain soil moisture; drought stress worsens mite outbreaks. Avoid broad-spectrum insecticides that kill natural enemies.",
    },
    "Tomato___Target_Spot": {
        "common_name": "Tomato Target Spot",
        "pathogen": "Corynespora cassiicola (Fungus)",
        "symptoms": "Brown circular lesions with concentric rings on leaves, stems, and fruit.",
        "treatments": [
            {
                "product": "Azoxystrobin 23 SC",
                "type": "Fungicide",
                "dosage": "1.0 ml per litre of water",
                "frequency": "Every 10–14 days (max 3 sprays)",
                "method": "Foliar spray",
                "timing": "At first symptom appearance",
            },
            {
                "product": "Copper oxychloride 50 WP",
                "type": "Fungicide",
                "dosage": "3.0 g per litre of water",
                "frequency": "Every 7–10 days",
                "method": "Foliar spray",
                "timing": "Preventive in humid conditions",
            },
        ],
        "cultural_tips": "Improve ventilation. Avoid dense planting. Remove lower infected leaves.",
    },
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": {
        "common_name": "Tomato Yellow Leaf Curl Virus (TYLCV)",
        "pathogen": "Tomato yellow leaf curl virus (Begomovirus — spread by whitefly)",
        "symptoms": "Upward leaf curling, yellowing of leaf margins, stunted growth, flower drop.",
        "treatments": [
            {
                "product": "Imidacloprid 70 WS (seed treatment or soil drench)",
                "type": "Insecticide (whitefly vector control)",
                "dosage": "Seed treatment: 5 g/kg seed; Drench: 0.3 ml/L",
                "frequency": "Soil drench at transplanting; foliar every 14 days",
                "method": "Soil drench / foliar spray",
                "timing": "Preventive from transplanting onwards",
            },
            {
                "product": "Thiamethoxam 25 WG",
                "type": "Insecticide (whitefly control)",
                "dosage": "0.2 g per litre of water",
                "frequency": "Every 10–14 days",
                "method": "Foliar spray",
                "timing": "Early in season when whiteflies are detected",
            },
        ],
        "cultural_tips": "⚠️ No direct cure. Use reflective mulches to repel whiteflies. Remove and destroy infected plants. Use resistant varieties (e.g., TY-1, TY-2 genes).",
    },
    "Tomato___Tomato_mosaic_virus": {
        "common_name": "Tomato Mosaic Virus (ToMV)",
        "pathogen": "Tomato mosaic virus (Tobamovirus — mechanically transmitted)",
        "symptoms": "Mosaic pattern of light and dark green on leaves; leaf distortion; fruit mottling.",
        "treatments": [
            {
                "product": "No chemical cure available",
                "type": "N/A",
                "dosage": "N/A",
                "frequency": "N/A",
                "method": "N/A",
                "timing": "N/A",
            }
        ],
        "cultural_tips": "⚠️ No chemical cure. Disinfect tools with 10% bleach or 2% sodium hypochlorite. Do NOT smoke near plants (tobacco carries ToMV). Remove and destroy infected plants. Use resistant varieties.",
    },
    "Tomato___healthy": {
        "common_name": "Healthy Tomato",
        "pathogen": "None",
        "symptoms": "No disease symptoms observed.",
        "treatments": [],
        "cultural_tips": "Scout regularly for early pest/disease detection. Maintain consistent irrigation.",
    },
}


def get_treatment(class_name: str) -> dict:
    """
    Returns treatment information for a predicted class name.
    Falls back gracefully if class not found.
    """
    return TREATMENT_DB.get(
        class_name,
        {
            "common_name": class_name.replace("_", " ").replace("___", " - "),
            "pathogen": "Unknown",
            "symptoms": "Not available in database.",
            "treatments": [],
            "cultural_tips": "Please consult your local agricultural extension officer.",
        },
    )
