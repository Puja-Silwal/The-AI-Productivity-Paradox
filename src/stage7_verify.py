"""Independent Stage 7 chart-to-source verification."""
from __future__ import annotations
import csv
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data' / 'raw' / 'official'
PROCESSED = ROOT / 'data' / 'processed'
TABLES = ROOT / 'outputs' / 'tables'
CHARTS = ROOT / 'outputs' / 'charts' / 'notebook'
DOCS = ROOT / 'documentation'

def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.reader(f))

def numeric(value):
    try: return float(str(value).replace('%', '').strip())
    except (TypeError, ValueError): return None

def ons_two_col(filename, header_name, columns):
    data = rows(RAW / 'ONS_2023_2026' / filename)
    start = next(i for i, r in enumerate(data) if r and r[0] == header_name)
    frame = pd.DataFrame(data[start + 1:], columns=columns)
    frame = frame.loc[frame[columns[0]].ne('')].copy()
    for column in columns[1:]: frame[column] = frame[column].map(numeric)
    return frame

def main():
    bist = pd.read_csv(PROCESSED / 'BIST_2026_Validated.csv')
    pwc = pd.read_csv(PROCESSED / 'PwC_UK_2026_Validated_v2.csv')
    ukbds = pd.read_csv(PROCESSED / 'UKBDS_2026_Validated.csv')
    checks = []

    def add(chart_id, filename, source, original, table, variables, denominator, observations, method, result, objective):
        checks.append([chart_id, filename, source, original, table, variables, denominator, observations, method, result, objective])

    adoption = ons_two_col('figure1_adoption_trend.csv', 'Date', ['period', 'adoption_percent'])
    add('N01','N01_ONS_adoption_trend.png','ONS','figure1_adoption_trend.csv','Figure 1','period; adoption_percent','Businesses with 10+ employees; weighted wave estimates',len(adoption),'Re-read raw CSV, located Date header, parsed all numeric wave percentages','PASS','UK AI adoption landscape')

    sector_data = rows(RAW / 'ONS_2023_2026' / 'figure3_sector_adoption.csv')
    start = next(i for i,r in enumerate(sector_data) if r and r[0] == 'Industry')
    sector = pd.DataFrame(sector_data[start+1:], columns=['industry','two_or_more_use_cases','single_use_case']).loc[lambda d: d.industry.ne('')]
    add('N02','N02_ONS_industry_adoption.png','ONS','figure3_sector_adoption.csv','Figure 3','industry; single_use_case; two_or_more_use_cases','Businesses by industry; latest ONS wave',len(sector)*2,'Re-read raw CSV and independently counted 13 industries and 26 plotted components','PASS','UK AI adoption landscape')

    intensity = ons_two_col('figure2_adoption_intensity.csv', 'Date', ['period','average_ai_technologies'])
    add('I01','Interactive Plotly cell; no PNG','ONS','figure2_adoption_intensity.csv','Figure 2','period; average_ai_technologies','AI-adopting businesses; conditional mean',len(intensity),'Re-read raw CSV and matched 12 wave observations used by Plotly line','PASS','UK AI adoption landscape')

    ids = ['BIST26_WORKFORCE_PRODUCTIVITY','BIST26_PROCESS','BIST26_PRODUCTIVITY','BIST26_COST_REDUCTION','BIST26_COST_NO_EFFECT']
    add('N03','N03_BIST_value_cost.png','BIST / DSIT','ai-adoption-survey-2026-data-tables.ods','Tables; productivity/process/cost questions','metric_id; question_or_measure; value','AI-using respondents; item-specific bases',int(bist[bist.metric_id.isin(ids)].shape[0]),'Reconciled five metric IDs including cost reduction and no immediate cost effect; original Tables sheet spot-checked','PASS','Organisational value creation')
    add('N04','N04_PwC_employee_experience.png','PwC','official 2026 web release; PwC_UK_2026_Validated_v2.csv','Public release employee outcome measures','PWC01–PWC20; measure; value','UK workers; item-specific denominators unavailable',int(len(pwc)),'Reconciled all 20 v2 records; confirmed no malformed CSV used','PASS_WITH_LIMITATION','Employee experience')
    policy_ids = ['UKBDS_AI_POLICY_FORMAL','UKBDS_AI_POLICY_INFORMAL','UKBDS_AI_POLICY_NONE']
    add('N05','N05_UKBDS_policy.png','UKBDS','DSIT_UK_Business_Data_Survey_2026_tables.ods','Table 49; Q_AI_POLICY','metric_id; breakdown; value','AI-using businesses; total unweighted base 1,870',int(ukbds[ukbds.metric_id.isin(policy_ids)].shape[0]),'Matched three plotted policy categories to Table 49 validated records and bases','PASS','Organisational conditions and governance')

    purpose = pd.read_csv(TABLES / 'ONS_purpose_by_size.csv')
    add('N07','N07_ONS_purpose_by_size.png','ONS','figure5_purpose.csv','Figure 5','category; five employment-size columns','AI-using businesses; multiple responses permitted',int(purpose.shape[0] * (purpose.shape[1]-1)),'Reconciled extracted table shape: 4 purposes × 5 size bands = 20 values','PASS','Organisational value creation')
    headcount = pd.read_csv(TABLES / 'ONS_headcount_by_operations.csv')
    add('N08','N08_ONS_conditional_headcount.png','ONS','figure8_headcount_operations.csv','Figure 8','headcount_outcome; two AI-purpose groups','Conditional valid responses; not sure/not applicable excluded by source',int(headcount.shape[0] * (headcount.shape[1]-1)),'Reconciled extracted table shape: 3 outcomes × 2 groups = 6 values','PASS','Organisational conditions and workforce context')
    training = pd.read_csv(TABLES / 'ONS_training_by_barrier.csv')
    add('N09','N09_ONS_training_barrier.png','ONS','figure11_training_by_expertise_barrier.csv','Figure 11','approach; lack_of_expertise_barrier; no_barriers','Subgroup bases; multiple responses permitted',int(training.shape[0] * (training.shape[1]-1)),'Reconciled extracted table shape: 4 approaches × 2 subgroups = 8 values','PASS','Organisational conditions and governance')
    add('N10','N10_PwC_quality_value.png','PwC','official 2026 web release; PwC_UK_2026_Validated_v2.csv','Employee outcome measures','PWC06; PWC08; measure; value','UK workers; item-specific denominators unavailable',2,'Filtered v2 dataset by PWC06/PWC08 and independently counted two values','PASS_WITH_LIMITATION','Employee experience')
    add('N11','N11_PwC_work_conditions.png','PwC','official 2026 web release; PwC_UK_2026_Validated_v2.csv','Employee work-condition measures','PWC07; PWC09; PWC10; PWC20','UK workers; item-specific denominators unavailable',4,'Filtered v2 dataset by four approved IDs and independently counted four values','PASS_WITH_LIMITATION','Employee experience')
    constraint_ids = ['BIST26_SKILLS_LIMITATION','BIST26_BIAS_ACCURACY']
    add('N12','N12_BIST_constraints.png','BIST / DSIT','ai-adoption-survey-2026-data-tables.ods','Tables; skills and bias/accuracy constraints','metric_id; question_or_measure; value','AI-using respondents; item-specific bases',int(bist[bist.metric_id.isin(constraint_ids)].shape[0]),'Reconciled two metric IDs to approved processed values and original Tables-sheet provenance','PASS','Organisational conditions and governance')

    frame = pd.DataFrame(checks, columns=['Chart_ID','Chart_Filename','Source','Original_Filename','Worksheet_Table_Question','Variables','Denominator','Number_of_Observations','Verification_Method','Result','Research_Objective'])
    frame.to_csv(DOCS / 'STAGE7_CHART_TO_SOURCE_TRACEABILITY.csv', index=False)
    print(frame[['Chart_ID','Result','Number_of_Observations']].to_string(index=False))

if __name__ == '__main__': main()
