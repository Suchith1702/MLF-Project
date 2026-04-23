#!/usr/bin/env python3
"""
Run the XAI-Enhanced Fraud Detection notebook end-to-end
Usage: python run_notebook.py
"""

import sys
import subprocess
import os
from pathlib import Path

def main():
    notebook_path = Path("d:/XAI_Project/fraud_detection_xai.ipynb")
    
    print("=" * 80)
    print("XAI-ENHANCED FRAUD DETECTION - NOTEBOOK EXECUTION")
    print("=" * 80)
    
    # Check if notebook exists
    if not notebook_path.exists():
        print(f"❌ ERROR: Notebook not found at {notebook_path}")
        sys.exit(1)
    
    print(f"\n📔 Notebook: {notebook_path}")
    print(f"📊 Dataset: d:/XAI_Project/Paysim.csv")
    
    # Check if dataset exists
    dataset_path = Path("d:/XAI_Project/Paysim.csv")
    if not dataset_path.exists():
        print(f"\n⚠️  WARNING: Dataset not found at {dataset_path}")
        print("   Download from: https://www.kaggle.com/ealaxi/paysim1")
        response = input("   Continue anyway? (y/n): ")
        if response.lower() != 'y':
            sys.exit(1)
    
    print("\n" + "=" * 80)
    print("EXECUTION PLAN")
    print("=" * 80)
    print("""
Phase 1: Data Preparation (5 min)
  ✓ Load 6.3M transactions
  ✓ Analyze fraud distribution
  ✓ Preprocess & split data
  ✓ Apply SMOTE balancing

Phase 2: Model Training (10 min)
  ✓ Build & train Autoencoder
  ✓ Extract 16-dimensional features
  ✓ Train Random Forest (best model)
  ✓ Tune decision threshold

Phase 3: Explainability (10 min)
  ✓ Calculate SHAP values (500 samples)
  ✓ Generate global importance plots
  ✓ Local explanations (fraud & legitimate)
  ✓ LIME explanations (comparison)

Phase 4: Novel Contributions (10 min)
  ✓ Reconstruction error analysis
  ✓ Train Logistic Regression (runner-up)
  ✓ SHAP-LIME consistency (correlation)
  ✓ Temporal feature drift study

TOTAL TIME: ~35 minutes
    """)
    
    response = input("Ready to proceed? (y/n): ")
    if response.lower() != 'y':
        print("Execution cancelled.")
        sys.exit(0)
    
    print("\n" + "=" * 80)
    print("STARTING NOTEBOOK EXECUTION...")
    print("=" * 80 + "\n")
    
    # Execute notebook
    try:
        cmd = [
            "jupyter", "nbconvert",
            "--to", "notebook",
            "--execute",
            "--ExecutePreprocessor.timeout=3600",
            str(notebook_path)
        ]
        
        result = subprocess.run(cmd, capture_output=False, text=True)
        
        if result.returncode == 0:
            print("\n" + "=" * 80)
            print("✅ EXECUTION COMPLETE!")
            print("=" * 80)
            print("\n📊 Generated outputs:")
            
            output_files = [
                "shap_global_importance.png",
                "shap_beeswarm.png",
                "shap_local_fraud.png",
                "shap_local_legit.png",
                "lime_local_fraud.png",
                "lime_local_legit.png",
                "reconstruction_error_analysis.png",
                "shap_lime_consistency.png",
                "feature_importance_drift_heatmap.png",
                "feature_importance_drift_lines.png",
            ]
            
            for i, filename in enumerate(output_files, 1):
                filepath = Path("d:/XAI_Project") / filename
                status = "✓" if filepath.exists() else "⏳"
                print(f"   {status} {i:2d}. {filename}")
            
            print("\n📝 Next steps:")
            print("   1. Review generated figures in d:/XAI_Project/")
            print("   2. Check accuracy/F1 values in cell 22 output")
            print("   3. Fill in RESEARCH_PAPER_OUTLINE.md with actual values")
            print("   4. Write final research paper")
            print("\n📚 Resources:")
            print("   - Paper template: RESEARCH_PAPER_OUTLINE.md")
            print("   - Full guide: README.md")
            
        else:
            print("\n" + "=" * 80)
            print("❌ EXECUTION FAILED")
            print("=" * 80)
            print("\nTroubleshooting:")
            print("  1. Check if all packages are installed:")
            print("     pip install numpy pandas matplotlib seaborn scikit-learn tensorflow imbalanced-learn shap lime")
            print("  2. Verify Paysim.csv is in d:/XAI_Project/")
            print("  3. Ensure sufficient RAM (8GB+ recommended)")
            print("  4. Check for errors in notebook cells")
            sys.exit(1)
    
    except FileNotFoundError:
        print("❌ Error: Jupyter not found. Install with:")
        print("   pip install jupyter")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
