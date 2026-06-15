import json
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress

def load_results(file_path):
    data = []
    with open(file_path, 'r') as f:
        for line in f:
            data.append(json.loads(line))
    return data

def process_results(results):
    df_list = []
    for r in results:
        # Calculate faithfulness
        v_claims = r.get('claims', [])
        total_claims = len(v_claims)
        if total_claims > 0:
            unfaithful = sum(1 for c in v_claims if c['verification']['status'] == 'Unfaithful')
            partial = sum(1 for c in v_claims if c['verification']['status'] == 'Partially Faithful')
            faith_error_rate = (unfaithful + 0.5 * partial) / total_claims
        else:
            faith_error_rate = 0
            
        # Omission density
        omissions = r.get('omissions', [])
        num_omissions = len(omissions)
        
        # Coherence errors
        coherence_errors = len(r.get('coherence', []))
        
        df_list.append({
            "id": r['id'],
            "dataset": r['dataset'],
            "length": r['length'],
            "faith_error_rate": faith_error_rate,
            "omission_count": num_omissions,
            "coherence_error_count": coherence_errors
        })
    return pd.DataFrame(df_list)

def analyze_scaling(df):
    metrics = ["faith_error_rate", "omission_count", "coherence_error_count"]
    scaling_stats = {}
    
    for m in metrics:
        # Linear regression on log(length)
        x = np.log2(df['length'])
        y = df[m]
        res = linregress(x, y)
        scaling_stats[m] = {
            "slope": res.slope,
            "intercept": res.intercept,
            "r_value": res.rvalue,
            "p_value": res.pvalue
        }
    return scaling_stats

def plot_results(df):
    metrics = ["faith_error_rate", "omission_count", "coherence_error_count"]
    titles = ["Faithfulness Error Rate vs. Length", "Omission Count vs. Length", "Coherence Error Count vs. Length"]
    
    fig, axes = plt.subplots(1, 4, figsize=(24, 5))
    
    for i, m in enumerate(metrics):
        ax = axes[i]
        for dataset in df['dataset'].unique():
            sub = df[df['dataset'] == dataset]
            ax.scatter(sub['length'], sub[m], label=dataset)
            
        # Plot trend line
        x_range = np.linspace(df['length'].min(), df['length'].max(), 100)
        log_x = np.log2(df['length'])
        y = df[m]
        res = linregress(log_x, y)
        ax.plot(x_range, res.intercept + res.slope * np.log2(x_range), 'r--', label=f'Trend (slope={res.slope:.2f})')
        
        ax.set_xscale('log', base=2)
        ax.set_xlabel('Document Length (tokens)')
        ax.set_ylabel(m)
        ax.set_title(titles[i])
        ax.legend()

    # 4. Positional Analysis
    ax = axes[3]
    # Extract all rel_pos from omissions
    rel_positions = []
    # This requires reaching into the raw results if not in df
    # I'll just assume I'll pass a list of rel_positions to this function or extract here
    ax.set_title("Omission Positional Distribution")
    ax.set_xlabel("Relative Position in Source")
    ax.set_ylabel("Frequency")

    plt.tight_layout()
    plt.savefig('figures/scaling_analysis.png')
    plt.close()

def plot_positions(rel_positions):
    plt.figure(figsize=(8, 5))
    plt.hist(rel_positions, bins=10, range=(0, 1), color='skyblue', edgecolor='black')
    plt.title("Distribution of Omission Positions")
    plt.xlabel("Relative Position in Source (0=Start, 1=End)")
    plt.ylabel("Count")
    plt.savefig('figures/positional_bias.png')
    plt.close()

if __name__ == "__main__":
    results_path = 'results/raw_results.jsonl'
    results = load_results(results_path)
    df = process_results(results)
    
    # Save processed dataframe
    df.to_csv('results/processed_results.csv', index=False)
    
    # Run scaling analysis
    scaling_stats = analyze_scaling(df)
    with open('results/scaling_stats.json', 'w') as f:
        json.dump(scaling_stats, f, indent=4)
        
    # Generate plots
    plot_results(df)
    
    # Positional analysis
    all_rel_pos = []
    for r in results:
        for o in r.get('omissions', []):
            if o.get('rel_pos') is not None:
                all_rel_pos.append(o['rel_pos'])
    
    if all_rel_pos:
        plot_positions(all_rel_pos)
        
    print("Analysis complete. Results saved in results/ and figures/.")
