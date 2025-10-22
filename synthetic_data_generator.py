import pandas as pd
from faker import Faker
import random

def generate_synthetic_data(
    num_rows,
    categorical_columns,
    numerical_ranges,
    seed=None
):
    """
    Generate synthetic data based on provided categorical values and numerical ranges.
    
    Parameters:
    -----------
    num_rows : int
        Number of rows to generate
    categorical_columns : dict
        Dictionary with column names as keys and list of possible values as values
        Example: {'gender': ['M', 'F'], 'city': ['New York', 'London', 'Tokyo']}
    numerical_ranges : dict
        Dictionary with column names as keys and (min, max) tuples as values
        Example: {'age': (18, 80), 'salary': (30000, 120000)}
    seed : int, optional
        Random seed for reproducibility
    
    Returns:
    --------
    pandas.DataFrame
        Generated synthetic dataset
    """
    
    if seed is not None:
        random.seed(seed)
        
    fake = Faker()
    Faker.seed(seed)
    
    data = {}
    
    # Generate categorical data
    for col, values in categorical_columns.items():
        data[col] = [random.choice(values) for _ in range(num_rows)]
    
    # Generate numerical data
    for col, (min_val, max_val) in numerical_ranges.items():
        if isinstance(min_val, int) and isinstance(max_val, int):
            data[col] = [random.randint(min_val, max_val) for _ in range(num_rows)]
        else:
            data[col] = [random.uniform(min_val, max_val) for _ in range(num_rows)]
    
    return pd.DataFrame(data)

# Example usage
if __name__ == "__main__":
    # Example categorical columns
    categories = {
        'department': ['Sales', 'IT', 'HR', 'Finance', 'Marketing'],
        'location': ['New York', 'London', 'Tokyo', 'Paris', 'Singapore'],
        'employment_status': ['Full-time', 'Part-time', 'Contract']
    }
    
    # Example numerical ranges
    numerics = {
        'age': (22, 65),
        'years_experience': (0, 40),
        'salary': (35000, 150000),
        'performance_score': (1.0, 5.0)
    }
    
    # Generate sample dataset
    df = generate_synthetic_data(
        num_rows=100,
        categorical_columns=categories,
        numerical_ranges=numerics,
        seed=42  # for reproducibility
    )
    
    # Display first few rows and basic statistics
    print("\nFirst few rows of the generated dataset:")
    print(df.head())
    
    print("\nBasic statistics of numerical columns:")
    print(df.describe())
    
    # Save to CSV (optional)
    df.to_csv('synthetic_data.csv', index=False)
    print("\nData saved to 'synthetic_data.csv'")