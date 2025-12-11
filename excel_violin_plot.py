import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from scipy import stats
from sklearn.preprocessing import StandardScaler
import sys
import os

def analyze_excel_and_plot_violin(file_path, columns=None, figsize=(12, 6), save_path=None):
    """
    Analyze an Excel file and create violin plots for specified columns.
    
    Parameters:
    -----------
    file_path : str
        Path to the Excel file
    columns : list or None
        List of column names to plot. If None, plots all numeric columns.
    figsize : tuple
        Figure size (width, height)
    save_path : str or None
        Path to save the plot. If None, displays the plot.
    """
    # Read Excel file
    try:
        df = pd.read_excel(file_path)
        print(f"Successfully loaded Excel file: {file_path}")
        print(f"Shape: {df.shape}")
        print(f"\nColumns: {list(df.columns)}")
        print(f"\nFirst few rows:")
        print(df.head())
    except Exception as e:
        print(f"Error reading Excel file: {e}")
        return None
    
    # Select columns to plot
    if columns is None:
        # Select all numeric columns
        numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
        if len(numeric_cols) == 0:
            print("No numeric columns found in the Excel file.")
            return None
        columns = numeric_cols
        print(f"\nPlotting all numeric columns: {columns}")
    else:
        # Check if specified columns exist
        missing_cols = [col for col in columns if col not in df.columns]
        if missing_cols:
            print(f"Warning: Columns not found: {missing_cols}")
            columns = [col for col in columns if col in df.columns]
        if len(columns) == 0:
            print("No valid columns to plot.")
            return None
    
    # Filter to numeric columns only
    columns = [col for col in columns if pd.api.types.is_numeric_dtype(df[col])]
    
    if len(columns) == 0:
        print("No numeric columns selected for plotting.")
        return None
    
    # Prepare data for plotting
    plot_data = []
    for col in columns:
        values = df[col].dropna()
        plot_data.append({
            'Column': col,
            'Values': values
        })
    
    # Create violin plots
    fig, axes = plt.subplots(1, len(columns), figsize=figsize)
    
    # If only one column, axes is not a list
    if len(columns) == 1:
        axes = [axes]
    
    for idx, col in enumerate(columns):
        data = df[col].dropna()
        
        # Create violin plot
        parts = axes[idx].violinplot([data], positions=[0], showmeans=True, showmedians=True)
        
        # Customize violin plot colors
        for pc in parts['bodies']:
            pc.set_facecolor('#66b3ff')
            pc.set_alpha(0.7)
        
        # Customize other elements
        parts['cmeans'].set_color('red')
        parts['cmeans'].set_linewidth(2)
        parts['cmedians'].set_color('green')
        parts['cmedians'].set_linewidth(2)
        
        axes[idx].set_title(f'{col}\n(n={len(data)})', fontsize=10, fontweight='bold')
        axes[idx].set_ylabel('Value', fontsize=9)
        axes[idx].set_xticks([0])
        axes[idx].set_xticklabels([''])
        axes[idx].grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    
    # Save or display
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"\nPlot saved to: {save_path}")
    else:
        plt.show()
    
    return df, fig


def analyze_excel_and_plot_violin_seaborn(file_path, x_column=None, y_column=None, 
                                          hue_column=None, columns=None, figsize=(12, 6), 
                                          save_path=None):
    """
    Analyze an Excel file and create violin plots using seaborn (more advanced).
    
    Parameters:
    -----------
    file_path : str
        Path to the Excel file
    x_column : str or None
        Column name for x-axis (categorical). If None, uses index.
    y_column : str or None
        Column name for y-axis (numeric). Required if x_column is specified.
    hue_column : str or None
        Column name for grouping (categorical). Optional.
    columns : list or None
        List of numeric column names to plot individually. Used if x_column is None.
    figsize : tuple
        Figure size (width, height)
    save_path : str or None
        Path to save the plot. If None, displays the plot.
    """
    # Read Excel file
    try:
        df = pd.read_excel(file_path)
        print(f"Successfully loaded Excel file: {file_path}")
        print(f"Shape: {df.shape}")
        print(f"\nColumns: {list(df.columns)}")
        print(f"\nFirst few rows:")
        print(df.head())
    except Exception as e:
        print(f"Error reading Excel file: {e}")
        return None
    
    # Set style
    sns.set_style("whitegrid")
    plt.rcParams['figure.dpi'] = 100
    
    # Case 1: x_column and y_column specified (grouped violin plot)
    if x_column is not None and y_column is not None:
        if x_column not in df.columns or y_column not in df.columns:
            print(f"Error: Columns '{x_column}' or '{y_column}' not found.")
            return None
        
        fig, ax = plt.subplots(figsize=figsize)
        
        if hue_column and hue_column in df.columns:
            sns.violinplot(data=df, x=x_column, y=y_column, hue=hue_column, ax=ax)
        else:
            sns.violinplot(data=df, x=x_column, y=y_column, ax=ax)
        
        ax.set_title(f'Violin Plot: {y_column} by {x_column}', fontsize=14, fontweight='bold')
        ax.set_xlabel(x_column, fontsize=12)
        ax.set_ylabel(y_column, fontsize=12)
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
    
    # Case 2: Plot multiple numeric columns
    else:
        if columns is None:
            columns = df.select_dtypes(include=['number']).columns.tolist()
            if len(columns) == 0:
                print("No numeric columns found in the Excel file.")
                return None
        
        # Filter to numeric columns only
        columns = [col for col in columns if col in df.columns and pd.api.types.is_numeric_dtype(df[col])]
        
        if len(columns) == 0:
            print("No numeric columns selected for plotting.")
            return None
        
        # Prepare data in long format for seaborn
        plot_df = df[columns].melt(var_name='Column', value_name='Value')
        plot_df = plot_df.dropna()
        
        fig, ax = plt.subplots(figsize=figsize)
        sns.violinplot(data=plot_df, x='Column', y='Value', ax=ax)
        ax.set_title('Violin Plots for Numeric Columns', fontsize=14, fontweight='bold')
        ax.set_xlabel('Column', fontsize=12)
        ax.set_ylabel('Value', fontsize=12)
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
    
    # Save or display
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"\nPlot saved to: {save_path}")
    else:
        plt.show()
    
    return df, fig


def statistical_analysis(df, columns=None):
    """
    Perform comprehensive statistical analysis on numeric columns.
    
    Parameters:
    -----------
    df : pandas.DataFrame
        DataFrame to analyze
    columns : list or None
        List of column names to analyze. If None, analyzes all numeric columns.
    
    Returns:
    --------
    dict : Dictionary containing statistical results
    """
    if columns is None:
        columns = df.select_dtypes(include=['number']).columns.tolist()
    
    results = {}
    
    for col in columns:
        if col not in df.columns or not pd.api.types.is_numeric_dtype(df[col]):
            continue
        
        data = df[col].dropna()
        if len(data) == 0:
            continue
        
        col_stats = {
            'count': len(data),
            'mean': np.mean(data),
            'median': np.median(data),
            'std': np.std(data),
            'variance': np.var(data),
            'min': np.min(data),
            'max': np.max(data),
            'q25': np.percentile(data, 25),
            'q75': np.percentile(data, 75),
            'iqr': np.percentile(data, 75) - np.percentile(data, 25),
            'skewness': stats.skew(data),
            'kurtosis': stats.kurtosis(data),
        }
        
        # Normality test (Shapiro-Wilk for small samples, otherwise Kolmogorov-Smirnov)
        if len(data) <= 5000:
            try:
                stat, p_value = stats.shapiro(data)
                col_stats['normality_test'] = 'Shapiro-Wilk'
                col_stats['normality_statistic'] = stat
                col_stats['normality_p_value'] = p_value
                col_stats['is_normal'] = p_value > 0.05
            except:
                col_stats['normality_test'] = 'N/A'
        else:
            stat, p_value = stats.kstest(data, 'norm', args=(np.mean(data), np.std(data)))
            col_stats['normality_test'] = 'Kolmogorov-Smirnov'
            col_stats['normality_statistic'] = stat
            col_stats['normality_p_value'] = p_value
            col_stats['is_normal'] = p_value > 0.05
        
        results[col] = col_stats
    
    return results


def print_statistical_summary(stat_results):
    """
    Print a formatted statistical summary.
    
    Parameters:
    -----------
    stat_results : dict
        Dictionary returned from statistical_analysis()
    """
    print("\n" + "=" * 80)
    print("STATISTICAL ANALYSIS SUMMARY")
    print("=" * 80)
    
    for col, stats_dict in stat_results.items():
        print(f"\n{'─' * 80}")
        print(f"Column: {col}")
        print(f"{'─' * 80}")
        print(f"Count:              {stats_dict['count']:>10}")
        print(f"Mean:               {stats_dict['mean']:>10.4f}")
        print(f"Median:             {stats_dict['median']:>10.4f}")
        print(f"Std Deviation:      {stats_dict['std']:>10.4f}")
        print(f"Variance:           {stats_dict['variance']:>10.4f}")
        print(f"Min:                {stats_dict['min']:>10.4f}")
        print(f"Max:                {stats_dict['max']:>10.4f}")
        print(f"25th Percentile:    {stats_dict['q25']:>10.4f}")
        print(f"75th Percentile:    {stats_dict['q75']:>10.4f}")
        print(f"IQR:                {stats_dict['iqr']:>10.4f}")
        print(f"Skewness:           {stats_dict['skewness']:>10.4f}")
        print(f"Kurtosis:           {stats_dict['kurtosis']:>10.4f}")
        
        if 'normality_test' in stats_dict and stats_dict['normality_test'] != 'N/A':
            print(f"\nNormality Test ({stats_dict['normality_test']}):")
            print(f"  Statistic:        {stats_dict['normality_statistic']:>10.4f}")
            print(f"  p-value:          {stats_dict['normality_p_value']:>10.4f}")
            print(f"  Normal dist?:     {stats_dict['is_normal']:>10}")


def compare_groups_statistical(df, group_column, value_column):
    """
    Perform statistical comparison between groups.
    
    Parameters:
    -----------
    df : pandas.DataFrame
        DataFrame containing the data
    group_column : str
        Column name for grouping (categorical)
    value_column : str
        Column name for values to compare (numeric)
    
    Returns:
    --------
    dict : Dictionary containing comparison results
    """
    if group_column not in df.columns or value_column not in df.columns:
        print(f"Error: Columns '{group_column}' or '{value_column}' not found.")
        return None
    
    groups = df.groupby(group_column)[value_column].apply(lambda x: x.dropna().values)
    
    if len(groups) < 2:
        print("Error: Need at least 2 groups for comparison.")
        return None
    
    results = {
        'groups': list(groups.keys()),
        'group_stats': {},
        'comparisons': {}
    }
    
    # Calculate statistics for each group
    for group_name, group_data in groups.items():
        results['group_stats'][group_name] = {
            'count': len(group_data),
            'mean': np.mean(group_data),
            'median': np.median(group_data),
            'std': np.std(group_data)
        }
    
    # Perform pairwise comparisons (t-tests or Mann-Whitney U)
    group_names = list(groups.keys())
    for i in range(len(group_names)):
        for j in range(i + 1, len(group_names)):
            group1_name = group_names[i]
            group2_name = group_names[j]
            group1_data = groups[group1_name]
            group2_data = groups[group2_name]
            
            # Check normality for both groups
            _, p1 = stats.shapiro(group1_data) if len(group1_data) <= 5000 else (None, 0.05)
            _, p2 = stats.shapiro(group2_data) if len(group2_data) <= 5000 else (None, 0.05)
            
            # Use parametric test if both groups are normal, otherwise non-parametric
            if p1 > 0.05 and p2 > 0.05:
                stat, p_value = stats.ttest_ind(group1_data, group2_data)
                test_name = 't-test'
            else:
                stat, p_value = stats.mannwhitneyu(group1_data, group2_data, alternative='two-sided')
                test_name = 'Mann-Whitney U'
            
            comparison_key = f"{group1_name} vs {group2_name}"
            results['comparisons'][comparison_key] = {
                'test': test_name,
                'statistic': stat,
                'p_value': p_value,
                'significant': p_value < 0.05
            }
    
    return results


def print_comparison_summary(comparison_results):
    """
    Print formatted comparison results.
    
    Parameters:
    -----------
    comparison_results : dict
        Dictionary returned from compare_groups_statistical()
    """
    print("\n" + "=" * 80)
    print("GROUP COMPARISON ANALYSIS")
    print("=" * 80)
    
    print("\nGroup Statistics:")
    print(f"{'Group':<20} {'Count':>10} {'Mean':>12} {'Median':>12} {'Std':>12}")
    print("-" * 80)
    for group_name, stats_dict in comparison_results['group_stats'].items():
        print(f"{group_name:<20} {stats_dict['count']:>10} {stats_dict['mean']:>12.4f} "
              f"{stats_dict['median']:>12.4f} {stats_dict['std']:>12.4f}")
    
    print("\n\nPairwise Comparisons:")
    print(f"{'Comparison':<40} {'Test':<20} {'Statistic':>12} {'p-value':>12} {'Significant':>12}")
    print("-" * 80)
    for comp_name, comp_dict in comparison_results['comparisons'].items():
        sig = "Yes" if comp_dict['significant'] else "No"
        print(f"{comp_name:<40} {comp_dict['test']:<20} {comp_dict['statistic']:>12.4f} "
              f"{comp_dict['p_value']:>12.4f} {sig:>12}")


if __name__ == "__main__":
    # Example usage
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
    else:
        # Default: look for common Excel file names in current directory
        excel_files = [f for f in os.listdir('.') if f.endswith(('.xlsx', '.xls'))]
        if excel_files:
            file_path = excel_files[0]
            print(f"Using Excel file: {file_path}")
        else:
            print("Usage: python excel_violin_plot.py <excel_file_path>")
            print("\nOr place an Excel file (.xlsx or .xls) in the current directory.")
            sys.exit(1)
    
    # Check if file exists
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' not found.")
        sys.exit(1)
    
    print("=" * 60)
    print("Excel File Analysis with Violin Plots")
    print("=" * 60)
    
    # Method 1: Using matplotlib (basic violin plots)
    print("\n--- Method 1: Basic Violin Plots (matplotlib) ---")
    df1, fig1 = analyze_excel_and_plot_violin(
        file_path, 
        columns=None,  # Plot all numeric columns
        save_path='violin_plot_basic.png'
    )
    
    # Method 2: Using seaborn (more advanced, better looking)
    print("\n--- Method 2: Advanced Violin Plots (seaborn) ---")
    df2, fig2 = analyze_excel_and_plot_violin_seaborn(
        file_path,
        columns=None,  # Plot all numeric columns
        save_path='violin_plot_seaborn.png'
    )
    
    # Statistical Analysis
    if df2 is not None:
        print("\n--- Statistical Analysis ---")
        stat_results = statistical_analysis(df2)
        if stat_results:
            print_statistical_summary(stat_results)
            
            # Save statistical summary to CSV
            summary_df = pd.DataFrame(stat_results).T
            summary_df.to_csv('statistical_summary.csv')
            print(f"\nStatistical summary saved to: statistical_summary.csv")
    
    print("\n" + "=" * 60)
    print("Analysis complete!")
    print("=" * 60)


