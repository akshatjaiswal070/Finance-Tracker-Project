CREATE OR REPLACE VIEW v_expenses AS SELECT e.*,c.category_name,CASE WHEN entry_type='refund' THEN -amount ELSE amount END signed_amount FROM expenses e JOIN categories c ON e.category_id=c.category_id;
CREATE OR REPLACE VIEW v_monthly_spend AS SELECT TRUNC(transaction_date,'MM') spend_month,SUM(signed_amount) net_expense FROM v_expenses GROUP BY TRUNC(transaction_date,'MM');
SELECT * FROM v_monthly_spend ORDER BY spend_month;
