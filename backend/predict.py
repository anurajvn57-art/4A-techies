import pandas as pd

from train_model import get_trained_model

# Train once when Flask starts; also get feature metadata
model, internship_encoder, placement_encoder, FEATURE_COLUMNS, FEATURE_MEANS = get_trained_model()


def predict_placement(
    cgpa,
    internship,
    projects,
    aptitude,
    communication,
    ssc,
    hsc
):
    # Build a single-row input that matches the training features.
    # Start with training-set means and overwrite with available inputs.
    row = {col: FEATURE_MEANS.get(col, 0) for col in FEATURE_COLUMNS}

    # Direct mappings when present in the training features
    if "CGPA" in row:
        row["CGPA"] = cgpa

    if "Internship_Experience" in row:
        # encode using the fitted encoder
        row["Internship_Experience"] = internship_encoder.transform([internship])[0]

    # Projects column may be named differently in the dataset
    if "Projects_Completed" in row:
        row["Projects_Completed"] = projects
    elif "Projects" in row:
        row["Projects"] = projects

    # Map aptitude to a likely column name if available
    if "Aptitude_Test_Score" in row:
        row["Aptitude_Test_Score"] = aptitude
    elif "IQ" in row:
        row["IQ"] = aptitude
    elif "Prev_Sem_Result" in row:
        row["Prev_Sem_Result"] = aptitude

    if "Communication_Skills" in row:
        row["Communication_Skills"] = communication

    # SSC/HSC may not exist in the dataset; set if present
    if "SSC_Marks" in row:
        row["SSC_Marks"] = ssc
    if "HSC_Marks" in row:
        row["HSC_Marks"] = hsc

    # Create DataFrame with training feature order
    student = pd.DataFrame([row], columns=FEATURE_COLUMNS)

    # Predict and inverse-transform label
    prediction = model.predict(student)[0]
    prediction = placement_encoder.inverse_transform([prediction])[0]

    return prediction