from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / 'documentation'
DATA = ROOT / 'data' / 'processed'

def read(name):
    return pd.read_csv(DATA / name)

def value(frame, metric):
    x = frame.loc[frame.metric_id.eq(metric), 'value'].tolist()
    return ', '.join(str(v) for v in x) if x else 'not present'

bist = read('BIST_2026_Validated.csv')
ons = read('ONS_2023_2026_Validated.csv')
pwc = read('PwC_UK_2026_Validated_v2.csv')
ukbds = read('UKBDS_2026_Validated.csv')

rows = [
['O1','A','How is AI adoption progressing across UK organisations?','ONS','Figure 1; AI adoption trend','ONS adoption percentage by wave','UK businesses with 10+ employees; weighted wave respondents','12 wave observations','Wave-specific weighted estimates rise across observed waves.','Descriptive trend, not causal; waves are not an identical panel.','Introduction / Findings','N01 / V01'],
['O1','A','How is AI adoption progressing across UK organisations?','ONS','Figure 3; sector comparison','Sector adoption/use-case categories','10+ employee businesses; latest wave; sector respondents','13 sectors / 26 plotted components','Adoption is heterogeneous by industry.','Sector differences do not show productivity or employee benefit; categories may overlap.','Background / Findings','N02 / V02'],
['O1','A','How is AI adoption progressing across UK organisations?','ONS','Figure 2; average technologies among adopters','Average number of AI technologies','AI-adopting businesses; conditional mean','12 wave observations','Adoption intensity changes across waves.','Technology count is not output or productivity.','Findings','I01 / V03'],
['O1','A','How is AI adoption progressing across UK organisations?','ONS','Figure 5; purpose by business size','Purpose: improve business operations','AI-using 10+ employee businesses; valid responses; multiple response','20 observations (4 x 5)','Reported purposes vary by employment-size band.','Categories are not mutually exclusive.','Findings','N07 / V04'],
['O2','B','What organisational value are businesses reporting?','BIST / DSIT','2026 Tables; productivity/process questions','BIST26_WORKFORCE_PRODUCTIVITY; BIST26_PROCESS; BIST26_PRODUCTIVITY','AI-using respondents; item-specific weighted bases',f'Workforce productivity={value(bist,"BIST26_WORKFORCE_PRODUCTIVITY")}%; process={value(bist,"BIST26_PROCESS")}%; overall={value(bist,"BIST26_PRODUCTIVITY")}%','Employers report distinct forms of organisational value creation.','Self-reported, not audited productivity; do not combine as an index.','Findings / Discussion','N03 / V05'],
['O2','B','What organisational value are businesses reporting?','BIST / DSIT','2026 Tables; cost outcome questions','BIST26_COST_REDUCTION; BIST26_COST_NO_EFFECT','AI-using respondents; item-specific weighted bases',f'Cost reduction={value(bist,"BIST26_COST_REDUCTION")}%; no immediate effect={value(bist,"BIST26_COST_NO_EFFECT")}%','Cost outcomes are asymmetric and construct-specific.','Cost reduction does not demonstrate employee sharing; no dividend score.','Discussion','N03 / V06'],
['O2','B','What organisational value are businesses reporting?','ONS','Figure 8; headcount after AI purpose','Headcount unchanged/reduced/increased','AI businesses improving operations; conditional valid responses','6 observations (3 x 2)','Employment context conditional on reported AI purpose.','Cannot establish AI-caused employment change.','Discussion','N08 / V07'],
['O3','C','What benefits and costs are employees experiencing?','PwC','UK 2026 Hopes and Fears; item-level measures','PWC01-PWC20 employee experience measures','UK workers; item-specific denominators unavailable','20 validated item values','Employee experiences are mixed across quality, skills, workload, complexity and confidence.','No common denominator should be assumed; not a matched panel.','Findings','N04 / V08'],
['O3','C','What benefits and costs are employees experiencing?','PwC','UK 2026 Hopes and Fears; work-quality/value items','PWC06; PWC08','UK workers; item-specific denominators unavailable',f'PWC06={value(pwc,"PWC06")}%; PWC08={value(pwc,"PWC08")}%','Selected work-quality/value perceptions coexist.','Experience is not organisational redistribution or value sharing.','Findings / Discussion','N10 / V08'],
['O3','C','What benefits and costs are employees experiencing?','PwC','UK 2026 Hopes and Fears; work-condition items','PWC07; PWC09; PWC10; PWC20','UK workers; item-specific denominators unavailable','Four approved work-condition indicators','Skills, workload and role-complexity experiences can coexist.','Item-specific bases remain unresolved; no aggregation.','Discussion','N11 / V09'],
['O4','D','What organisational conditions may influence distribution of AI-related gains?','BIST / DSIT','2026 Tables; constraints','BIST26_SKILLS_LIMITATION; BIST26_BIAS_ACCURACY','AI-using respondents; item-specific weighted bases; multiple response possible',f'Skills limitation={value(bist,"BIST26_SKILLS_LIMITATION")}%; bias/accuracy={value(bist,"BIST26_BIAS_ACCURACY")}%','Skills and trust/accuracy concerns are reported constraints.','Perceptions do not prove harm or distributional outcomes.','Findings / Discussion','N12 / V10'],
['O4','D','What organisational conditions may influence distribution of AI-related gains?','ONS','Figures 11-12; training and expertise barrier','Training response by expertise barrier','Relevant ONS subgroups; multiple responses; subgroup bases','8 observations','Training response differs by organisational condition/subgroup.','Subgroup percentages do not share a universal denominator.','Discussion','N09 / V11'],
['O4','D','What organisational conditions may influence distribution of AI-related gains?','UKBDS','Table 49; Q_AI_POLICY','Formal policy; informal policy; no policy','AI-using UK businesses; unweighted base 1,870',f'Formal={value(ukbds,"UKBDS_FORMAL_POLICY")}%; informal={value(ukbds,"UKBDS_INFORMAL_POLICY")}%; no policy={value(ukbds,"UKBDS_NO_POLICY")}%','Policy presence indicates governance capacity, not quality or implementation.','Does not establish employee protection or benefit sharing.','Discussion','N05 / V12'],
['O5','E','What can the evidence establish about employee value sharing?','Cross-source evidence map','Productivity Dividend Framework; qualitative map','Organisational value creation; employee experience; employee value sharing','Source-specific populations and denominators remain separate','Value creation and experience observed; direct sharing measure absent','Creating value and sharing value are analytically distinct.','No matched employer-employee data or direct redistribution measure; no causal claim or numerical score.','Discussion / Conclusions / Recommendations','N04/N10/N11; Page 5 / V13']]

columns = ['objective_id','sub_question','research_question_or_subquestion','source','original_table_or_question','measure','population_and_denominator','key_result','appropriate_interpretation','limitation','planned_paper_section','figure_id']
matrix = pd.DataFrame(rows, columns=columns)
output = DOC / 'FINAL_EVIDENCE_TO_RESEARCH_QUESTION_MATRIX.xlsx'
book = Workbook(); sheet = book.active; sheet.title = 'Evidence_Matrix'
for i, name in enumerate(columns, 1):
    cell = sheet.cell(1, i, name); cell.font = Font(bold=True, color='FFFFFF'); cell.fill = PatternFill('solid', fgColor='1F4E78')
for row in matrix.itertuples(index=False): sheet.append(list(row))
for row in sheet.iter_rows():
    for cell in row: cell.alignment = Alignment(wrap_text=True, vertical='top')
sheet.freeze_panes = 'A2'; sheet.auto_filter.ref = sheet.dimensions
for i, width in enumerate([14,14,42,18,34,38,48,38,48,52,30,18], 1): sheet.column_dimensions[get_column_letter(i)].width = width
summary = book.create_sheet('Direct_Objectives')
for row in [['Objective','Directly answerable?','Evidence status','Reason'],['O1 Adoption progression','Yes, descriptively','Strong','ONS wave, sector, intensity and purpose measures are available.'],['O2 Organisational value creation','Yes, cautiously','Moderate','BIST and ONS provide self-reports, not audited causal productivity.'],['O3 Employee experience','Yes, cautiously','Moderate','PwC provides item-level measures, but item denominators are unresolved.'],['O4 Organisational conditions','Yes, descriptively','Moderate','BIST, ONS and UKBDS cover skills, training and governance.'],['O5 Employee value sharing','No','Unavailable','No matched employer-employee evidence or direct redistribution measure.']]: summary.append(row)
for cell in summary[1]: cell.font = Font(bold=True, color='FFFFFF'); cell.fill = PatternFill('solid', fgColor='1F4E78')
for col, width in zip('ABCD', [28,24,24,90]): summary.column_dimensions[col].width = width
for row in summary.iter_rows():
    for cell in row: cell.alignment = Alignment(wrap_text=True, vertical='top')
summary.freeze_panes = 'A2'; book.save(output)
print('Created', output, 'with', len(matrix), 'evidence rows')
