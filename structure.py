import os

folders = [
"data/raw","data/integrated","data/cleaned","data/rejected",
"integration","python","database/schema","database/mysql","sql",
"reconciliation","dashboard/dashboard_screenshots","reports",
"architecture","docs","tests",
"screenshots/python_execution","screenshots/integration_results",
"screenshots/mysql_execution","screenshots/sql_results",
"screenshots/reconciliation_results","screenshots/final_dashboard"
]

files = [
"data/raw/website_orders.csv","data/raw/mobile_orders.csv","data/raw/customers.csv","data/raw/products.csv","data/raw/payments.csv","data/raw/deliveries.csv",
"data/integrated/unified_orders.csv","data/integrated/unified_customers.csv",
"data/cleaned/customers_clean.csv","data/cleaned/products_clean.csv","data/cleaned/orders_clean.csv","data/cleaned/order_items_clean.csv","data/cleaned/payments_clean.csv","data/cleaned/deliveries_clean.csv",
"data/rejected/rejected_records.csv",
"integration/01_source_data_profiling.py","integration/02_customer_mapping.py","integration/03_product_mapping.py","integration/04_order_integration.py","integration/05_integration_validation.py",
"python/01_data_exploration.py","python/02_data_cleaning.py","python/03_data_transformation.py","python/04_data_validation.py","python/05_data_quality_summary.py",
"database/schema/database_schema.sql","database/schema/database_schema.png",
"database/mysql/01_create_database.sql","database/mysql/02_create_tables.sql","database/mysql/03_create_relationships.sql","database/mysql/04_load_data.sql","database/mysql/05_create_indexes.sql",
"sql/01_data_validation.sql","sql/02_order_analysis.sql","sql/03_customer_analysis.sql","sql/04_product_analysis.sql","sql/05_revenue_analysis.sql","sql/06_payment_analysis.sql","sql/07_delivery_analysis.sql","sql/08_business_insights.sql",
"reconciliation/01_order_payment_matching.py","reconciliation/02_amount_mismatch_detection.py","reconciliation/03_order_delivery_matching.py","reconciliation/04_reconciliation_validation.py","reconciliation/reconciliation_summary.py",
"dashboard/ShopSphere_Dashboard.pbix","dashboard/dashboard_documentation.md",
"reports/source_data_profiling_report.md","reports/data_mapping_report.md","reports/data_quality_report.md","reports/data_processing_report.md","reports/database_implementation_report.md","reports/business_analysis_report.md","reports/reconciliation_report.md","reports/testing_report.md","reports/project_report.md","reports/individual_contributions.md",
"architecture/system_architecture.png","architecture/data_integration_flow.png","architecture/database_schema.png","architecture/reconciliation_workflow.png","architecture/README.md",
"docs/project_introduction.md","docs/dataset_dictionary.md","docs/data_mapping.md","docs/database_documentation.md","docs/etl_process.md","docs/reconciliation_rules.md","docs/business_requirements.md","docs/project_documentation.md",
"tests/test_data_cleaning.py","tests/test_data_integration.py","tests/test_database.py","tests/test_reconciliation.py",
"requirements.txt",".gitignore","README.md"
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)

for file in files:
    os.makedirs(os.path.dirname(file), exist_ok=True) if os.path.dirname(file) else None
    open(file, "a").close()

print("ShopSphere structure created successfully")