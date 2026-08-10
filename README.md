# Retail Sales Analytics - SQL & Power BI Dashboard

> **Portfolio project demonstrating SQL analysis, business metrics, and
> Power BI dashboard development.**

[English](#english) \| [Lietuvių](#lietuvių)

------------------------------------------------------------------------

# English

## 1. Project Overview

This project analyzes retail sales data using **Python, PostgreSQL/SQL and
Microsoft Power BI**.

The goal was to transform transactional sales data into business-focused
analysis and an interactive three-page dashboard covering:

-   overall business performance
-   revenue and profit trends
-   product and category performance
-   customer value and distribution
-   store and country performance
-   sales efficiency and operational metrics

The workflow is:

**Python data generation → PostgreSQL → SQL analysis → Power BI → interactive dashboard → business insights**

------------------------------------------------------------------------

## 2. Business Questions

The analysis was designed to answer:

1.  How much revenue and profit does the business generate?
2.  How is revenue changing over time?
3.  Which categories generate the most revenue?
4.  Which products perform best?
5.  Which customers generate the most revenue?
6.  Which stores perform best?
7.  Which countries contribute the most revenue and profit?
8.  How is customer revenue distributed?
9.  Which products generate the most profit?
10. How does revenue relate to profit at product/store level?
11. How does revenue change month over month?
12. What sales and operational patterns can be identified?

------------------------------------------------------------------------

## 3. Key Business Metrics

  Metric                       Result
  --------------------- -------------
  Revenue                 **€130.3M**
  Profit                   **€36.5M**
  Profit Margin            **28.01%**
  Orders                      **50K**
  Customers                    **5K**
  Units Sold                 **374K**
  Average Order Value      **€2.61K**

------------------------------------------------------------------------

## 4. Dashboard

### Page 1 - Executive Overview

High-level business view containing:

-   Revenue
-   Profit
-   Orders
-   Customers
-   Average Order Value
-   Profit Margin
-   Revenue trend
-   Revenue by Category
-   Top 10 Products
-   Revenue by Country
-   Top Customers
-   interactive filters

### Page 2 - Sales & Product Performance

Focused on product and sales performance:

-   Revenue by Category
-   Profit by Category
-   Profit by Product
-   Product Performance / Revenue vs Profit
-   Revenue, Profit, Units Sold and Profit Margin KPIs
-   Country, Category, Store and Year filters

Key question:

> **Which products and categories are driving revenue and profit?**

### Page 3 - Customer & Store Performance

Focused on customers, stores and geography:

-   Profit by Store
-   Top Customers
-   Customer Revenue Distribution
-   Revenue vs Profit by Store
-   Country-level Revenue, Profit, Profit Margin and Orders
-   Customer, Orders, Revenue and Average Order Value KPIs

Customer revenue bands:

-   €0--€10K
-   €10K--€20K
-   €20K--€30K
-   €30K--€40K
-   €40K+

------------------------------------------------------------------------

## 5. Main Findings

### Revenue concentration

Total revenue is approximately **€130.3M**.

Lithuania is the strongest market by a significant margin, followed by
Estonia and Latvia.

  Country       Revenue
  ----------- ---------
  Lithuania      €93.6M
  Estonia        €30.1M
  Latvia          €6.6M

This indicates a strong concentration of revenue in Lithuania.

### Category performance

The strongest revenue categories shown in the dashboard include:

-   Tablets
-   Smartphones
-   Laptops
-   Monitors

These categories are important drivers of total revenue.

### Profitability

Total profit is approximately **€36.5M**, with a **28.01% profit
margin**.

The Product Performance analysis shows a strong positive relationship
between product revenue and product profit. Higher revenue products
generally generate higher profit, although the relationship is not
perfectly proportional.

### Customer distribution

Customers are not evenly distributed across revenue bands. The largest
groups are concentrated in the middle revenue ranges, while a smaller
high-value segment generates more than €40K per customer.

### Store performance

Store-level analysis highlights differences in profitability between
individual stores. Revenue vs Profit analysis helps identify stores with
stronger or weaker profitability relative to revenue.

------------------------------------------------------------------------

## 6. Data Generation

The dataset used in the project is generated with a **Python data-generation script**.
The script creates the retail entities and transactional data used throughout the project,
which are then loaded into PostgreSQL for analysis.

This makes the project reproducible from the data-generation stage instead of relying
only on a manually prepared dataset.

The end-to-end pipeline is:

**Python → PostgreSQL → SQL → Power BI**

Python is responsible for preparing the underlying dataset, PostgreSQL stores the data,
SQL is used for analytical querying, and Power BI turns the results into an interactive
business dashboard.

------------------------------------------------------------------------

## 7. SQL Analysis

The project contains **19 analytical SQL tasks** covering:

-   overall KPIs
-   monthly revenue
-   category revenue
-   top products
-   top customers
-   store performance
-   country performance
-   average order value
-   product profit
-   units sold
-   weekday revenue
-   payment method revenue
-   sales representative performance
-   monthly revenue by category
-   top 3 products by category
-   month-over-month revenue growth
-   customer revenue ranking
-   rolling three-month revenue average
-   top-performing store by country

### SQL techniques used

-   `JOIN`
-   `GROUP BY`
-   aggregate functions
-   `COUNT(DISTINCT ...)`
-   `SUM()`
-   `ROUND()`
-   `DATE_TRUNC()`
-   `TO_CHAR()`
-   Common Table Expressions (`WITH`)
-   `LAG()`
-   window functions
-   `RANK()`
-   `DENSE_RANK()`
-   `PARTITION BY`
-   rolling averages

------------------------------------------------------------------------

## 8. Example SQL Analysis

### Monthly Revenue Growth

``` sql
WITH monthly_revenue AS (
    SELECT
        DATE_TRUNC('month', o.order_date) AS month,
        SUM(oi.quantity * oi.unit_price) AS revenue
    FROM orders o
    JOIN order_items oi
        ON o.order_id = oi.order_id
    GROUP BY month
),
previous_month AS (
    SELECT
        month,
        revenue,
        LAG(revenue) OVER (
            ORDER BY month
        ) AS previous_month
    FROM monthly_revenue
)
SELECT
    month,
    revenue,
    previous_month,
    ROUND(
        ((revenue - previous_month) / previous_month) * 100,
        2
    ) AS growth
FROM previous_month
ORDER BY month;
```

------------------------------------------------------------------------

## 9. Project Structure

``` text
retail-sales-powerbi/
│
├── README.md
│
├── python/
│   └── generate_retail_data.py
│
├── powerbi/
│   └── Retail_Sales_Dashboard.pbix
│
├── sql/
│   ├── 01_overall_kpis.sql
│   ├── 02_monthly_revenue.sql
│   ├── 03_revenue_by_category.sql
│   ├── 04_top_10_products.sql
│   ├── 05_top_customers.sql
│   ├── 06_store_performance.sql
│   ├── 07_revenue_by_country.sql
│   ├── 08_average_order_value_by_store.sql
│   ├── 09_profit_by_product.sql
│   ├── 10_units_sold_by_product.sql
│   ├── 11_revenue_by_weekday.sql
│   ├── 12_revenue_by_payment_method.sql
│   ├── 13_sales_rep_performance.sql
│   ├── 14_monthly_revenue_by_category.sql
│   ├── 15_top_3_products_by_category.sql
│   ├── 16_monthly_revenue_growth.sql
│   ├── 17_customer_revenue_ranking.sql
│   ├── 18_three_month_revenue_average.sql
│   └── 19_top_store_by_country.sql
│
├── screenshots/
│   ├── executive-overview.png
│   ├── sales-product-performance.png
│   └── customer-store-performance.png
│
└── data/
    └── README.md
```


------------------------------------------------------------------------

## 10. Power BI

The dashboard was developed in **Microsoft Power BI** using:

-   Cards / KPI visuals
-   Line charts
-   Bar charts
-   Scatter plots
-   Tables
-   Matrix visuals
-   Slicers
-   Conditional formatting
-   Sorting
-   Date-based analysis
-   Interactive filtering
-   Dashboard layout and visual hierarchy

The dashboard follows a simple analytical structure:

**Page 1:** What is happening?\
**Page 2:** What is driving the result?\
**Page 3:** Who and where is driving the result?

------------------------------------------------------------------------

## 11. Tools & Technologies

  Tool                     Purpose
  ------------------------ --------------------------------------------
  **Python**               Data generation and dataset preparation
  **PostgreSQL**           Database storage and SQL analysis
  **DBeaver**              SQL development and database exploration
  **Microsoft Power BI**   Dashboard development and visualization
  **Git / GitHub**         Version control and portfolio presentation

### Skills demonstrated

**SQL:** joins, aggregation, CTEs, window functions, ranking,
time-series analysis, business metrics.

**Power BI:** dashboard design, KPI reporting, interactive filtering,
customer segmentation, product analysis, geographic analysis,
profitability analysis.

**Business Analytics:** revenue analysis, profitability, customer
analysis, product performance, store performance, market comparison and
trend analysis.

------------------------------------------------------------------------

## 12. How to Explore the Project

### View the dashboard

Open:

``` text
powerbi/Retail_Sales_Dashboard.pbix
```

with Microsoft Power BI Desktop.

### Review the SQL

Open the files in:

``` text
sql/
```

The files are numbered in the same order as the analytical tasks.

### Review screenshots

Open:

``` text
screenshots/
```

to review the three dashboard pages without opening Power BI.

------------------------------------------------------------------------

## 13. Limitations

This is a portfolio analytics project rather than a production reporting
system.

-   The analysis is based on the available historical dataset.
-   The dashboard describes historical performance rather than
    forecasting future results.
-   Revenue and profit depend on the quality and completeness of the
    underlying transactional data.
-   Customer segmentation is based on revenue bands and is not a full
    CRM segmentation model.
-   The dashboard is primarily intended for analytical demonstration and
    portfolio purposes.

------------------------------------------------------------------------

## 14. Potential Future Improvements

Possible extensions include:

-   customer retention analysis
-   cohort analysis
-   repeat-purchase rate
-   customer lifetime value
-   year-over-year growth KPIs
-   profit margin by product
-   discount analysis
-   sales forecasting
-   ABC product classification
-   Pareto analysis
-   more advanced DAX measures
-   automated data refresh
-   Power BI Service deployment

------------------------------------------------------------------------

## 15. Conclusion

This project demonstrates an end-to-end analytics workflow:

**Transactional data → SQL analysis → business metrics → Power BI
visualization → business insights**

The final dashboard provides a concise view of business performance,
sales trends, product performance, profitability, customer value, store
performance and geographic performance.

The key objective was not simply to create charts, but to demonstrate
the ability to translate raw data into **business-oriented analytical
questions, metrics and insights**.

------------------------------------------------------------------------

# Lietuvių

## 1. Projekto apžvalga

Šiame projekte mažmeninės prekybos duomenys analizuojami naudojant
**PostgreSQL/SQL ir Microsoft Power BI**.

Tikslas - iš transakcinių pardavimų duomenų sukurti verslo analizei
skirtus rodiklius ir interaktyvų trijų puslapių Power BI dashboardą.

Projektas apima:

-   bendros verslo veiklos analizę
-   Revenue ir Profit tendencijas
-   produktų ir kategorijų analizę
-   klientų vertės analizę
-   parduotuvių analizę
-   šalių palyginimą
-   klientų segmentaciją pagal Revenue
-   pardavimų efektyvumo analizę

Bendra projekto eiga:

**Python duomenų generavimas → PostgreSQL → SQL analizė → Power BI → interaktyvus dashboard → verslo įžvalgos**

------------------------------------------------------------------------

## 2. Pagrindiniai verslo klausimai

Projektas atsako į tokius klausimus:

1.  Kokias pajamas ir pelną generuoja verslas?
2.  Kaip pajamos keičiasi laikui bėgant?
3.  Kokios kategorijos generuoja daugiausia Revenue?
4.  Kokie produktai yra stipriausi?
5.  Kurie klientai generuoja daugiausia pajamų?
6.  Kurios parduotuvės veikia geriausiai?
7.  Kuri šalis generuoja daugiausia Revenue ir Profit?
8.  Kaip pasiskirsto klientai pagal jų sugeneruotas pajamas?
9.  Kokie produktai generuoja daugiausia pelno?
10. Kaip Revenue susijęs su Profit produkto ir parduotuvės lygiu?
11. Kaip keičiasi pajamos mėnesis po mėnesio?
12. Kokius pardavimų ir veiklos modelius galima pastebėti?

------------------------------------------------------------------------

## 3. Pagrindiniai KPI

  Rodiklis                 Rezultatas
  --------------------- -------------
  Revenue                 **€130.3M**
  Profit                   **€36.5M**
  Profit Margin            **28.01%**
  Orders                      **50K**
  Customers                    **5K**
  Units Sold                 **374K**
  Average Order Value      **€2.61K**

------------------------------------------------------------------------

## 4. Dashboard puslapiai

### 1 puslapis - Executive Overview

Pagrindinė verslo apžvalga:

-   Revenue
-   Profit
-   Orders
-   Customers
-   Average Order Value
-   Profit Margin
-   Revenue trend
-   Revenue by Category
-   Top 10 Products
-   Revenue by Country
-   Top Customers
-   filtrai

### 2 puslapis - Sales & Product Performance

Orientuotas į produktų ir pardavimų rezultatus:

-   Revenue by Category
-   Profit by Category
-   Profit by Product
-   Product Performance
-   Revenue vs Profit
-   Revenue, Profit, Units Sold ir Profit Margin KPI
-   Country, Category, Store ir Year filtrai

Pagrindinis klausimas:

> **Kurie produktai ir kategorijos generuoja didžiausią Revenue ir
> Profit?**

### 3 puslapis - Customer & Store Performance

Orientuotas į klientus, parduotuves ir geografiją:

-   Profit by Store
-   Top Customers
-   Customer Revenue Distribution
-   Revenue vs Profit by Store
-   Country Revenue / Profit / Profit Margin / Orders
-   Customers, Orders, Revenue ir Average Order Value KPI

Klientų Revenue segmentai:

-   €0--€10K
-   €10K--€20K
-   €20K--€30K
-   €30K--€40K
-   €40K+

------------------------------------------------------------------------

## 5. Pagrindinės įžvalgos

### Revenue koncentracija

Bendros įmonės pajamos siekia apie **€130.3M**.

Didžiausią pajamų dalį generuoja Lietuva, po jos seka Estija ir Latvija.

  Šalis         Revenue
  ----------- ---------
  Lithuania      €93.6M
  Estonia        €30.1M
  Latvia          €6.6M

Tai rodo stiprią pajamų koncentraciją Lietuvos rinkoje.

### Kategorijų rezultatai

Tarp stipriausių Revenue kategorijų yra:

-   Tablets
-   Smartphones
-   Laptops
-   Monitors

### Pelningumas

Bendras Profit yra apie **€36.5M**, o Profit Margin - **28.01%**.

Product Performance analizė rodo stiprų teigiamą ryšį tarp produkto
Revenue ir Profit.

### Klientų pasiskirstymas

Klientai nėra pasiskirstę tolygiai tarp Revenue segmentų. Didžiausia
klientų dalis yra vidutinių pajamų segmentuose, o mažesnė aukštos vertės
klientų grupė generuoja daugiau nei €40K pajamų vienam klientui.

### Parduotuvės

Parduotuvių analizė parodo skirtumus tarp atskirų parduotuvių pelningumo
ir leidžia palyginti Revenue bei Profit.

------------------------------------------------------------------------

## 6. Duomenų generavimas

Projekte naudojamas duomenų rinkinys sugeneruojamas naudojant **Python duomenų generavimo skriptą**.
Skriptas sukuria mažmeninės prekybos objektus ir transakcinius duomenis, kurie vėliau įkeliami į
PostgreSQL duomenų bazę ir naudojami SQL analizei bei Power BI dashboardui.

Tai leidžia projektą pradėti nuo duomenų generavimo etapo ir turėti atkuriamą visą analitinį procesą.

Bendra pipeline eiga:

**Python → PostgreSQL → SQL → Power BI**

Python atsakingas už pradinių duomenų paruošimą, PostgreSQL – už duomenų saugojimą, SQL – už analitinę
analizę, o Power BI – už interaktyvią verslo vizualizaciją.

------------------------------------------------------------------------

## 7. SQL analizė

Projekte paruošta **19 SQL analitinių užduočių**.

Jos apima:

-   pagrindinius KPI
-   mėnesines pajamas
-   pajamas pagal kategoriją
-   Top produktus
-   Top klientus
-   parduotuvių rezultatus
-   pajamas pagal šalis
-   Average Order Value
-   produktų pelną
-   parduotus vienetus
-   pajamas pagal savaitės dieną
-   pajamas pagal mokėjimo būdą
-   Sales Rep analizę
-   mėnesines pajamas pagal kategoriją
-   Top 3 produktus kategorijose
-   Month-over-Month Revenue Growth
-   klientų reitingavimą
-   3 mėnesių slenkantį vidurkį
-   geriausią parduotuvę kiekvienoje šalyje

Naudotos SQL technikos:

-   `JOIN`
-   `GROUP BY`
-   agregavimo funkcijos
-   `COUNT(DISTINCT ...)`
-   `SUM()`
-   `ROUND()`
-   `DATE_TRUNC()`
-   `TO_CHAR()`
-   CTE (`WITH`)
-   `LAG()`
-   Window Functions
-   `RANK()`
-   `DENSE_RANK()`
-   `PARTITION BY`
-   Rolling Average

------------------------------------------------------------------------

## 8. Power BI

Power BI dashboardas sudarytas iš trijų puslapių:

- **Executive Overview** – pagrindiniai KPI, Revenue trend, kategorijos, Top 10 produktai, šalys ir Top Customers.
- **Sales & Product Performance** – Revenue ir Profit pagal kategorijas, produktų pelningumas bei Revenue vs Profit analizė.
- **Customer & Store Performance** – parduotuvių pelningumas, klientų Revenue Distribution, Top Customers ir šalies lygio KPI.

Naudoti pagrindiniai Power BI vizualai:

- KPI Cards
- Line Chart
- Bar Chart
- Scatter Plot
- Table
- Matrix
- Slicers
- Conditional Formatting

Dashboard struktūra sąmoningai sudėliota taip, kad kiekvienas puslapis atsakytų į skirtingą verslo klausimą – kas vyksta, kas tai lemia ir kas / kur generuoja rezultatą.

------------------------------------------------------------------------

## 9. Įrankiai

  Įrankis                  Paskirtis
  ------------------------ --------------------------------------
  **Python**               Duomenų generavimas ir paruošimas
  **PostgreSQL**           Duomenų saugojimas ir SQL analizė
  **DBeaver**              SQL rašymas ir duomenų bazės analizė
  **Microsoft Power BI**   Dashboard ir vizualizacijos
  **Git / GitHub**         Projekto versijavimas ir portfolio

------------------------------------------------------------------------

## 10. Projekto struktūra

``` text
retail-sales-powerbi/
│
├── README.md
├── python/
│   └── generate_retail_data.py
│
├── powerbi/
│   └── Retail_Sales_Dashboard.pbix
│
├── sql/
│   ├── 01_overall_kpis.sql
│   ├── 02_monthly_revenue.sql
│   ├── 03_revenue_by_category.sql
│   ├── 04_top_10_products.sql
│   ├── 05_top_customers.sql
│   ├── 06_store_performance.sql
│   ├── 07_revenue_by_country.sql
│   ├── 08_average_order_value_by_store.sql
│   ├── 09_profit_by_product.sql
│   ├── 10_units_sold_by_product.sql
│   ├── 11_revenue_by_weekday.sql
│   ├── 12_revenue_by_payment_method.sql
│   ├── 13_sales_rep_performance.sql
│   ├── 14_monthly_revenue_by_category.sql
│   ├── 15_top_3_products_by_category.sql
│   ├── 16_monthly_revenue_growth.sql
│   ├── 17_customer_revenue_ranking.sql
│   ├── 18_three_month_revenue_average.sql
│   └── 19_top_store_by_country.sql
├── screenshots/
│   ├── executive-overview.png
│   ├── sales-product-performance.png
│   └── customer-store-performance.png
└── data/
    └── README.md
```

------------------------------------------------------------------------

## 11. Projekto tikslas portfolio kontekste

Šis projektas sukurtas kaip **Data Analyst portfolio projektas**,
demonstruojantis praktinį darbą su:

**Python + SQL + PostgreSQL + DBeaver + Power BI + GitHub**

Pagrindinis akcentas --- ne vien techninės funkcijos, bet gebėjimas
paversti transakcinius duomenis į suprantamą verslo analizę ir sprendimų
priėmimui tinkamą dashboardą.

------------------------------------------------------------------------

## 12. Galimos ateities plėtros kryptys

Projektą ateityje būtų galima papildyti:

-   Customer Retention Analysis
-   Cohort Analysis
-   Repeat Purchase Rate
-   Customer Lifetime Value
-   YoY Growth
-   Profit Margin pagal produktą
-   Discount Analysis
-   Sales Forecasting
-   ABC Product Classification
-   Pareto Analysis
-   pažangesniais DAX matais
-   automatiniu duomenų atnaujinimu
-   Power BI Service publikavimu

Šios funkcijos sąmoningai nebuvo įtrauktos į pirmąją projekto versiją,
kad dashboardas išliktų aiškus ir koncentruotas.

------------------------------------------------------------------------

## 13. Išvada

Projektas demonstruoja visą analitinį procesą:

**Transakciniai duomenys → SQL analizė → KPI → Power BI → Dashboard →
Business Insights**

Galutinis dashboardas pateikia verslo rezultatų, pardavimų tendencijų,
produktų, pelningumo, klientų, parduotuvių ir geografijos analizę.

Svarbiausia - projektas parodo ne tik gebėjimą kurti vizualizacijas,
bet ir gebėjimą **iškelti verslo klausimą, išanalizuoti duomenis ir
paversti rezultatus aiškiomis verslo įžvalgomis**.
