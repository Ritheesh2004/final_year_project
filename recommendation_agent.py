def recommend(disease):

    recommendations = {

        "Influenza": {
            "food": [
                "Drink warm fluids like soup and herbal tea.",
                "Increase vitamin C intake (orange, lemon).",
                "Consume soft, easy-to-digest meals.",
                "Eat protein-rich foods to boost immunity.",
                "Include garlic and ginger in meals.",
                "Stay well hydrated throughout the day.",
                "Avoid fried and oily foods.",
                "Take warm broths for throat relief.",
                "Eat fruits rich in antioxidants.",
                "Small frequent meals are preferred.",
                "Avoid cold beverages.",
                "Rest digestive system with light foods."
            ],
            "exercise": [
                "Complete rest during fever phase.",
                "Light stretching after recovery begins.",
                "Deep breathing exercises.",
                "Slow walking indoors.",
                "Avoid cardio until fully recovered.",
                "Maintain sleep schedule.",
                "Gentle yoga once strength returns.",
                "Avoid heavy lifting.",
                "Focus on mobility exercises.",
                "Increase movement gradually."
            ]
        },

        "Dengue": {
            "food": [
                "Drink coconut water frequently.",
                "Papaya leaf juice may help platelet count.",
                "Eat soft boiled foods only.",
                "Consume pomegranate for recovery.",
                "Hydration is the highest priority.",
                "Avoid spicy food.",
                "Oral rehydration salts recommended.",
                "Eat bananas for electrolytes.",
                "Include soups and broths.",
                "Avoid caffeine and alcohol.",
                "High fluid intake every 30 minutes.",
                "Avoid heavy meals."
            ],
            "exercise": [
                "Strict rest recommended.",
                "No physical exercise during illness.",
                "Avoid standing long periods.",
                "Resume walking slowly after recovery.",
                "Monitor fatigue levels closely.",
                "Avoid gym training.",
                "Light mobility only when safe.",
                "Prioritize sleep.",
                "Avoid cardiovascular strain.",
                "Gradual recovery movement."
            ]
        },

        "Typhoid": {
            "food": [
                "Eat boiled rice and soft foods.",
                "Avoid raw vegetables initially.",
                "Increase water intake.",
                "Banana and applesauce are safe options.",
                "High-calorie nutrition aids recovery.",
                "Eat small frequent meals.",
                "Avoid fried foods.",
                "Milk products in moderation.",
                "Soup and khichdi preferred.",
                "Use mild spices only.",
                "Focus on gut-friendly foods.",
                "Avoid street food."
            ],
            "exercise": [
                "Complete rest advised.",
                "No strenuous activity.",
                "Short walks after fever subsides.",
                "Stretching only during recovery.",
                "Avoid muscle fatigue.",
                "Increase activity slowly.",
                "Prioritize sleep recovery.",
                "Avoid intense workouts.",
                "Mobility exercises allowed.",
                "Do not overexert."
            ]
        },

        "Malaria": {
            "food": [
                "Increase fluid intake significantly.",
                "Eat iron-rich foods for recovery.",
                "Light soups help digestion.",
                "Eat fruits high in vitamin C.",
                "Avoid heavy oily meals.",
                "Take small frequent meals.",
                "Hydration prevents weakness.",
                "Include leafy vegetables.",
                "Eat protein-rich meals.",
                "Avoid alcohol completely."
            ],
            "exercise": [
                "Rest is essential.",
                "Avoid outdoor exertion.",
                "Light walking after recovery.",
                "Gentle stretching only.",
                "Avoid intense cardio.",
                "Gradual stamina rebuilding.",
                "Monitor fatigue carefully.",
                "Sleep 8+ hours daily.",
                "Avoid overheating.",
                "Slow mobility exercises."
            ]
        },

        "Pneumonia": {
            "food": [
                "Warm fluids help loosen mucus.",
                "Protein-rich diet for healing.",
                "Soups and broths recommended.",
                "Avoid cold beverages.",
                "Eat antioxidant-rich fruits.",
                "Stay hydrated constantly.",
                "Eat light meals frequently.",
                "Include garlic and turmeric.",
                "Avoid processed foods.",
                "Maintain calorie intake."
            ],
            "exercise": [
                "Breathing exercises daily.",
                "Short walking sessions.",
                "Avoid high intensity activity.",
                "Chest expansion exercises.",
                "Gradual activity increase.",
                "Monitor breathing rate.",
                "Avoid cold environments.",
                "Rest between activities.",
                "No heavy lifting.",
                "Slow recovery movements."
            ]
        },

        # DEFAULT fallback (for all others)
        "default": {
            "food": [
                "Maintain balanced nutrition.",
                "Stay hydrated at all times.",
                "Eat fresh fruits and vegetables.",
                "Avoid processed foods.",
                "Reduce sugar intake.",
                "Prefer home cooked meals.",
                "Include proteins in diet.",
                "Eat smaller frequent meals.",
                "Limit oily foods.",
                "Maintain electrolyte balance."
            ],
            "exercise": [
                "Light walking daily.",
                "Stretching exercises.",
                "Deep breathing practice.",
                "Maintain regular sleep.",
                "Avoid overexertion.",
                "Gradual physical activity.",
                "Focus on mobility.",
                "Monitor energy levels.",
                "Practice relaxation exercises.",
                "Consistency over intensity."
            ]
        }
    }

    return recommendations.get(disease, recommendations["default"])