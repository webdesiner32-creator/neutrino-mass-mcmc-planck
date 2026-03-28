# Cosmological Constraints on Neutrino Mass ($\sum m_\nu$)

### Project Overview
This repository contains a reproduction of the cosmological constraints on the sum of neutrino masses using **Planck 2018** Cosmic Microwave Background (CMB) data. The analysis was performed using a Bayesian Markov Chain Monte Carlo (MCMC) sampler on local Apple Silicon hardware.

### Final Scientific Results
Based on **168,249** samples and achieving high convergence ($R-1 = 0.009$):

- **Sum of Neutrino Masses ($\sum m_\nu$):** $< 0.229$ eV (at 95% CL)
- **Hubble Constant ($H_0$):** $66.1^{+1.3}_{-1.0}$ km/s/Mpc
- **Status:** The results are in excellent agreement with the $\Lambda$CDM model and the official Planck Collaboration releases.

---

### Methodology & Tools
- **Framework:** [Cobaya](https://cobaya.readthedocs.io/) (Code for Bayesian Analysis)
- **Theory Engine:** [CAMB](https://camb.info/) (Code for Anisotropies in the Microwave Background)
- **Likelihoods:** `planck_2018_highl_plik.TTTEEE`, `planck_2018_lowl.TT`, and `planck_2018_lowl.EE`
- **Hardware:** MacBook Pro (M-series chip), ~8 hours of continuous MCMC sampling
- **Sampling:** Metropolis-Hastings MCMC

---

### Repository Structure
* `planck_neutrino_analysis.yaml`: Main configuration file with priors and likelihood settings.
* `final_viz.py`: Python script for posterior analysis and triangle plot generation.
* `THE_ANSWER.png`: Final posterior distribution and parameter correlations.

### How to Reproduce
1. **Install dependencies:**
   ```bash
   pip install cobaya getdist camb

2. Install Planck 2018 data:

Bash
cobaya-install cosmo -p planck_2018_highl_plik

3. Run the sampler:

Bash
cobaya-run planck_neutrino_analysis.yaml
