
# ==========================================
# EXPLAINABLE AI - LOCAL SENSITIVITY ANALYSIS
# ==========================================

def explain_prediction(model, input_data, prediction):

    if not hasattr(model, "predict_proba"):

        return []


    # Identify predicted career class
    classes = list(model.classes_)

    if prediction not in classes:

        return []

    class_index = classes.index(prediction)


    # Original prediction probability
    original_probability = float(

        model.predict_proba(input_data)[0][class_index]

    ) * 100


    explanations = []


    # Analyze each input feature
    for feature in input_data.columns:

        current = int(input_data.iloc[0][feature])

        lower_rating = None

        higher_rating = None

        lower_change = None

        higher_change = None

        changes = []


        # Test a one-point decrease
        if current > 1:

            lower_rating = current - 1

            modified_input = input_data.copy()

            modified_input.at[
                modified_input.index[0],
                feature
            ] = lower_rating

            lower_probability = float(

                model.predict_proba(
                    modified_input
                )[0][class_index]

            ) * 100

            change = lower_probability - original_probability

            lower_change = round(change, 2)

            changes.append(abs(change))


        # Test a one-point increase
        if current < 5:

            higher_rating = current + 1

            modified_input = input_data.copy()

            modified_input.at[
                modified_input.index[0],
                feature
            ] = higher_rating

            higher_probability = float(

                model.predict_proba(
                    modified_input
                )[0][class_index]

            ) * 100

            change = higher_probability - original_probability

            higher_change = round(change, 2)

            changes.append(abs(change))


        # Calculate local prediction sensitivity
        sensitivity = max(changes, default=0)


        explanations.append({

            "skill": feature.replace("_", " ").title(),

            "current": current,

            "original_probability": round(
                original_probability, 2
            ),

            "lower_rating": lower_rating,

            "lower_change": lower_change,

            "higher_rating": higher_rating,

            "higher_change": higher_change,

            "sensitivity": round(sensitivity, 2)

        })


    # Rank features by their local sensitivity
    explanations.sort(

        key=lambda item: item["sensitivity"],

        reverse=True

    )

    # Return the three most sensitive input features
    return explanations[:3]
