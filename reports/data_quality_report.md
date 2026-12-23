## Initial Data Quality Profiling Results

The following report summarizes the initial quality checks performed on the five raw datasets. The checks include row count, column count, duplicate records, missing values, and overall status.

### Data Quality Report

| Folder | File Name | Rows | Columns | Duplicate Rows | Missing Values | Status |
|---|---|---:|---:|---:|---:|---|
| raw | deliveries.csv | 16 | 6 | 0 | 5 | PASS |
| raw | mobile_orders.csv | 3 | 4 | 0 | 0 | PASS |
| raw | payments.csv | 17 | 6 | 0 | 0 | PASS |
| raw | products.csv | 10 | 6 | 0 | 0 | PASS |
| raw | website_orders.csv | 11 | 7 | 1 | 0 | CHECK |

### Observations

1. **deliveries.csv:** Contains 5 missing values. These records require further inspection to determine whether the missing fields are acceptable based on delivery status.
2. **mobile_orders.csv:** Contains 3 rows and 4 columns in this profiling report. No duplicate rows or missing values were detected.
3. **payments.csv:** Contains 17 rows and 6 columns, with no duplicate rows or missing values.
4. **products.csv:** Contains 10 rows and 6 columns, with no duplicate rows or missing values.
5. **website_orders.csv:** Contains 1 duplicate row. This record should be investigated and handled during data cleaning.

### Data Quality Status

- **PASS:** No duplicate rows or missing values were detected by the initial profiling checks. This does not necessarily mean the dataset is free from all data quality issues.
- **CHECK:** Further investigation and cleaning are required before integration.

### Conclusion

The initial profiling identified missing values in the delivery dataset and a duplicate record in the website orders dataset. These issues must be reviewed during the data cleaning and transformation stage. The original raw datasets should remain unchanged, and any corrections should be applied to cleaned copies.
