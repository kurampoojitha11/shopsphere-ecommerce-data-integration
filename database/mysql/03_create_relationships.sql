-- ShopSphere Foreign Key Relationship Verification

USE ShopSphere_Ecommerce_DB;

SELECT
    TABLE_NAME,
    COLUMN_NAME,
    CONSTRAINT_NAME,
    REFERENCED_TABLE_NAME,
    REFERENCED_COLUMN_NAME
FROM information_schema.KEY_COLUMN_USAGE
WHERE TABLE_SCHEMA = 'ShopSphere_Ecommerce_DB'
AND REFERENCED_TABLE_NAME IS NOT NULL
ORDER BY TABLE_NAME;
