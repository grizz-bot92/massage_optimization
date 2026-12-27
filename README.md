# Massage Practice Optimization & Revenue Analysis

## Project Overview

This project analyzes 46 months of historical appointment and revenue data (2021–2024) from a clinical massage therapy practice to identify patterns in cancellations, no-shows, schedule utilization, and service demand. Using PostgreSQL, Python (pandas), and Power BI, the analysis translates raw scheduling exports into actionable operational strategies to reduce lost revenue and improve clinic capacity.

## Table of Contents
- [Project Overview](project-overview)
- [Business Questions](#business-questions)
- [Data Collection & Privacy](#data-collection-&-privacy)
- [Data Cleaning & ETL Pipeline](#data-cleaning-&-etl-pipeline)
- [Key Findings & Impact](#key-findings-&-impact)
- [Optimization Strategy](#optimization-strategy)
- [Technologies Used](#technologies-used)
- [Setup & Usage](#set-up-and-usage)

## Business Questions

- **Revenue Leakage**: How much revenue is lost due to late cancellations versus true no-shows, and where are cancellations most likely to occur?
- **Schedule Utilization**: Which days of the week, time blocks, and treatment types are overbooked versus underutilized?
- **Client Retention**: What percentage of clients return after their initial visit, and how does service duration affect repeat bookings?

## Data Collection & Privacy

- **Source**: Historical scheduling and billing records extracted from a PostgreSQL database and legacy CSV exports.
- **Data Points**: **2,793** appointments and **$296,000 in gross revenue** across 46 months (2021–2023 full years, plus January–October 2024 for trend analysis).
- **Privacy & HIPAA Alignment**: All **1,050 client records** were anonymized prior to analysis by stripping personally identifiable information (PII) and assigning hashed surrogate client IDs.
 
## Data Cleaning & ETL Pipeline

- Utilized Python (pandas) and SQL to clean, standardize, and normalize four legacy CSV exports into a single relational schema.
- **De-identification**: Anonymized 1,050 client names and contact fields to protect client privacy.
- **Schema Normalization**: Mapped 20 inconsistent treatment-name variants into standardized service categories and durations.
- **Date & Type Standardization**: Normalized mixed timestamp formats, handled null/missing status flags, and cast currency and duration fields for accurate aggregation.

## Key Findings & Impact

SQL aggregation queries and interactive **Power BI** dashboards uncovered several high-impact operational metrics:
- **Cancellation Revenue Loss**: Identified **$115,000 (28% of potential revenue)** lost to cancellations across the 46-month period, pinpointing cancellations—not no-shows—as the primary driver of lost capacity.
- **Low No-Show Rate**: Measured a **1.18% no-show rate**, demonstrating strong client reliability once appointments were confirmed within the 24-hour reminder window.
- **Client Retention**: Established a **30.9% repeat client retention rate** over 46 months, highlighting an opportunity to improve follow-up rebooking at checkout.
- **Peak Demand Windows**:  Mapped appointment volume by day of week and hour of day in Power BI to isolate peak booking windows from low-utilization mid-week slots.

## Optimization Strategy

Based on the Power BI utilization and cancellation findings, the following operational changes were developed:
- **Automated Rebooking and Deposit Workflows**: Require card on file policies for high-cancellation time slots and prompt staff to book follow-up visits during checkout to lift the 30.9 retention baseline.
- **Waitlist Backfill for Cancellations**: Prioritize automated SMS/email waitlist notifications for cancellations occurring within 24-28 hours to recover a portion of the $115k cancellation gap.
- **Targeted Off-Peak Scheduling**: Offer introductory packages or bundled sessions during historically underutilized mid-day windows without displacing peak-hour demand.

## Technologies Used

- **Database & Querying**: PostgreSQL, SQL (CTEs, window functions, conditional aggregation)
- **Data Cleaning & EDA**: Python (pandas, matplotlib, seaborn), Jupyter Notebook
- **Business Intelligence**: Power BI (Power Query, DAX measures, interactive KPI dashboards)

## Setup & Usage

1. Clone the repository:bash
git clone https://github.com
cd massage-optimization-analysis
2. Install Python dependencies:bash
pip install -r requirements.txt
3. Explore the analysis:
	• Run main.py or open the files inside notebooks/ using Jupyter Notebook to review the data-cleaning and exploratory analysis steps.
	• Open the .pbix report file in Power BI Desktop to interact with the KPI, retention, and utilization visuals.


