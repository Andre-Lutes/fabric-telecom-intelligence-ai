# Telecom Intelligence & AI · Brazil, 2023–2025

Independent portfolio project by André Lutes Galvão · [Português](../README.md)

Mobile telephony recorded **683,586 complaints** in 2025, compared with **470,810** for fixed broadband. Adjusting for the access base reverses the ranking. Fixed broadband recorded **0.7234** complaints per 1,000 access-months, about **3.39 times** the mobile rate of **0.2133**. Counts grew 7.60% and 10.33% respectively from 2024. The mobile total remained 62 below its 2023 level.

Download the [standalone dashboard](../dashboard/Telecom_Intelligence.html) and select EN. The [annual CSV](../dashboard/annual.csv) is a snapshot. Power BI supports month and state filters through Direct Lake.

## Method and limitations

PySpark processes prepared Anatel and IBGE data through Bronze, Silver and Gold Delta tables. The reference file contained 5,571 municipalities. Boa Esperança do Norte had no access records in this extract. Gold contained 200,520 unique observations across 5,570 municipalities and 36 months. Missing complaints were set to zero, assuming source coverage. Rates divide total complaints by total monthly accesses and multiply by 1,000. Pearson correlations between accesses and counts were 0.9435 for fixed and 0.9506 for mobile. Market size can influence both variables.

The model predicts next-month mobile complaints using current accesses and complaints for both services. The split uses the target month, with 161,530 training rows and 33,420 test rows from July through December 2025. Each forecast uses the prior month's observations. Linear regression reduced MAE from 2.0404 to 2.0143 and RMSE from 9.2609 to 9.2499. Both models reached R² of 0.9939 at four decimals. The 1.28% MAE improvement warrants further evaluation across time periods and municipality sizes.

Free-form AI summaries introduced numerical errors. SQL and Python now compute the indicators. Qwen2.5 suggests qualitative investigations subject to human review.

## Running the project

Run `python tests/check.py` from the repository root for a local consistency check. Full reproduction requires equivalent prepared Parquet files in Files/raw. See the [input table](EXECUCAO.md) for filenames and fields. Use string municipality codes, YYYY-MM periods, integer counts and complaints-only records. Counts sum solicitacoes for SCM and mobile prepaid and postpaid services. Exact raw extracts and upstream preparation are unavailable here.

1. Attach an isolated schema-enabled Lakehouse to notebooks 01–04. Run 01 and 02 in order. Bronze skips existing tables. Silver and Gold overwrite targets.
2. Run 03 to fit the model and track it in MLflow. A linear forecast may be negative. Saved weights and historical runs are excluded.
3. Optional notebook 04 installs llama-cpp-python before aggregation because installation may restart the kernel. It downloads the Qwen model and requires network and write access.
4. Optional notebook 05 updates an empty single-page report named `Telecom Intelligence & AI` in `fabric-telecom-intelligence-ai`. Create it against a Direct Lake model named `sm_telecom_intelligence` exposing `telecom_monthly` and the [four DAX measures](../powerbi/measures.dax). Close the editor and run once with edit permissions. Never target a populated report.
