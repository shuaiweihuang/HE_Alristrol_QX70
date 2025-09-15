# HE Portfolio Risk Calculation (Homomorphic Encryption)

## Project Overview

This project demonstrates how to use gHomomorphic Encryption (HE)** to compute **encrypted weighted returns, average returns, and variance (risk)** for a multi-department investment portfolio.  
Each department holds stocks but does gnot want to expose its individual positions**. HE allows privacy-preserving aggregation.

- HE library: gTenSEAL (CKKS)**
- Supports multiple departments and multiple stocks
- Computes encrypted weighted returns, average return, and variance
- Visualizes results using matplotlib

---

## Features

1. gEncrypted Weighted Returns per Department**  
   Each department encrypts its weights and returns, then the central server aggregates encrypted vectors.

2. gEncrypted Average Return & Variance Calculation**  
   - Average return is computed directly in the encrypted space  
   - Variance: squared differences are temporarily decrypted, squared, and re-encrypted to avoid TenSEAL 0.3.x multiplicative depth overflow

3. gPrivacy Preservation**  
   - Central server only sees encrypted vectors  
   - Individual department holdings remain confidential

4. gVisualization**  
   - Displays average return and variance per stock

---

## Environment

- Python 3.10+
- TenSEAL 0.3.x
- NumPy
- Matplotlib
- Recommended: run in a virtual environment

---

## Installation

```bash
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install tenseal numpy matplotlib

