% The AI Productivity Dividend: An Investigation into the Distribution of Productivity Gains Between UK Organisations and Employees
@ Puja Silwal (Student ID 2609644)
@ MSc Data Science and Artificial Intelligence, Computer Science, Leeds Trinity University
@ COM7203 Data Science and Visualisation — Assessment 2: Academic Paper

# Abstract

Artificial intelligence (AI) is usually justified to organisations as a productivity technology, and it is often assumed that the resulting gains will reach employees as well as employers. This paper asks to what extent AI-driven productivity gains in UK organisations translate into benefits for employees as well as employers. Its central argument is that creating value and sharing value are not the same thing, and that the evidence needed to show sharing is largely missing.

The objectives were to map the UK evidence on organisational value creation, to separate employee experience from employee value sharing, and to specify what a defensible test of sharing would require. The study is a secondary, descriptive analysis of four official or professional sources: the AI Adoption Survey 2026 (BIST), the ONS Business Insights and Conditions Survey, PwC UK’s Hopes and Fears Survey 2026 and the UK Business Data Survey 2026. Each source keeps its own population and denominator; no artificial employer–employee linkage is created. Values are read from the original files by tested Python code, and published confidence limits are used where they exist.

The findings show adoption among businesses with ten or more employees rising from 11.9% to 34.9% between September 2023 and June 2026. Among the 1,224 AI-using businesses in BIST, 71% report improved workforce productivity, but only 17% of the same respondents report improved staff retention or wellbeing, and only 21% report a productivity gain of 10% or more. AI-using workers report better work quality (70%) alongside heavier workloads (44%). Formal AI policies are rare outside large firms (5.2% overall; 56.0% in firms with 250 or more employees).

The paper contributes the Productivity Dividend Framework, an evidence-mapping device that separates value creation, employee experience and value sharing. It shows that the first is widely reported, the second is mixed, and the third is not measured in any current UK source. The main achievement is therefore an evidence-boundary finding, supported by a concrete measurement agenda for organisations and official statistics.

Index Terms: artificial intelligence, employee experience, productivity, value sharing

# Use of Generative AI

I used generative AI to:

- plan the project in stages and interpret the assessment brief and journal template (OpenAI Codex, GPT-5.6 and GPT-6 models, 8–9 December 2026; OpenAI, 2026);
- write and run the Python code for data extraction, validation, the notebook, the dashboard and the Power BI build (OpenAI Codex, 8–10 December 2026; Anthropic Claude Opus 5.5 via Claude Code, 10 December 2026; Anthropic, 2026);
- draft the text of this paper from my staged instructions and revise it after audits (OpenAI Codex, 9 December 2026);
- restructure, edit and fact-check the final version, add the additional source-table analysis, regenerate the figures and verify the references (Anthropic Claude Opus 5.5 via Claude Code, 10 December 2026).

The research question, the Productivity Dividend Framework and the question at the centre of the argument (if AI creates value, who benefits?) come from my Assessment 1 presentation. I directed the work through staged instructions, reviewed each output and decided which corrections to accept. Generative AI was not used as a source of data: every number reported here is read from the official files by tested code. The figures were produced by AI-written code and are labelled as such in Appendix A. Appendix B lists the dated AI sessions that provide evidence of this use.

# 1. Introduction

Productivity is the main language in which AI is sold to organisations. Business cases promise faster processes, fewer errors and more output from the same staff. Yet a productivity gain is not, in itself, a benefit to the people who produce it. The same improvement can reduce working hours, fund training or raise pay; it can equally raise output targets, shift checking work onto employees or accrue entirely to the organisation. Which of these happens is a question of distribution, not of technology.

This paper therefore asks: *to what extent do AI-driven productivity gains in UK organisations translate into benefits for employees as well as employers?* The question matters to three groups. Employers need to know whether AI business cases rest on assumptions about workforce goodwill that may not hold. Employees and their representatives need evidence on whether productivity claims are matched by improvements in their work. Policymakers need to know whether official statistics can monitor the distribution of AI gains at all.

The argument developed here is that creating value and sharing value are not the same thing. UK evidence on the first is now substantial; evidence on the second is almost absent. The problem is partly one of measurement: employer surveys and employee surveys use different populations, questions and denominators, so an employer’s productivity percentage cannot be set against a worker’s workload percentage to produce a “dividend”.

The paper makes three contributions. It brings together the main UK sources on AI and work without merging independent surveys into a fictitious respondent-level dataset. It exploits comparisons that *are* legitimate, in particular items asked of the same respondents within one survey, to test how far employer-reported gains extend to employee outcomes. And it proposes the Productivity Dividend Framework as an evidence map that shows which parts of the distributional argument are evidenced and which remain unknown. The framework is not a numerical index and makes no causal claim.

# 2. Background Reading and Research

## 2.1 Why measured productivity lags technology

The “productivity paradox” is a useful starting point. Brynjolfsson (1993) showed that heavy investment in information technology could coexist with weak measured productivity, because the benefits depended on organisational redesign, learning and better measurement. Brynjolfsson et al. (2021) later formalised this as a “productivity J-curve”: general-purpose technologies require large intangible investments, so measured productivity is understated early in adoption and overstated later. Two implications follow for AI. Reported organisational gains may precede anything visible in national statistics, and early self-reports may say more about expectations than about realised returns.

Experimental and field studies show that AI can raise performance in bounded tasks. In a study of 5,172 customer-support agents, Brynjolfsson et al. (2025) found that a generative-AI assistant raised issues resolved per hour by 15% on average, with the largest gains for less experienced workers. Noy and Zhang (2023) found in a preregistered experiment with 453 professionals that ChatGPT reduced the time taken on writing tasks and raised output quality. Dell’Acqua et al. (2023) add an important qualification: AI improved consultants’ performance on tasks inside its capability frontier but reduced accuracy on tasks outside it. These designs support causal claims about tasks, but over short horizons and on selected activities. They establish potential rather than realised organisational gains, and they do not show what happens to the resulting value inside an organisation.

## 2.2 Automation, tasks and the distribution of gains

Task-based theories of automation make distribution central. Acemoglu and Restrepo (2018, 2019a) distinguish the displacement of labour from tasks it previously performed from the creation of new tasks in which labour has a comparative advantage. When displacement outpaces reinstatement, productivity can rise while labour’s share of income falls (Acemoglu & Restrepo, 2019b). Autor et al. (2020) document a declining labour share in many advanced economies, driven largely by the reallocation of activity towards highly productive “superstar” firms with low labour shares. Productivity growth and worker gains can therefore diverge at both the task level and the firm level.

The first large study to link AI adoption to administrative labour-market records makes the point directly. Using Danish data, Humlum and Vestergaard (2025) find that most employers in exposed occupations had adopted chatbots and that workers reported productivity benefits, yet they estimate precise null effects on earnings and recorded hours. What changed was the content of jobs, through new tasks such as AI oversight. This is the closest existing evidence to the question posed here, and it suggests that reported productivity benefits need not translate into pay or time.

## 2.3 Work intensification, control and employee experience

A second literature explains why employee experience can diverge from productivity. Green (2004) showed that work in Britain intensified during the 1980s and 1990s, linking this to effort-biased technical change and to weakened worker bargaining power. Kellogg et al. (2020) describe how algorithmic systems allow employers to direct, evaluate and discipline work more closely, and how workers resist these forms of control. OECD (2024) presents workplace AI as a combination of opportunities and risks that depends on consultation, training and safeguards. Khalil et al. (2025), studying human-resource functions across organisational levels, similarly find that AI productivity effects are mediated by implementation choices and managerial practice.

Taken together, these studies suggest four distribution pathways. Under *augmentation*, output or quality rises and work becomes more skilled. Under *displacement*, labour demand or bargaining power weakens. Under *intensification*, throughput rises together with workload or monitoring. Under *retention*, the organisation keeps the surplus without changes to pay, hours or security. The pathways are not mutually exclusive, and the surveys used here cannot discriminate between them. They do, however, define what evidence would.

## 2.4 Research gap and the Productivity Dividend Framework

The literatures above observe different links in a chain. Experiments measure task productivity; economic theory explains distribution; official business surveys describe adoption and organisational outcomes; and employee surveys describe perceptions. None connects organisational gains to measured worker outcomes in the UK. The gap is therefore not another adoption statistic but an evidence architecture that would allow sharing to be observed.

The Productivity Dividend Framework (Table 1) responds to this gap. It separates three dimensions that are often treated as one: organisational value creation, employee experience and employee value sharing. A fourth domain, organisational conditions, captures the capabilities and governance that may shape whether value moves from the first dimension to the third. The framework deliberately refuses to combine these dimensions into a single score. Its contribution is to make the missing link visible and to specify the indicators that a future test would need.

Table 1. The Productivity Dividend Framework: dimensions, indicators and current UK evidence

| Dimension | What it captures | Indicators needed | Current UK evidence |
|---|---|---|---|
| Organisational value creation | Gains to the organisation | Output, process efficiency, cost, quality | Reported (BIST); not audited |
| Employee experience | How AI changes work for employees | Work quality, skills, workload, complexity | Reported (PwC); item bases unpublished |
| Employee value sharing | Whether gains reach employees | Pay, hours, workload at fixed output, training, security, voice | Not measured in any current UK source |
| Organisational conditions | What may enable sharing | Skills, policy, training, consultation | Partial (BIST, ONS, UKBDS) |

# 3. Methodology

## 3.1 Investigation Design

The investigation follows an adapted CRISP-DM cycle (Chapman et al., 2000). The cycle covers problem understanding, data understanding, preparation, analysis, evaluation and reporting, with the evaluation stage used to test claims against source wording. The design is a secondary, descriptive and comparative synthesis of independently collected surveys. It suits the aim of mapping what the UK evidence can and cannot show. It cannot estimate the causal effect of AI on productivity or on employee welfare.

Three alternative designs were considered and rejected on validity grounds. A matched employer–employee panel would allow organisational gains to be compared with worker outcomes, but no such linked data exists in the available sources. A quasi-experimental design comparing adopters with non-adopters would require a credible counterfactual and treatment timing, which repeated cross-sections and single-year surveys do not provide. Regression or machine-learning models fitted across sources would add apparent sophistication while ignoring the fact that the sources describe different populations. The analysis therefore uses descriptive statistics where they are valid and makes inferential boundaries explicit where they are not.

## 3.2 Data Sources

Table 2 summarises the evidence base. Four sources carry the analysis; the Bank of England Decision Maker Panel (Bank of England, 2026) is used only as macroeconomic context and is not treated as evidence of AI effects.

Table 2. Evidence base: populations, bases and roles in the analysis

| Source | Population and base | Measures used | Role |
|---|---|---|---|
| BIST: AI Adoption Survey 2026 (Department for Business, Innovation, Science and Trade, 2026) | UK businesses with 5+ employees; 3,503 interviews; 1,224 AI users (unweighted) | Impacts, productivity change, costs, motives, barriers | Value creation; conditions |
| ONS BICS, *Artificial intelligence in UK businesses: 2023 to 2026* (Office for National Statistics, 2026) | UK businesses with 10+ employees; 12 waves; bases not published in release | Adoption trend, sector, headcount, training | Diffusion; conditions |
| PwC UK *Hopes and Fears Survey 2026* (PwC UK, 2026) | 2,023 UK workers; AI-user item bases not published | Work quality, skills, value, workload, complexity | Employee experience |
| UK Business Data Survey 2026, Table 49 (DCMS & DSIT, 2026) | AI-using UK businesses; 1,870 (unweighted); 95% confidence limits published | Formal, informal or no AI policy | Conditions |

Each source has a distinct weakness. The BIST adoption field in the project’s processed record (32%) could not be reconciled with the published Table 3, which reports 29% of businesses as having adopted AI and 5% as adopting, so the 32% figure is treated as provisional and not used. The ONS release publishes point estimates without sampling errors. The PwC results come from a public release rather than microdata, so item-level denominators are unknown. UKBDS describes policy presence, not policy quality.

## 3.3 Data Preparation

Original ODS, XLSX and CSV files were preserved with SHA-256 checksums. Python code extracts each value directly from the original tables, including every response option, its weighted share and the unweighted and weighted bases. An automated pytest suite then reconciles the processed values with the raw files and checks the paper figures and the dashboard. Missing or suppressed cells were left missing rather than set to zero. A malformed PwC CSV was preserved unchanged, and a corrected version was rebuilt from the official release. Denominators that the publishers do not report were not estimated.

## 3.4 Analytical Techniques

The analysis uses published percentages, same-base comparisons within a single survey, published 95% confidence limits (UKBDS), and descriptive trend summaries. For the ONS series, linear and log-odds trends were fitted to the twelve published wave estimates, and same-quarter year-on-year changes were calculated to avoid seasonal effects in wave timing. These summaries describe published point estimates. Because ONS does not publish sampling errors in this release, they are not significance tests.

Comparisons are restricted to those the data supports. Items from the same BIST question share one respondent base, so their percentages can be compared directly; they remain multiple-response shares rather than parts of one total. Percentages from different surveys are never subtracted, combined or treated as the same population.

Python (pandas, matplotlib, Plotly Dash) was chosen over a spreadsheet- or dashboard-only workflow because it makes every extraction step testable and every figure reproducible byte for byte. The Power BI and Dash dashboards are presentation layers for exploration. They are useful for communicating source-specific views, but their convenience also makes it easy to place different populations side by side on the same axis, which is why the analytical source of truth remains the tested code.

## 3.5 Ethical and Legal Considerations

All data are published aggregate statistics, reused under their stated terms (the Open Government Licence v3.0 for government sources). No personal data were processed, so UK GDPR obligations did not arise in this analysis. Aggregate data still carry ethical risk. Organisations and workers can be misrepresented if a reported percentage is presented as a universal gain, or if employee concerns are read as resistance to innovation. The paper therefore attributes every figure to its source and population, uses calibrated language, and treats the absence of a sharing measure as a data gap rather than evidence that sharing did not occur.

Self-reported measures carry their own bias. Managers answering a government survey may overstate benefits, and workers’ perceptions may reflect framing and common-method effects. The linked measurement proposed in Section 5 would raise further obligations. Workload, performance and pay data become sensitive once linked, so such a system would need data minimisation, purpose limitation, access controls and genuine worker participation. Without them, a tool designed to diagnose the distribution of gains could become a further instrument of the algorithmic control described by Kellogg et al. (2020).

# 4. Discussion and Findings

## 4.1 Adoption is accelerating but uneven

Among UK businesses with ten or more employees, reported AI use rose from 11.9% in the September 2023 wave to 34.9% in June 2026, almost a threefold increase (Figure 1). The pace has quickened. Same-quarter year-on-year increases were 5.9–6.8 percentage points to March 2025 and 9.4–11.5 points thereafter. A linear trend fitted to the first six waves gives 5.8 points a year, against 10.8 for the last six. On the log-odds scale, however, the growth rate changed much less (0.46 to 0.54 per year). This is the pattern expected in the early, steep part of a logistic diffusion curve rather than a structural break. Adoption is also highly uneven. Across thirteen sectors the median rate is 22.0%, but information and communication reaches 58.3% while construction stands at 13.0%.

![Figure 1. Share of UK businesses (10+ employees) reporting AI use, by ONS BICS wave, September 2023–June 2026. Source: Office for National Statistics (2026), Figure 1; weighted estimates; repeated cross-sections, not a panel.](outputs/charts/paper/P01_ONS_adoption_trend.png)

Adoption is a decision to invest, not evidence of a productivity gain. What the trend establishes is that the distribution question is becoming more pressing: within three years, AI has moved from a minority practice to one used by roughly a third of larger businesses, while the evidence on who benefits has not kept pace.

## 4.2 Value creation is widely reported but mostly modest

BIST provides the most direct evidence of organisational value. Among AI-using businesses, 71% report improved workforce productivity and 60% new or more flexible processes (Figure 2a). These are substantial shares, and they are consistent with the field evidence reviewed in Section 2.1.

![Figure 2. Reported impacts of AI among AI-using UK businesses: (a) impacts so far, multiple response; (b) reported percentage change in employee productivity. Source: Department for Business, Innovation, Science and Trade (2026), Tables 65 and 68; same respondents (unweighted base 1,224).](outputs/charts/paper/P02_BIST_reported_impacts.png)

The magnitude question tells a more cautious story. When the same businesses were asked by how much employee productivity had changed, 50% reported an increase, but most of these increases were below 10%. Only 21% reported a gain of 10% or more, while 42% reported no change (Figure 2b). This is well below the 15% average gain that Brynjolfsson et al. (2025) measured within a single task. The difference is expected: gains on individual tasks are diluted when AI touches only part of the work, which is the gap between task and organisational productivity noted in Section 2.1. Costs are similarly mixed: 24% report reduced operating costs, 9% report increased costs and 64% report no effect. The gap between 71% (a yes/no impact) and 50% (a quantified change) is itself informative. Productivity claims are sensitive to how the question is asked, which is consistent with the J-curve argument that early self-reports run ahead of measured returns (Brynjolfsson et al., 2021). An alternative explanation is that some businesses count time saved on particular tasks as “improved productivity” even where overall output has not changed. Either way, the evidence supports widespread but mostly modest reported value creation, not a large and settled productivity effect.

## 4.3 Employers report productivity far more often than employee benefit

Because the BIST impact question offers both organisational and employee-facing outcomes to the same respondents, it permits a comparison that cross-survey analysis cannot. Improved workforce productivity is reported by 71% of AI-using businesses, but improved staff retention or wellbeing by only 17% (Figure 2a). The motives point the same way. Among businesses using or planning to use AI, 71% cite efficiency or productivity as a main reason, compared with 27% citing employee experience or the removal of repetitive tasks.

This is the strongest within-source evidence in the study for the central argument. In employers’ own accounts, productivity is the dominant outcome and benefits to staff are a secondary one. The comparison has limits: wellbeing is a narrower construct than “benefit”, and employers may be poorly placed to observe it. Even so, the asymmetry is difficult to reconcile with an assumption that productivity gains are routinely shared. It is consistent with Humlum and Vestergaard’s (2025) finding that reported productivity benefits did not reach earnings or hours.

## 4.4 Employee experience combines benefits and demands

PwC’s worker survey gives the employee side, though not the sharing side. Among UK workers who use AI, 70% say it has improved the quality of their work, 63% that it lets them use more of their skills and 58% that it increases the value they bring to their employer (Figure 3). These responses fit the augmentation pathway and echo the experimental evidence (Brynjolfsson et al., 2025; Noy & Zhang, 2023).

![Figure 3. Experience of AI among UK workers who use it. Source: PwC UK (2026); 2,023 UK workers surveyed; item-level bases for AI users are not published, so the items are separate measures, not shares of one total.](outputs/charts/paper/P03_PwC_employee_experience.png)

At the same time, 45% report that their role has become more complex and 44% that their workload has increased. Better work and more work can coexist: a worker may produce higher-quality output while checking AI outputs, learning new tools and absorbing higher expectations. This combination is what the intensification pathway predicts (Green, 2004). Because item-level denominators are unpublished, it is not legitimate to infer that the same workers experience both, or to subtract 44% from 70% to obtain a “net benefit”. The responses also say nothing about pay, hours or security. Selection matters too. The items describe workers who use AI, and those with poor experiences may have stopped using it, so the positive items may overstate the experience of the wider workforce. Notably, the item “AI increases the value I bring to my employer” is itself a statement about value *creation*: it shows that workers see their contribution rising, not that they share in it.

## 4.5 Conditions that may shape sharing

The evidence on organisational conditions suggests where sharing might be shaped, without testing it. Among AI-using businesses, the most common constraints are limited AI skills (67%), limited knowledge of how AI could help (64%) and concerns about bias or accuracy (56%) (Figure 4). Only 18% cite employees’ concerns about job security or workload, which suggests that, from the employer’s perspective, worker experience is a minor barrier compared with capability and trust.

![Figure 4. Factors limiting AI adoption cited by AI-using UK businesses (multiple response). Source: Department for Business, Innovation, Science and Trade (2026), Table 60; unweighted base 1,224.](outputs/charts/paper/P04_BIST_constraints.png)

Governance is thin. Only 5.2% of AI-using businesses have a formal written AI policy (95% CI 3.4–7.1%) and 12.1% have informal guidance, while 81.9% have neither (Figure 5). The published confidence limits allow one firm inference: formal policy rises steeply with size, from 7.8% (6.0–9.7%) in micro businesses to 56.0% (45.8–66.1%) in large ones, and these intervals do not overlap. Policy presence is not policy quality. A formal policy may be unenforced or written without worker input. Even so, most small AI users have no written framework within which the distribution of gains could be discussed.

![Figure 5. AI policy status of AI-using UK businesses by size, with published 95% confidence intervals. Source: DCMS & DSIT (2026), UK Business Data Survey Table 49; unweighted bases shown.](outputs/charts/paper/P05_UKBDS_policy_by_size.png)

The ONS conditional measures need particular care. Among businesses using AI to improve operations, 63.1% of valid responses report no change in headcount, 6.2% a reduction and 1.1% an increase. The corresponding figures for businesses using AI only for other purposes are 51.6%, 2.7% and 1.8% (Figure 6). The difference in reductions is consistent with a displacement pathway in operational uses. However, no sampling errors are published, the two groups differ in size and sector, and the question asks about any headcount change rather than change caused by AI. The figures cannot show that AI caused employment change.

![Figure 6. Reported change in workforce headcount among AI-using businesses, by whether AI is used to improve operations, June 2026. Source: Office for National Statistics (2026), Figure 8; valid responses excluding “not sure” and “not applicable”; descriptive association only.](outputs/charts/paper/P06_ONS_headcount_by_purpose.png)

Training is the most common response to skills gaps: 62.0% of businesses citing a lack of AI expertise train or retrain existing staff, against 26.4% of businesses reporting no barriers (Figure 7). Businesses reporting no barriers are, however, more likely to automate or replace roles (17.0% against 12.2%). One interpretation is that firms without capability constraints move more quickly from augmentation towards substitution. Training is an investment in workers, but it is not in itself a share of the productivity gain. Without data on who pays for it and whether it leads to better jobs, it remains a condition rather than an outcome.

![Figure 7. Approaches to integrating AI-related skills, by whether businesses cite a lack of AI expertise as a barrier, June 2026 (multiple response). Source: Office for National Statistics (2026), Figure 11; businesses with 10+ employees.](outputs/charts/paper/P07_ONS_training_by_barrier.png)

## 4.6 Evaluating the framework and the investigation

Mapped onto the Productivity Dividend Framework, the evidence is strongly asymmetric. Value creation is widely reported but modest in magnitude and unaudited. Employee experience is mixed: quality and skills rise alongside complexity and workload. Value sharing is not measured anywhere in the UK sources, and the only same-base comparison available, productivity against staff wellbeing, points away from routine sharing. The framework’s value lies in exposing this asymmetry. A composite “dividend score” would have required common populations, consistent denominators and a weighting scheme, none of which exists. Such a score would have presented false precision in place of an unknown.

The investigation has clear limits. All outcome measures are self-reported, and the sources cover different populations and periods. The PwC figures rest on a press release, and only UKBDS publishes uncertainty. The same-base BIST comparison is the most robust result, but it reflects employers’ perceptions of staff outcomes rather than measured outcomes for employees. A more ambitious design, linking firm-level AI adoption to employee pay and hours records, was not feasible with public data. Its absence is the paper’s central finding rather than an oversight. The central argument would be weakened by evidence that AI adopters raised pay or reduced hours relative to comparable non-adopters. The Danish evidence points the other way (Humlum & Vestergaard, 2025), but no equivalent UK test exists.

# 5. Conclusions and Recommendations

## 5.1 Conclusion

This paper asked to what extent AI-driven productivity gains in UK organisations translate into benefits for employees as well as employers. The answer the evidence supports is qualified.

- **Value creation is real but modest.** AI adoption has almost tripled since 2023 and most adopters report productivity improvements, but only about a fifth report gains of 10% or more.
- **Employee experience is mixed.** Better work quality and skills use coexist with greater complexity and workload.
- **Value sharing is unmeasured.** No UK source observes it directly. The one legitimate within-survey comparison shows employers reporting productivity gains four times as often as improvements to staff retention or wellbeing.

AI-related value creation and some employee benefits therefore coexist, but there is no evidence that productivity gains are being systematically converted into pay, time, security or reduced workload. Creating value and sharing value are not the same thing, and current UK statistics measure only the first.

## 5.2 Recommendations

**Employers** should decide, before deployment, where the capacity released by AI is meant to go: shorter hours, development time, quality, pay or additional output. They should then measure it, reporting output alongside workload, working time, error-correction effort and training access. A review should be triggered when workload or correction effort rises without an agreed employee benefit.

**Managers and worker representatives** should involve staff in task redesign and protect learning time. They should also watch for checking and exception-handling work being shifted onto employees unseen. Given that only 5% of AI-using businesses have a formal policy, a short written AI policy that includes worker consultation would be a realistic first step for most firms.

**Policymakers and statistical producers** should add distributional items to existing surveys. BIST could ask about changes to hours, pay and workload alongside productivity, and the ONS and DSIT surveys should publish item-level bases and confidence intervals. Separate employer and worker instruments are appropriate, but they should share harmonised concepts.

## 5.3 Future research

Testing whether value creation becomes value sharing requires matched employer–employee data, as Humlum and Vestergaard (2025) demonstrate. A UK study should link firm-level adoption to payroll records on earnings and hours and to worker surveys on workload, autonomy and training. Quasi-experimental identification could exploit variation in adoption timing. Only such a design could tell apart the augmentation, intensification, displacement and retention pathways that the present evidence can describe but not distinguish.

# References

Acemoglu, D., & Restrepo, P. (2018). The race between man and machine: Implications of technology for growth, factor shares, and employment. *American Economic Review, 108*(6), 1488–1542. https://doi.org/10.1257/aer.20160696

Acemoglu, D., & Restrepo, P. (2019a). Artificial intelligence, automation, and work. In A. Agrawal, J. Gans, & A. Goldfarb (Eds.), *The economics of artificial intelligence: An agenda* (pp. 197–236). University of Chicago Press. https://doi.org/10.7208/chicago/9780226613475.003.0008

Acemoglu, D., & Restrepo, P. (2019b). Automation and new tasks: How technology displaces and reinstates labor. *Journal of Economic Perspectives, 33*(2), 3–30. https://doi.org/10.1257/jep.33.2.3

Anthropic. (2026). *Claude Code* (Claude Opus 5.5) [Large language model coding assistant]. https://www.anthropic.com/claude-code

Autor, D., Dorn, D., Katz, L. F., Patterson, C., & Van Reenen, J. (2020). The fall of the labor share and the rise of superstar firms. *The Quarterly Journal of Economics, 135*(2), 645–709. https://doi.org/10.1093/qje/qjaa004

Bank of England. (2026, February 5). *Monthly Decision Maker Panel data – January 2026*. https://www.bankofengland.co.uk/decision-maker-panel/2026/january-2026

Brynjolfsson, E. (1993). The productivity paradox of information technology. *Communications of the ACM, 36*(12), 66–77. https://doi.org/10.1145/163298.163309

Brynjolfsson, E., Li, D., & Raymond, L. R. (2025). Generative AI at work. *The Quarterly Journal of Economics, 140*(2), 889–942. https://doi.org/10.1093/qje/qjae044

Brynjolfsson, E., Rock, D., & Syverson, C. (2021). The productivity J-curve: How intangibles complement general purpose technologies. *American Economic Journal: Macroeconomics, 13*(1), 333–372. https://doi.org/10.1257/mac.20180386

Chapman, P., Clinton, J., Kerber, R., Khabaza, T., Reinartz, T., Shearer, C., & Wirth, R. (2000). *CRISP-DM 1.0: Step-by-step data mining guide*. SPSS.

Dell’Acqua, F., McFowland, E., III, Mollick, E., Lifshitz-Assaf, H., Kellogg, K., Rajendran, S., Krayer, L., Candelon, F., & Lakhani, K. R. (2023). *Navigating the jagged technological frontier: Field experimental evidence of the effects of AI on knowledge worker productivity and quality* (Harvard Business School Working Paper No. 24-013). Harvard Business School. https://www.hbs.edu/ris/download.aspx?name=24-013.pdf

Department for Business, Innovation, Science and Trade. (2026, October 29). *AI adoption survey 2026*. GOV.UK. https://www.gov.uk/government/publications/ai-adoption-survey-2026

Department for Digital, Culture, Media and Sport & Department for Science, Innovation and Technology. (2026, June 18). *UK business data survey 2026* [Official statistics]. GOV.UK. https://www.gov.uk/government/statistics/uk-business-data-survey-2026

Green, F. (2004). Why has work effort become more intense? *Industrial Relations: A Journal of Economy and Society, 43*(4), 709–741. https://doi.org/10.1111/j.0019-8676.2004.00359.x

Humlum, A., & Vestergaard, E. (2025). *Still waters, rapid currents: Early labor market transformation under generative AI* (NBER Working Paper No. 33777). National Bureau of Economic Research. https://doi.org/10.3386/w33777

Kellogg, K. C., Valentine, M. A., & Christin, A. (2020). Algorithms at work: The new contested terrain of control. *Academy of Management Annals, 14*(1), 366–410. https://doi.org/10.5465/annals.2018.0174

Khalil, A., Agarwal, R., Yaqub, M. Z., & Papa, A. (2025). Unlocking the AI-productivity paradox in HR: Qualitative insights across organizational levels. *Journal of Business Research, 199*, Article 115456. https://doi.org/10.1016/j.jbusres.2025.115456

Noy, S., & Zhang, W. (2023). Experimental evidence on the productivity effects of generative artificial intelligence. *Science, 381*(6654), 187–192. https://doi.org/10.1126/science.adh2586

OECD. (2024). *Using AI in the workplace: Opportunities, risks and policy responses* (OECD Artificial Intelligence Papers). OECD Publishing. https://doi.org/10.1787/73d417f9-en

Office for National Statistics. (2026, July 20). *Artificial intelligence in UK businesses: 2023 to 2026*. https://www.ons.gov.uk/businessindustryandtrade/business/businessservices/articles/artificialintelligenceinukbusinesses/2023to2026

OpenAI. (2026). *Codex* (GPT-5.6 and GPT-6) [Large language model coding agent]. https://openai.com/codex/

PwC UK. (2026, June 17). *UK hopes and fears survey 2026: AI transformation*. https://www.pwc.co.uk/services/human-resource-services/insights/uk-hopes-and-fears-survey/2026/ai-transformation.html

# Appendix A: Figure, Table and Evidence Traceability

Every figure was generated by `python -m src.paper_charts` from the validated processed tables or the original source files, using code written with generative-AI assistance (see the Use of Generative AI statement). Embedded images are verified byte for byte against the generator by `python -m src.paper_figures`, and the values are reconciled with the raw files by the automated test suite.

| Item | Source table | Population and base | Project file | Principal caveat |
|---|---|---|---|---|
| Figure 1 | ONS Figure 1 | Businesses 10+ employees; 12 waves | figure1_adoption_trend.csv | Repeated cross-sections; no sampling errors published |
| Figure 2 | BIST Tables 65, 68 | AI users; unweighted 1,224 | BIST_2026_Detail.csv | Self-reported; multiple response in (a) |
| Figure 3 | PwC release | AI-using UK workers; 2,023 surveyed | PwC_UK_2026_Validated_v2.csv | Item bases unpublished |
| Figure 4 | BIST Table 60 | AI users; unweighted 1,224 | BIST_2026_Detail.csv | Multiple response |
| Figure 5 | UKBDS Table 49 (with confidence limits) | AI-using businesses; 1,870 | UKBDS_2026_Policy_CI.csv | Presence, not quality, of policy |
| Figure 6 | ONS Figure 8 | AI users; valid responses | figure8_headcount_operations.csv | Not evidence of AI-caused change |
| Figure 7 | ONS Figure 11 | Businesses 10+ employees | figure11_training_by_expertise_barrier.csv | Multiple response; subgroup bases differ |
| Trend statistics | ONS Figure 1 | As Figure 1 | ons_trend_robustness.csv | Descriptive fits to point estimates |
| Table 2 bases | BIST Table 3; UKBDS Table 49 | As stated | BIST_2026_Detail.csv; UKBDS_2026_Policy_CI.csv | Unweighted bases rounded by UKBDS |

<<pagebreak>>

# Appendix B: Generative AI Use Record

The sessions below are taken from the tools’ own dated session logs. The full prompt-and-response transcripts, exported from those logs without alteration, accompany this paper as evidence of AI use.

| Date | Tool and model | Session log | Use |
|---|---|---|---|
| 8 Dec 2026 | OpenAI Codex (GPT-5.6) | rollout-2026-12-08T20-59-51 | Brief and template analysis; workspace set-up; data acquisition and validation; analytical design; Power BI build |
| 9 Dec 2026 | OpenAI Codex (GPT-5.6) | rollout-2026-12-08T20-59-51 (continued) | Python notebook and visualisations; reference register; drafting the paper (Stage 10); audits and revisions; GitHub release |
| 9 Dec 2026 | OpenAI Codex (GPT-5.6) | rollout-2026-12-09T16-23-49 | Distinction-level review and revision of the paper |
| 10 Dec 2026 | OpenAI Codex (GPT-6) | rollout-2026-12-10T12-09-22 | Visualisation evidence check; figure restoration |
| 10 Dec 2026 | Anthropic Claude Opus 5.5 (Claude Code) | Claude Code session 6506d9c8 | Pipeline, notebook and dashboard corrections and tests; final audit; source-table analysis; figure regeneration; reference verification; restructuring and editing of this paper |
