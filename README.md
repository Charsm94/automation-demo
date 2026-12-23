# Automation Demo - Daily Sales Report

This automation reads a shop's orders file and generates a daily sales report automatically.

No more manual copy-paste in Excel. Just run one command.

## What it does
- Reads `orders.csv`
- Calculates total sales for the day
- Finds the best-selling product
- Generates a clean `report.txt` automatically

## How to run it
1. Copy `.env.example` to `.env` and add your own settings
2. Run this command:
```bash
python report.py
