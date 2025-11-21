# Financial Calculator CLI

A robust Python command-line utility designed to help users perform essential financial calculations. This tool handles two primary functions: determining the future value of an investment based on interest type, and calculating monthly repayments for a home loan (bond).

## Features

* **Investment Calculator:**
    * Calculates potential returns on a deposit.
    * Supports **Simple Interest**: A = P(1 + r * t)
    * Supports **Compound Interest**: A = P(1 + r)^t
* **Bond Calculator:**
    * Calculates the monthly repayment amount for a home loan.
    * Uses the standard amortization formula.

## Prerequisites

* Python 3.x

## Installation

1.  **Download the Script:**
    * Click the green **<> Code** button at the top of this page.
    * Select **Download ZIP**.
    * Extract the ZIP file to a folder on your computer.

2.  **Open Terminal:**
    * Open your command prompt or terminal and navigate to the extracted folder.

        cd path/to/extracted-folder

## How to Use

Run the script using Python from your terminal:

    python finance_calculators.py

Follow the on-screen prompts:
1.  **Select a mode:** Type `investment` or `bond` (case insensitive).
2.  **Enter values:** Input the required financial figures (amounts, interest rates, duration) when prompted.
    * *Note: Enter interest rates as whole numbers (e.g., enter 8 for 8%), the script automatically converts them.*

### Usage Examples

**Option 1: Investment**

    Enter either 'investment' or 'bond' from the menu above to proceed: investment
    Please enter the amount of money you will be depositing (ZAR): 1000
    Please enter the interest rate: 8
    Please enter the number of years you will be investing: 10
    Please enter the type of interest you will be using 'simple' or 'compound': compound

    Output: Your investment will be worth R 2158.92

**Option 2: Bond**

    Enter either 'investment' or 'bond' from the menu above to proceed: bond
    Please enter the present value of the property (ZAR): 100000
    Please enter the interest rate: 7
    Please enter the number of months you will be repaying the bond: 120

    Output: You will have to repay R 1161.08 each month.
