import pandas as pd
from src.metrics import (
    attrition_rate,
    attrition_by_department,
    attrition_by_overtime,
    attrition_by_travel,
    average_income_by_attrition,
    satisfaction_summary,
)


def test_attrition_rate_returns_expected_percent():
    df = pd.DataFrame(
        {
            "employee_id": [1, 2, 3, 4],
            "department": ["Sales", "Sales", "HR", "HR"],
            "attrition": ["Yes", "No", "No", "Yes"],
        }
    )
    assert attrition_rate(df) == 50.0


def test_attrition_by_department_returns_expected_columns():
    df = pd.DataFrame(
        {
            "employee_id": [1, 2, 3, 4],
            "department": ["Sales", "Sales", "HR", "HR"],
            "attrition": ["Yes", "No", "No", "Yes"],
        }
    )
    result = attrition_by_department(df)
    assert list(result.columns) == ["department", "employees", "leavers", "attrition_rate"]


def sample_df():
    return pd.DataFrame(
        {
            "employee_id": [1, 2, 3, 4, 5, 6],
            "department": ["Sales", "Sales", "Sales", "HR", "HR", "HR"],
            "monthly_income": [4000, 6000, 4000, 5000, 7000, 5000],
            "job_satisfaction": [1, 1, 3, 3, 3, 4],
            "overtime": ["Yes", "Yes", "No", "No", "No", "No"],
            "travel_frequency": ["Frequent", "Frequent", "Rarely", "Rarely", "Rarely", "Occasional"],
            "attrition": ["Yes", "Yes", "No", "No", "Yes", "No"],
        }
    )


def test_attrition_by_department_values():
    result = attrition_by_department(sample_df()).set_index("department")
    assert result.loc["Sales", "attrition_rate"] == 66.67
    assert result.loc["HR", "attrition_rate"] == 33.33


def test_attrition_by_overtime_values():
    result = attrition_by_overtime(sample_df()).set_index("overtime")
    assert result.loc["Yes", "attrition_rate"] == 100.0
    assert result.loc["No", "attrition_rate"] == 25.0


def test_attrition_by_travel_values():
    result = attrition_by_travel(sample_df()).set_index("travel_frequency")
    assert result.loc["Frequent", "attrition_rate"] == 100.0
    assert result.loc["Rarely", "attrition_rate"] == 33.33
    assert result.loc["Occasional", "attrition_rate"] == 0.0


def test_average_income_by_attrition_values():
    result = average_income_by_attrition(sample_df()).set_index("attrition")
    assert result.loc["Yes", "avg_monthly_income"] == 5666.67
    assert result.loc["No", "avg_monthly_income"] == 4666.67


def test_satisfaction_summary_rate_uses_group_size():
    # Regression test: rate must be leavers / employees in the same satisfaction group
    result = satisfaction_summary(sample_df()).set_index("job_satisfaction")
    assert result.loc[1, "attrition_rate"] == 100.0
    assert result.loc[3, "attrition_rate"] == 33.33
    assert result.loc[4, "attrition_rate"] == 0.0
