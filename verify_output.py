import pandas as pd
import os

def verify_output():
    base_path = os.getcwd()
    expected_path = os.path.join(base_path, "Expected Output.xlsx")
    generated_path = os.path.join(base_path, "Output.xlsx")

    if not os.path.exists(generated_path):
        print("Output.xlsx not found!")
        return

    print("Loading files...")
    try:
        # Load expected output, skip first row if it's empty or header-less in a specific way
        # Based on previous dump, the headers were on row 2 (index 1)
        df_expected = pd.read_excel(expected_path, header=1) 
        df_generated = pd.read_excel(generated_path)

        print(f"Expected Shape: {df_expected.shape}")
        print(f"Generated Shape: {df_generated.shape}")

        # Check columns
        expected_cols = [c for c in df_expected.columns if "Unnamed" not in str(c)]
        generated_cols = [c for c in df_generated.columns if "Unnamed" not in str(c)]
        
        print(f"Expected Columns: {expected_cols}")
        print(f"Generated Columns: {generated_cols}")

        # Simple row count check
        if len(df_expected) == len(df_generated):
            print("Row counts match.")
        else:
            print(f"Row count mismatch: Expected {len(df_expected)}, Got {len(df_generated)}")

        # Check a few key values
        print("\n--- Sample Data Check ---")
        print("Expected Head:")
        print(df_expected[['Key', 'Value']].head().to_string())
        print("\nGenerated Head:")
        print(df_generated[['Key', 'Value']].head().to_string())

        # Find missing keys
        expected_keys = set(df_expected['Key'].dropna().astype(str).str.strip())
        generated_keys = set(df_generated['Key'].dropna().astype(str).str.strip())

        missing_keys = expected_keys - generated_keys
        extra_keys = generated_keys - expected_keys

        print("\n--- Mismatch Analysis ---")
        print(f"Missing Keys ({len(missing_keys)}):")
        for k in missing_keys:
            print(f"- {k}")
        
        print(f"\nExtra Keys ({len(extra_keys)}):")
        for k in extra_keys:
            print(f"- {k}")

    except Exception as e:
        print(f"Verification failed: {e}")

if __name__ == "__main__":
    verify_output()

