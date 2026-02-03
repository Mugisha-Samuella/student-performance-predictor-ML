import pandas as pd
from performance.models import StudentPerformance

def run():
    """Load student performance data from CSV into the database.
    
    Includes consistency_score column which measures how well
    a student's effort aligns with their previous achievement.
    Consistency ranges from 0-100, where higher values indicate
    more predictable and aligned performance patterns.
    """
    df = pd.read_csv('dataset.csv')

    for _, row in df.iterrows():
        StudentPerformance.objects.create(
            hours_studied = row['Hours Studied'],
            previous_scores = row['Previous Scores'],
            extracurricular = row['Extracurricular Activities'] == 'Yes',
            sleep_hours = row['Sleep Hours'],
            sample_papers = row['Sample Question Papers Practiced'],
            performance_index = row['Performance Index'],
            consistency_score = row.get('Consistency Score', 50.0)  # Default if not present
        )