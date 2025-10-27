import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import pandas as pd

st.set_page_config(page_title="Central Limit Theorem Explorer", layout="wide", page_icon="📊")

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f4788;
        text-align: center;
        margin-bottom: 1rem;
        font-weight: bold;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #2c5aa0;
        text-align: center;
        margin-bottom: 2rem;
    }
    .insight-box {
        background-color: #e8f4f8;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #2c5aa0;
        margin: 20px 0;
    }
    .stat-card {
        background-color: #f8f9fa;
        padding: 15px;
        border-radius: 8px;
        text-align: center;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<p class="main-header">📊 The Central Limit Theorem: A Visual Journey</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Exploring one of the most powerful concepts in statistics</p>', unsafe_allow_html=True)

# Sidebar for controls
st.sidebar.header("🎛️ Control Panel")

# Distribution selection
distribution_type = st.sidebar.selectbox(
    "Select Source Distribution",
    ["Exponential (Highly Skewed)", "Uniform (Flat)", "Beta (Bimodal)", "Chi-Square (Right-Skewed)"]
)

# Sample size and number of samples
sample_size = st.sidebar.slider("Sample Size (n)", min_value=2, max_value=100, value=30, step=1)
num_samples = st.sidebar.slider("Number of Samples", min_value=100, max_value=10000, value=1000, step=100)

# Generate data based on selection
np.random.seed(42)

if "Exponential" in distribution_type:
    population = np.random.exponential(scale=2.0, size=100000)
    dist_name = "Exponential"
    dist_params = "λ = 0.5"
elif "Uniform" in distribution_type:
    population = np.random.uniform(low=0, high=10, size=100000)
    dist_name = "Uniform"
    dist_params = "a = 0, b = 10"
elif "Beta" in distribution_type:
    population = np.random.beta(a=0.5, b=0.5, size=100000)
    dist_name = "Beta"
    dist_params = "α = 0.5, β = 0.5"
else:
    population = np.random.chisquare(df=2, size=100000)
    dist_name = "Chi-Square"
    dist_params = "df = 2"

# Generate sample means
sample_means = []
for _ in range(num_samples):
    sample = np.random.choice(population, size=sample_size, replace=True)
    sample_means.append(np.mean(sample))

sample_means = np.array(sample_means)

# Calculate statistics
pop_mean = np.mean(population)
pop_std = np.std(population)
sample_mean_avg = np.mean(sample_means)
sample_mean_std = np.std(sample_means)
theoretical_std = pop_std / np.sqrt(sample_size)

# Introduction
st.markdown("""
<div class="insight-box">
<h3>🔍 What is the Central Limit Theorem (CLT)?</h3>
<p>The Central Limit Theorem states that when you take many samples from <b>any</b> distribution and 
calculate their means, those means will follow a <b>normal (bell curve) distribution</b>, regardless 
of the original distribution's shape. This is one of the most important results in statistics!</p>
</div>
""", unsafe_allow_html=True)

# Main metrics
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="stat-card">
        <h4 style="color: #2c5aa0;">Population Mean</h4>
        <h2 style="color: #1f4788;">{pop_mean:.3f}</h2>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="stat-card">
        <h4 style="color: #2c5aa0;">Sample Means Avg</h4>
        <h2 style="color: #1f4788;">{sample_mean_avg:.3f}</h2>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="stat-card">
        <h4 style="color: #2c5aa0;">Theoretical SE</h4>
        <h2 style="color: #1f4788;">{theoretical_std:.3f}</h2>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="stat-card">
        <h4 style="color: #2c5aa0;">Observed SE</h4>
        <h2 style="color: #1f4788;">{sample_mean_std:.3f}</h2>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Main visualization
st.subheader("📈 The Transformation")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Left plot: Original distribution
axes[0].hist(population[:5000], bins=50, density=True, alpha=0.7, color='steelblue', edgecolor='black')
axes[0].axvline(pop_mean, color='red', linestyle='--', linewidth=2, label=f'Mean = {pop_mean:.2f}')
axes[0].set_xlabel('Value', fontsize=12, fontweight='bold')
axes[0].set_ylabel('Density', fontsize=12, fontweight='bold')
axes[0].set_title(f'Original {dist_name} Distribution\n({dist_params})', fontsize=13, fontweight='bold')
axes[0].legend()
axes[0].grid(True, alpha=0.3)

# Right plot: Distribution of sample means
axes[1].hist(sample_means, bins=50, density=True, alpha=0.7, color='coral', edgecolor='black', label='Sample Means')
# Overlay normal distribution
x = np.linspace(sample_means.min(), sample_means.max(), 100)
normal_curve = stats.norm.pdf(x, sample_mean_avg, sample_mean_std)
axes[1].plot(x, normal_curve, 'b-', linewidth=3, label='Normal Fit')
axes[1].axvline(sample_mean_avg, color='red', linestyle='--', linewidth=2, label=f'Mean = {sample_mean_avg:.2f}')
axes[1].set_xlabel('Sample Mean', fontsize=12, fontweight='bold')
axes[1].set_ylabel('Density', fontsize=12, fontweight='bold')
axes[1].set_title(f'Distribution of Sample Means\n(n={sample_size}, samples={num_samples})', 
                 fontsize=13, fontweight='bold')
axes[1].legend()
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
st.pyplot(fig)

# Normality test
st.markdown("---")
st.subheader("🧪 Statistical Validation")

col1, col2 = st.columns(2)

with col1:
    # Shapiro-Wilk test
    if len(sample_means) <= 5000:
        stat, p_value = stats.shapiro(sample_means)
        st.markdown(f"""
        <div class="insight-box">
        <h4>Shapiro-Wilk Normality Test</h4>
        <p><b>Test Statistic:</b> {stat:.6f}</p>
        <p><b>P-value:</b> {p_value:.6f}</p>
        <p><b>Result:</b> {'✅ Passes normality test (p > 0.05)' if p_value > 0.05 else '⚠️ Fails normality test (p < 0.05)'}</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.info("Sample size too large for Shapiro-Wilk test. Using visual inspection.")

with col2:
    # Standard error comparison
    error_pct = abs(theoretical_std - sample_mean_std) / theoretical_std * 100
    st.markdown(f"""
    <div class="insight-box">
    <h4>Standard Error Validation</h4>
    <p><b>Theoretical SE:</b> σ/√n = {theoretical_std:.4f}</p>
    <p><b>Observed SE:</b> {sample_mean_std:.4f}</p>
    <p><b>Difference:</b> {error_pct:.2f}%</p>
    <p><b>Result:</b> {'✅ Excellent agreement!' if error_pct < 5 else '⚠️ Check sample size'}</p>
    </div>
    """, unsafe_allow_html=True)

# Q-Q Plot
st.markdown("---")
st.subheader("📊 Q-Q Plot: Visual Normality Check")

fig2, ax = plt.subplots(figsize=(8, 6))
stats.probplot(sample_means, dist="norm", plot=ax)
ax.set_title('Q-Q Plot: Sample Means vs Normal Distribution', fontsize=14, fontweight='bold')
ax.grid(True, alpha=0.3)
st.pyplot(fig2)

st.markdown("""
<div class="insight-box">
<p><b>Interpretation:</b> If the points follow the red diagonal line closely, the sample means are 
normally distributed. This validates the Central Limit Theorem!</p>
</div>
""", unsafe_allow_html=True)

# Effect of sample size
st.markdown("---")
st.subheader("🎯 Interactive Insights")

with st.expander("💡 Why does this matter?"):
    st.markdown("""
    The Central Limit Theorem is powerful because:
    
    1. **Inference Made Easy**: It allows us to make probabilistic statements about population parameters 
       using sample data, even when we don't know the population distribution.
    
    2. **Foundation of Hypothesis Testing**: Most statistical tests (t-tests, ANOVA, regression) rely 
       on the CLT to work.
    
    3. **Real-World Applications**: Quality control, polling, A/B testing, medical research — all use the CLT.
    
    4. **Sample Size Planning**: Helps determine how many observations we need for reliable inference.
    
    **Key Takeaway**: No matter how weird your original distribution is (exponential, uniform, bimodal), 
    the distribution of sample means will look normal when n is large enough (typically n ≥ 30).
    """)

with st.expander("🔬 Try This Experiment"):
    st.markdown("""
    **Experiment with the controls on the left:**
    
    1. **Change the distribution type** to see how different starting shapes all converge to normal.
    2. **Decrease sample size (n)** below 10 and watch the distribution become less normal.
    3. **Increase sample size** to 50+ and see near-perfect normality.
    4. **Change number of samples** to see how it affects the smoothness of the distribution.
    
    **Notice how**:
    - The sample mean average ≈ population mean (unbiased estimator)
    - The observed SE ≈ theoretical SE (σ/√n)
    - More samples = smoother distribution
    - Larger n = tighter distribution (smaller SE)
    """)

# Summary statistics table
st.markdown("---")
st.subheader("📋 Detailed Statistics")

stats_df = pd.DataFrame({
    'Metric': [
        'Population Mean',
        'Population Std Dev',
        'Sample Mean Average',
        'Sample Mean Std Dev',
        'Theoretical Std Error',
        'Skewness (Population)',
        'Skewness (Sample Means)',
        'Kurtosis (Population)',
        'Kurtosis (Sample Means)'
    ],
    'Value': [
        f'{pop_mean:.4f}',
        f'{pop_std:.4f}',
        f'{sample_mean_avg:.4f}',
        f'{sample_mean_std:.4f}',
        f'{theoretical_std:.4f}',
        f'{stats.skew(population):.4f}',
        f'{stats.skew(sample_means):.4f}',
        f'{stats.kurtosis(population):.4f}',
        f'{stats.kurtosis(sample_means):.4f}'
    ]
})

st.dataframe(stats_df, use_container_width=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 20px;">
    <p><b>Central Limit Theorem Interactive Demo</b></p>
    <p>Created for Raptive Data Science Assignment | Prepared by: Febin</p>
    <p><i>"In the long run, we are all normally distributed." - Anonymous Statistician</i></p>
</div>
""", unsafe_allow_html=True)
