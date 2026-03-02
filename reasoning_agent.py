def clinical_reasoning(symptoms, prediction, confidence):

    reasoning_steps = []

    reasoning_steps.append(
        f"Primary prediction based on symptom embedding: {prediction}"
    )

    # symptom-based logic (doctor-style thinking)

    if "fever" in symptoms:
        reasoning_steps.append(
            "Detected fever → possible infection category."
        )

    if "rash" in symptoms:
        reasoning_steps.append(
            "Rash detected → viral or vector-borne disease likely."
        )

    if "cough" in symptoms:
        reasoning_steps.append(
            "Respiratory symptoms detected."
        )

    if "stomach" in symptoms or "vomiting" in symptoms:
        reasoning_steps.append(
            "Gastrointestinal involvement observed."
        )

    # confidence interpretation
    if confidence > 0.75:
        severity = "High confidence diagnosis"
    elif confidence > 0.5:
        severity = "Moderate confidence, monitor closely"
    else:
        severity = "Low confidence — differential diagnosis required"

    reasoning_steps.append(severity)

    return reasoning_steps