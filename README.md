# VAR Calculator

## Description

This project is a simple Python-based tool for calculating Value at Risk (VaR), a widely used risk management metric in finance.

It estimates potential losses of a portfolio based on historical price movements of underlying assets.

## Methods Implemented

The project includes three common VaR calculation methods:

* **Historical Simulation**

  * Uses past asset price changes to estimate future risk
* **Parametric Method (Variance-Covariance)**

  * Assumes returns follow a normal distribution
* **Monte Carlo Simulation**

  * Generates simulated price paths to estimate risk

## Input

* Historical price changes of underlying assets (e.g., CSV or time series data)

## Output

* Estimated VaR values based on different methods
* Comparative results across methods

## Usage

1. Prepare input data (historical price changes)
2. Run the main Python script
3. View calculated VaR results

## Notes

* This is a simple implementation for learning purposes
* It demonstrates core concepts in financial risk management
* Not intended for production use
