CREATE OR REPLACE PROCEDURE check_monthly_budget(p_month IN DATE,p_status OUT VARCHAR2,p_spend OUT NUMBER,p_budget OUT NUMBER) AS
BEGIN
SELECT budget_amount INTO p_budget FROM monthly_budgets WHERE budget_month=TRUNC(p_month,'MM');
SELECT NVL(SUM(signed_amount),0) INTO p_spend FROM v_expenses WHERE transaction_date>=TRUNC(p_month,'MM') AND transaction_date<ADD_MONTHS(TRUNC(p_month,'MM'),1);
p_status:=CASE WHEN p_spend>p_budget THEN 'BREACH' ELSE 'OK' END;
EXCEPTION WHEN NO_DATA_FOUND THEN p_status:='NO_BUDGET';p_spend:=NULL;p_budget:=NULL;
END;
/
