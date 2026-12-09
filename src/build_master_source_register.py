"""Build the priority-ordered source register and source-to-objective mapping."""
from __future__ import annotations

from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data' / 'raw' / 'official'
PROCESSED = ROOT / 'data' / 'processed'
DOCS = ROOT / 'documentation'

URLS = {
    'S01': 'https://www.gov.uk/government/publications/ai-adoption-survey-2026',
    'S02': 'https://www.pwc.co.uk/press-room/press-releases/research-commentary/2026/one-in-five-uk-employees-are-now-using-ai-everyday-at-work-but-4.html; https://www.pwc.co.uk/services/human-resource-services/insights/uk-hopes-and-fears-survey/2026/ai-transformation.html',
    'S03': 'https://www.ons.gov.uk/businessindustryandtrade/business/businessservices/articles/artificialintelligenceinukbusinesses/2023to2026',
    'S04': 'https://www.gov.uk/government/statistics/uk-business-data-survey-2026; https://www.gov.uk/government/statistics/uk-business-data-survey-2026/uk-business-data-survey-2026',
    'S05': 'https://www.bankofengland.co.uk/decision-maker-panel/2026/january-2026',
}

def sheets(path: Path, engine: str) -> str:
    try:
        names = pd.ExcelFile(path, engine=engine).sheet_names
        if len(names) > 12:
            return f'{len(names)} worksheets: ' + ', '.join(names[:5]) + ', …, ' + ', '.join(names[-3:])
        return ', '.join(names)
    except Exception as exc:
        return f'Inspection error: {type(exc).__name__}'

def build_register() -> pd.DataFrame:
    rows = [
        {
            'Source_ID':'S01','Priority':1,'Source_Organisation':'UK Government / DSIT','Full_Publication_Title':'AI Adoption Survey 2026','Publication_Year':2026,'Publication_Date':'2026-10-29','Official_URL':URLS['S01'],'Original_Filename':'ai-adoption-survey-2026-data-tables.ods','File_Format':'ODS','Survey_Period':'2026 fieldwork; 7 January–21 April 2026','Population':'UK organisations/businesses; 3,503 business interviews','Sample_Size':'3,503 interviews; weighted bases vary by table','Survey_Methodology':'Business survey; table-specific weighted and unweighted bases; self-reported organisational measures','Data_Availability':'Original ODS Tables sheet acquired; full public tables available; respondent-level microdata not acquired','Relevant_Worksheets':'Contents; Tables','Relevant_Tables':'Adoption, drivers, applications, workforce productivity, process efficiency, operating costs, productivity, skills and bias/accuracy constraints','Relevant_Questions':'AI use/adoption; impact on productivity/process/costs; barriers and concerns','Relevant_Variables':'Adoption status; productivity constructs; process outcomes; cost categories; skills and trust concerns','Research_Objective_Addressed':'Organisational value creation; UK AI adoption landscape; organisational conditions','Research_Framework_Category':'Organisational value creation; organisational conditions and governance','Potential_Visualisations':'Adoption; employer value; cost response categories; skills/trust constraints; drivers and applications','Known_Limitations':'Question-specific denominators; self-report; 71% workforce productivity is distinct from 71% efficiency/productivity as a driver; no employee linkage','Extraction_Status':'Validated Stage 5 metrics plus original ODS spot-check; relevant tables extracted','Validation_Status':'Verified for approved metrics; denominator and wording caveats retained','APA7_Citation':'Department for Science, Innovation and Technology. (2026). AI adoption survey 2026. UK Government.'
        },
        {
            'Source_ID':'S02','Priority':2,'Source_Organisation':'PwC UK','Full_Publication_Title':'UK Hopes and Fears Survey 2026: AI transformation','Publication_Year':2026,'Publication_Date':'2026-06-17','Official_URL':URLS['S02'],'Original_Filename':'PwC_UK_2026_Validated_v2.csv; official web release','File_Format':'CSV / HTML release','Survey_Period':'2026 release; exact item fieldwork dates not available in acquired public material','Population':'UK workers','Sample_Size':'2,023 UK workers overall; item-specific bases unavailable','Survey_Methodology':'Commercial employee survey; public release/headlines; full item-level technical tables not available','Data_Availability':'Corrected v2 analytical CSV; official public release; item-level denominators unavailable','Relevant_Worksheets':'Not applicable','Relevant_Tables':'Public release measures on AI usage and employee experience','Relevant_Questions':'AI usage, quality, skills, value to employer, workload, complexity, confidence, empowerment and concerns','Relevant_Variables':'PWC01–PWC20','Research_Objective_Addressed':'Employee experience; indirect comparison with organisational value creation','Research_Framework_Category':'Employee experience','Potential_Visualisations':'Usage; quality/value; skills/workload/complexity; confidence and empowerment; concerns','Known_Limitations':'Item-specific denominators unavailable; no respondent-level data; cannot link workers to BIST businesses; employee experience is not value sharing','Extraction_Status':'Corrected v2 used; all 20 approved measures inspected','Validation_Status':'Reconciled against documented official evidence; denominator status remains provisional','APA7_Citation':'PwC UK. (2026). UK hopes and fears survey 2026: AI transformation.'
        },
        {
            'Source_ID':'S03','Priority':3,'Source_Organisation':'Office for National Statistics','Full_Publication_Title':'Artificial intelligence in UK businesses: 2023 to 2026','Publication_Year':2026,'Publication_Date':'2026-07-20','Official_URL':URLS['S03'],'Original_Filename':'figure1, figure2, figure3, figure5, figure7, figure8, figure11 and figure12 CSV files','File_Format':'CSV','Survey_Period':'18 September 2023–28 June 2026; latest figures June 2026','Population':'Businesses with 10 or more employees for core BICS measures; conditional subgroups vary','Sample_Size':'Not stated in the acquired chart CSVs; BICS wave estimates','Survey_Methodology':'Weighted Business Insights and Conditions Survey estimates; repeated cross-sectional waves; some multiple-response and conditional measures','Data_Availability':'Official figure-level CSVs acquired; underlying BICS microdata not acquired','Relevant_Worksheets':'Not applicable','Relevant_Tables':'Figures 1, 2, 3, 5, 7, 8, 11 and 12','Relevant_Questions':'AI use, technology intensity, sector use, purposes, headcount, training and expertise barriers','Relevant_Variables':'Wave; adoption; technology count; industry; use case; employment size; headcount outcome; training approach','Research_Objective_Addressed':'UK AI adoption landscape; workforce context; organisational conditions','Research_Framework_Category':'UK AI adoption landscape; organisational conditions','Potential_Visualisations':'Trend; intensity; sector; purpose by size; conditional headcount; training and barriers','Known_Limitations':'Repeated waves are not a panel; business adoption is not individual use; conditional headcount is not causal employment evidence; multiple responses and exclusions apply','Extraction_Status':'All eight acquired figure CSVs inspected and extracted to analytical tables','Validation_Status':'Verified at official figure-CSV level; conditional and suppression caveats retained','APA7_Citation':'Office for National Statistics. (2026). Artificial intelligence in UK businesses: 2023 to 2026.'
        },
        {
            'Source_ID':'S04','Priority':4,'Source_Organisation':'UK Government / DSIT and DCMS','Full_Publication_Title':'UK Business Data Survey 2026','Publication_Year':2026,'Publication_Date':'2026-06-18','Official_URL':URLS['S04'],'Original_Filename':'DSIT_UK_Business_Data_Survey_2026_tables.ods; DSIT_UK_Business_Data_Survey_2026_tables_with_confidence_limits.ods','File_Format':'ODS','Survey_Period':'October 2025–January 2026','Population':'UK businesses using AI technologies for Table 49; subgroup populations vary','Sample_Size':'Table 49 total unweighted base 1,870; subgroup bases vary','Survey_Methodology':'Business survey tables with central estimates; confidence-limit workbook also acquired','Data_Availability':'Original tables and confidence-limit workbook acquired; Table 49 extracted; confidence limits not used in current metrics','Relevant_Worksheets':'Cover_sheet; Contents; Notes; Table 49; Table 49_lcl and Table 49_ucl in confidence-limit workbook','Relevant_Tables':'Table 49 AI policy; other governance tables available but not all extracted','Relevant_Questions':'Formal policy; informal guidance; no policy; regulatory and data-governance questions where relevant','Relevant_Variables':'Policy category; size; sector; unweighted base; central estimate; confidence limits','Research_Objective_Addressed':'Organisational conditions and governance','Research_Framework_Category':'Organisational conditions and governance','Potential_Visualisations':'Formal/informal/no policy; policy by size/sector if extracted; uncertainty if justified','Known_Limitations':'Policy presence does not prove effective governance or employee benefit sharing; 17% is population-specific, not a universal rate','Extraction_Status':'Table 49 validated; confidence-limit workbook inspected and retained for future uncertainty work','Validation_Status':'Verified for Table 49 categories and bases; other tables not all analytically extracted','APA7_Citation':'Department for Science, Innovation and Technology. (2026). UK business data survey 2026. UK Government.'
        },
        {
            'Source_ID':'S05','Priority':5,'Source_Organisation':'Bank of England','Full_Publication_Title':'Decision Maker Panel: January 2026','Publication_Year':2026,'Publication_Date':'2026-02-05','Official_URL':URLS['S05'],'Original_Filename':'monthly-dmp-data-january-2026.xlsx; quarterly-dmp-data-january-2026.xlsx','File_Format':'XLSX','Survey_Period':'9–23 January 2026','Population':'UK businesses in Decision Maker Panel','Sample_Size':'2,064 responses documented in source register','Survey_Methodology':'Weighted macroeconomic business panel; monthly and quarterly workbooks','Data_Availability':'Original workbooks acquired; quarterly workbook includes Special Qs - AI; no direct matched AI distribution measure used','Relevant_Worksheets':'Monthly: Contents, Notes, employment/wage/cost sheets; Quarterly: All Questions, Employment Wages and Costs, Investment, Special Qs - AI','Relevant_Tables':'Productivity/activity expectations, labour costs, employment, investment and AI context where explicit','Relevant_Questions':'Business activity, employment, wage/cost, investment and Special Qs - AI','Relevant_Variables':'Sales, prices, employment, wages, costs, investment, expectations; AI special questions where applicable','Research_Objective_Addressed':'Macroeconomic context only','Research_Framework_Category':'Contextual evidence; not direct value creation or sharing evidence','Potential_Visualisations':'Discussion-only macro context if needed; excluded from main dashboard','Known_Limitations':'General macro measures are not direct AI outcomes; not equal analytical importance to BIST, PwC or ONS','Extraction_Status':'Workbooks and sheets inspected; contextual table retained; not used in main visualisations','Validation_Status':'Verified as contextual source; no AI outcome claim made','APA7_Citation':'Bank of England. (2026). Decision Maker Panel: January 2026.'
        },
    ]
    return pd.DataFrame(rows)

def mapping() -> pd.DataFrame:
    rows = []
    bist = pd.read_csv(PROCESSED / 'BIST_2026_Validated.csv')
    for r in bist.to_dict('records'):
        visual = 'N03' if r['metric_id'] in {'BIST26_WORKFORCE_PRODUCTIVITY','BIST26_PROCESS','BIST26_PRODUCTIVITY','BIST26_COST_REDUCTION'} else 'N12' if r['metric_id'] in {'BIST26_SKILLS_LIMITATION','BIST26_BIAS_ACCURACY'} else 'Extracted; not separately charted'
        objective = 'Organisational value creation' if 'PRODUCTIVITY' in r['metric_id'] or 'PROCESS' in r['metric_id'] or 'COST' in r['metric_id'] else 'Organisational conditions and governance' if 'SKILLS' in r['metric_id'] or 'BIAS' in r['metric_id'] else 'UK AI adoption landscape'
        rows.append(['S01','BIST 2026 Tables',r['metric_id'],objective,'Direct employer evidence; central to research question','BIST_2026_Validated.csv','Direct reported percentage; no aggregation',visual,'Moderate',r.get('caveat','Question-specific base; self-reported')])
    pwc = pd.read_csv(PROCESSED / 'PwC_UK_2026_Validated_v2.csv')
    for r in pwc.to_dict('records'):
        visual = 'N04'
        if r['metric_id'] in {'PWC06','PWC08'}: visual += '; N10'
        if r['metric_id'] in {'PWC07','PWC09','PWC10','PWC20'}: visual += '; N11'
        rows.append(['S02','Public release / v2 table',r['metric_id'],'Employee experience','Indirectly addresses employee benefits, not value sharing','PwC_UK_2026_Validated_v2.csv','Direct reported item percentage',visual,'Moderate / provisional','Item-specific denominator unavailable'])
    ons = [
        ('Figure 1','ONS_ADOPTION_TREND','UK AI adoption landscape','N01','Wave estimates plotted directly'),('Figure 2','ONS_AVG_TECHNOLOGIES','UK AI adoption landscape','I01','Conditional mean plotted directly'),('Figure 3','ONS_SECTOR_*','UK AI adoption landscape','N02','Single/multiple use-case components plotted'),('Figure 5','ONS_PURPOSE_*','Organisational value creation','N07','Purpose-by-size values plotted'),('Figure 7','ONS_HEADCOUNT_SIZE_*','Organisational conditions and governance','Extracted; not charted','Size-band headcount table retained'),('Figure 8','ONS_HEADCOUNT_OPS_*','Organisational conditions and governance','N08','Conditional outcome groups plotted'),('Figure 11','ONS_TRAINING_BARRIER','Organisational conditions and governance','N09','Barrier subgroup values plotted'),('Figure 12','ONS_TRAINING_SIZE_*','Organisational conditions and governance','Extracted; not charted','Size-band training table retained')]
    for table, metric, objective, visual, calc in ons:
        rows.append(['S03',table,metric,objective,'Supports adoption, value or distribution conditions','ONS figure CSV / extracted ONS table',calc,visual,'Moderate','Wave, subgroup, multiple-response or conditional caveat applies'])
    uk = pd.read_csv(PROCESSED / 'UKBDS_2026_Validated.csv')
    for r in uk.to_dict('records'):
        visual = 'N05' if r['metric_id'] in {'UKBDS_AI_POLICY_FORMAL','UKBDS_AI_POLICY_INFORMAL','UKBDS_AI_POLICY_NONE'} else 'Extracted; not charted'
        rows.append(['S04','Table 49',r['metric_id'],'Organisational conditions and governance','Policy context; not direct value sharing evidence','UKBDS_2026_Validated.csv','Central estimate; source-specific base',visual,'Moderate',r.get('caveat','Policy presence does not prove effectiveness')])
    for metric in ['BOE_PRODUCTIVITY_CONTEXT','BOE_EMPLOYMENT_CONTEXT']:
        rows.append(['S05','January 2026 DMP',metric,'Macroeconomic context','Context only; not direct AI evidence','BoE_January_2026_Context.csv','Reported contextual measure','Not visualised','Contextual','Excluded from main dashboard and dividend evidence'])
    return pd.DataFrame(rows, columns=['Source_ID','Table_or_Question_ID','Metric_ID','Research_Objective','Research_Question_Relevance','Dataset','Calculation','Visualisation_Status','Evidence_Strength','Limitations'])

def main() -> None:
    register = build_register()
    register.to_csv(DOCS / 'MASTER_REFERENCE_SOURCE_REGISTER.csv', index=False)
    mapping_frame = mapping()
    mapping_frame.to_csv(DOCS / 'SOURCE_TO_RESEARCH_OBJECTIVE_MAPPING.csv', index=False)
    inventory = []
    for path in sorted(RAW.rglob('*')):
        if path.is_file() and path.suffix.lower() in {'.ods','.xlsx'}:
            inventory.append({'source_file':str(path.relative_to(ROOT)), 'format':path.suffix.lower(), 'worksheet_inventory':sheets(path,'odf' if path.suffix.lower()=='.ods' else 'openpyxl')})
    exclusions = pd.DataFrame([
        ['S05','BoE general macro indicators','Not visualised','Context-only source; no direct AI distribution measure'],
        ['S03','ONS Figure 7 headcount by size','Not separately visualised','Figure 8 covers conditional operations context without duplicating size-band chart'],
        ['S03','ONS Figure 12 training by size','Not separately visualised','Figure 11 covers expertise-barrier training context; avoid duplication'],
        ['S02','PwC item denominators','Unavailable','No legitimate denominator estimation or inferential comparison'],
        ['S01','BIST 2025–2026 direct comparison','Provisional','Instrument and wording comparability not established'],
    ], columns=['Source_ID','Table_or_Measure','Decision','Reason'])
    with pd.ExcelWriter(DOCS / 'MASTER_REFERENCE_SOURCE_REGISTER.xlsx', engine='openpyxl') as writer:
        register.to_excel(writer, sheet_name='Source_Register', index=False)
        mapping_frame.to_excel(writer, sheet_name='Measure_Mapping', index=False)
        pd.DataFrame(inventory).to_excel(writer, sheet_name='Workbook_Inventory', index=False)
        exclusions.to_excel(writer, sheet_name='Excluded_or_Unresolved', index=False)
    print(f'Created register rows={len(register)}, mapping rows={len(mapping_frame)}, workbook files={len(inventory)}')

if __name__ == '__main__':
    main()
