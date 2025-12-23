import pandas as pd
import os
import re

def filter_vina_results(min_affinity=-15.0, max_affinity=-6.0):
    # Automatically finds the folder where the script is located
    current_dir = os.path.dirname(os.path.abspath(__file__))
    input_file = os.path.join(current_dir, 'raw_scores.txt')
    output_file = os.path.join(current_dir, 'filtered_screening_results.csv')

    print("--- Vina Screening Filter Initialized ---")

    if not os.path.exists(input_file):
        print(f"ERROR: 'raw_scores.txt' not found in {current_dir}")
        print("Please run: findstr /s 'REMARK VINA RESULT' *.pdbqt > raw_scores.txt first.")
        return

    results = []
    with open(input_file, 'r') as f:
        for line in f:
            # Flexible regex for standard Vina output
            match = re.search(r'(.+?\.pdbqt):REMARK VINA RESULT:\s+([-+]?\d*\.\d+|\d+)', line)
            if match:
                results.append([match.group(1), float(match.group(2))])

    if results:
        df = pd.DataFrame(results, columns=['Ligand_ID', 'Binding_Affinity'])
        
        # Keep only the best pose per ligand
        df = df.sort_values('Binding_Affinity').groupby('Ligand_ID').first().reset_index()
        
        # Apply scientific filters (-6 to -15 range)
        df_filtered = df[(df['Binding_Affinity'] <= max_affinity) & 
                         (df['Binding_Affinity'] >= min_affinity)]
        
        df_filtered.sort_values('Binding_Affinity').to_csv(output_file, index=False)
        
        print(f"SUCCESS: Processed {len(df)} unique compounds.")
        print(f"FILTERED: {len(df_filtered)} leads saved to {output_file}")
    else:
        print("ERROR: No valid scores found in raw_scores.txt.")

if __name__ == "__main__":
    filter_vina_results()