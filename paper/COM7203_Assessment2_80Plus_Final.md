# The AI Productivity Dividend: An Investigation into the Distribution of Productivity Gains Between UK Organisations and Employees

**Student:** Puja Silwal  
**Student ID:** 2609644  
**Programme:** MSc Data Science and Artificial Intelligence  
**University:** Leeds Trinity University  
**Module:** COM7203  
**Assessment:** Assessment 2

**COM7203 Assessment 2 — Academic Paper**
**Research question:** To what extent do AI-driven productivity gains in UK organisations translate into benefits for employees as well as employers?  
**Central argument:** Creating value and sharing value are not the same thing.

## Abstract

Artificial intelligence is frequently presented as a productivity technology whose benefits will be shared by organisations and workers. This paper investigates whether the available UK evidence supports that expectation. It uses a source-specific secondary quantitative design combining the Department for Science, Innovation and Technology’s AI Adoption Survey 2026 (BIST), Office for National Statistics evidence on artificial intelligence in UK businesses, PwC UK’s 2026 Hopes and Fears employee survey, and the UK Business Data Survey 2026 (UKBDS). The analysis preserves each source’s population, denominator and measurement design rather than constructing a fictitious common respondent dataset. The evidence indicates increasing business adoption, employer-reported improvements in workforce productivity and processes, and mixed employee experiences involving work quality, skills, workload and role complexity. However, these evidence streams do not measure the same populations or outcomes. In particular, the available data does not show whether reported organisational gains were converted into lower workloads, improved pay, greater autonomy, development opportunities or other tangible employee benefits. The paper therefore introduces the Productivity Dividend Framework as a conceptual distinction between organisational value creation, employee experience and employee value sharing. It concludes that AI-related value creation and some employee benefits may coexist, but the extent of employee value sharing cannot be established from the current evidence. The strongest contribution is consequently an evidence-boundary finding and a research agenda for matched employer–employee measurement.

The study therefore treats the absence of a direct sharing measure as a substantive finding rather than a minor technical limitation. It proposes a practical evidence architecture for future work: organisational output and cost measures should be collected alongside workload, working time, skills, autonomy, pay, training and worker-participation indicators. This approach avoids false precision while retaining the practical value of comparing what organisations report with what workers experience. Its objectives are to map reported organisational value creation, distinguish employee experience from employee value sharing, and identify the measures and governance conditions required for a defensible future test.

**Index terms:** artificial intelligence; employee experience; productivity; value sharing

## Generative AI declaration

Generative-AI assistance was used during project development for document and source audits, research planning, code and documentation support, literature-search assistance, drafting support and consistency checks. The project’s source files, analytical definitions, data transformations, evidence limitations and interpretations were independently checked against the preserved source materials and project validation records. Generative AI was not treated as an authoritative data source, and no claim is made that AI assistance was absent. The final author remains responsible for the accuracy, argument, citations, interpretation and submitted work.

## 1. Introduction

Artificial intelligence has moved from a specialist technology to an organisational capability. Businesses increasingly use AI for operational tasks, information processing, customer support, forecasting and content production. The policy and management case for adoption is largely expressed in productivity terms: faster processes, improved quality, lower operating costs and more output from existing resources. Yet productivity is not an unambiguously shared social outcome. A technology can create value for an organisation while increasing work intensity, changing required skills, transferring quality-control responsibilities to employees or concentrating returns with capital owners. The relevant question is therefore not simply whether AI can improve performance, but how organisational gains are experienced and distributed.

This paper asks: **To what extent do AI-driven productivity gains in UK organisations translate into benefits for employees as well as employers?** Its central argument is that **creating value and sharing value are not the same thing**. The distinction matters because employer surveys and employee surveys often use different populations, questions and denominators. A reported productivity improvement cannot be subtracted from a reported workload increase to produce a dividend, and a positive employee perception cannot be treated as evidence that organisational gains have been redistributed.

The paper makes three contributions. First, it synthesises UK evidence without merging independent surveys into a fictitious respondent-level dataset. Second, it separates organisational value creation from employee experience and employee value sharing. Third, it develops the Productivity Dividend Framework as a qualitative analytical device that shows which parts of the distributional argument are evidenced and which remain unknown. The framework is not a numerical index and does not claim causal identification. These contributions operationalise the objectives stated in the abstract and provide the criteria used to interpret the eight figures.

The analysis finds evidence of increasing business AI adoption and employer-reported organisational value. It also finds mixed employee experiences: AI may be associated with better work quality and additional value to employers, while employees may simultaneously report greater skill demands, workload and role complexity. These patterns are important, but they do not demonstrate that productivity gains have been shared. The paper first reviews relevant literature, then explains the source-specific methodology, presents and interprets findings, and concludes with recommendations and a future research design.

## 2. Background Reading and Research

### 2.1 Productivity is an organisational and measurement problem

The productivity paradox provides an important starting point. Brynjolfsson (1993) argued that substantial investment in information technology could coexist with weak measured productivity because benefits may require complementary organisational change, learning, process redesign and improved measurement. The lesson for AI is not that technology has no effect. Rather, technology effects can be delayed, uneven and difficult to observe using aggregate indicators. An organisation may report better process efficiency while the national productivity statistics remain unchanged, or it may increase output while shifting hidden verification work to employees.

Recent research provides stronger evidence that AI can improve performance in bounded tasks. In a field setting involving 5,172 customer-support agents, Brynjolfsson, Li, and Raymond (2025) found that access to a generative-AI assistant increased issues resolved per hour by 15% on average, with larger gains for less experienced workers and heterogeneous effects across agents. Noy and Zhang (2023), using a preregistered experiment with 453 professionals, found that ChatGPT reduced time on writing tasks and increased output quality. These studies are valuable because their designs support stronger causal interpretation than a cross-sectional business survey. They also expose limits: task productivity is not the same as organisational productivity, a short experiment is not a distributional settlement, and higher output does not determine who receives the resulting value.

The “jagged frontier” account further complicates simple productivity claims. Dell’Acqua et al. (2023) report that AI can improve performance on tasks within its capability frontier while reducing quality or encouraging inappropriate reliance outside it. This implies that productivity depends on task–technology fit, human judgement and organisational safeguards. It also suggests that an average percentage may conceal important differences between workers and activities. This paper therefore treats employer-reported percentages as evidence of reported value creation, not as audited or universal productivity effects.

### 2.2 Productivity, automation and distribution

The distribution question is central to economic theories of automation. Acemoglu and Restrepo (2018a) distinguish displacement, in which machines perform tasks previously performed by labour, from the creation of new tasks in which workers retain or gain roles. Their analysis implies that the effect of AI depends on the direction of technical change and the organisational decisions surrounding it. Acemoglu and Restrepo (2018b) also show that automation can affect employment and labour shares differently from aggregate productivity. A productivity increase may therefore coexist with weaker labour bargaining power or a change in the composition of work.

These perspectives imply competing distribution pathways. Augmentation predicts higher output or quality with potential skill gains; displacement and labour substitution predict reduced labour demand or bargaining power; work intensification predicts higher throughput alongside workload or monitoring pressure; and surplus retention predicts organisational gains without corresponding changes in pay, hours or security. Reduced hours, funded training, autonomy and worker participation are therefore not assumptions about sharing but observable indicators that would distinguish these mechanisms. The present surveys cannot adjudicate between them, but this comparison explains why adoption or reported productivity alone cannot answer the distribution question.

These mechanisms make different predictions: augmentation suggests higher quality with stable work intensity; displacement suggests reduced labour demand; intensification suggests higher throughput with greater workload or verification; and surplus retention suggests organisational value without corresponding pay, hours or security changes. Bargaining power and participation affect which pathway is realised. The present evidence identifies compatible patterns but cannot discriminate among them without linked measures of output, work intensity and allocation.


### 2.3 Employee experience is not employee value sharing

Employee experience is a necessary but insufficient part of the distributional question. Employees may perceive that AI improves the quality of their work or enables them to use more advanced skills. They may also report additional workload, greater complexity or uncertainty. OECD (2023) similarly presents workplace AI as a combination of performance opportunities and risks that require worker consultation, training and policy safeguards. Khalil et al. (2025) use a longitudinal qualitative design to examine the AI-productivity paradox in HR across organisational levels, emphasising that productivity effects are mediated by implementation, managerial practice and organisational context.

However, an employee’s perception is not the same as a transfer of value. “I produce better work” and “my organisation has shared the productivity gain with me” are different propositions. Value sharing could be observed through reduced hours, lower workload for the same output, additional pay, improved security, formal development time, greater autonomy or participation in governance. The project’s PwC evidence contains employee-experience measures but not a matched measure of these distribution mechanisms. This distinction prevents a common analytical error: interpreting a high percentage for empowerment or work quality as proof that employers shared AI gains.

### 2.4 Research gap and framework contribution

Existing research is divided across levels. Experimental studies estimate effects on specific tasks or workers; economic theory explains displacement, task creation and factor distribution; official business surveys describe adoption and organisational reports; and employee surveys describe perceptions and experiences. These literatures are complementary but not interchangeable because each observes a different link in the distribution chain. The research gap is therefore more precise than a lack of another adoption statistic: it is the absence of a defensible architecture connecting measured organisational change to worker-level distribution indicators.

The Productivity Dividend Framework addresses this gap through three dimensions: (1) organisational value creation, (2) employee experience, and (3) employee value sharing. A fourth contextual domain—organisational conditions—captures skills, training, oversight and governance that may influence conversion between the first two dimensions. The framework’s originality lies in refusing to collapse these dimensions into a single score. It makes the missing link visible and provides a disciplined basis for recommendations and future data collection.

The framework is therefore a measurement contribution rather than a claim that the three domains operate as a fixed sequence. It yields three bounded propositions for future testing: value creation may increase output without reducing work intensity; employee experience may improve without measurable redistribution; and organisational conditions may shape implementation without guaranteeing sharing. These are analytical propositions, not validated causal hypotheses. Treating the framework as an evidence architecture keeps the pathways open and makes the unobserved distribution mechanism an explicit object of research.

## 3. Methodology

### 3.1 Investigation Design

This study uses secondary quantitative research and descriptive comparative analysis. It is a structured synthesis of independently collected sources rather than a single survey analysis. The design is appropriate for mapping the current evidence landscape and identifying measurement gaps, but it cannot estimate a causal effect of AI on productivity or employee welfare. The analysis uses exact source measures where available, preserves original units, and records the population, denominator, weighting, fieldwork period and caveat for each metric.

The principal sources are the DSIT AI Adoption Survey 2026 (BIST), ONS *Artificial intelligence in UK businesses: 2023 to 2026*, PwC UK *Hopes and Fears Survey 2026: AI transformation*, and the DSIT UK Business Data Survey 2026 (UKBDS), Table 49. Bank of England Decision Maker Panel data is retained only as contextual macroeconomic evidence and is not used as direct evidence of AI productivity or employee sharing (Bank of England, 2026). Original ODS, XLSX and CSV files were preserved in the raw-data area. Source-specific analytical tables were created for later Python and reporting use.

### 3.2 Data Sources

BIST is a business survey based on 3,503 business interviews. The processed project record contains a 32% adoption field, but direct inspection of the original 2026 ODS Table 3 found 29% reporting that AI tools had been adopted and 5% in the process of adopting. Because the inspected table does not support treating 32% as a clean single adopted-share estimate for businesses with five or more employees, the 32% field is treated as provisional and is not used as a definitive headline result. The approved outcome measures include 71% reported improved workforce productivity, 60% more efficient or flexible processes, 24% reduced operating costs, 67% skills limitations and 56% bias or accuracy concerns. These figures are not one common outcome distribution. They arise from distinct questions and question-specific weighted bases. The project also retains the separate 50% productivity measure and the 64% “no immediate cost effect” category; these are not merged with the 71% measure or treated as mutually exclusive without the source wording.

ONS provides repeated Business Insights and Conditions Survey estimates for businesses with ten or more employees in the approved core measures. The adoption trend covers multiple waves from approximately 11.9% to 34.9%. ONS also provides sector, business-size, AI-purpose, technology-intensity, training and conditional headcount measures. These are repeated cross-sections, not an identical longitudinal panel. ONS business adoption is not individual employee usage, and conditional reports that headcount changed after a particular AI purpose cannot establish that AI caused the change.

PwC reports evidence from 2,023 UK workers. The public release reports that 56% used AI at work in the previous 12 months and 19% used it daily. Among the relevant AI-user or item-specific populations, the approved measures include 70% reporting improved work quality, 63% using more skills, 58% saying AI added value to employers, 45% reporting increased role complexity and 44% reporting increased workload. The item-specific denominators are not available in the acquired technical evidence. Consequently, these percentages are preserved as separate measures; they are not treated as a common-denominator distribution or linked to BIST organisations.

UKBDS Table 49 describes AI-policy categories among its specified business population. The validated categories are formal policy, informal guidance and no policy, with a total unweighted base of 1,870 for the relevant table. The figures describe policy presence, not enforcement, quality, worker participation or employee protection. Bank of England measures are excluded from the main outcome analysis because macroeconomic activity and employment context cannot be attributed to AI from this source alone.

The BIST evidence is reported by DSIT (2026a), the ONS estimates by the Office for National Statistics (2026), the employee evidence by PwC UK (2026), and the policy categories by DSIT (2026b).

### 3.3 Data Preparation

The workflow inspected original worksheets, CSV fields and methodological notes; reconciled approved records to source tables; checked missing values, duplicates, data types, percentages, labels, populations, years and source-to-output values; and generated source-specific tables and charts. The malformed PwC CSV was preserved unchanged, while a corrected versioned v2 table was constructed using the official release and documented metric definitions. Ambiguous denominators were not estimated. A reader-facing figure and evidence crosswalk is provided in Appendix A.

### 3.4 Analytical Techniques

The analysis uses percentages and conditional means as reported, descriptive wave and sector comparisons, business-size comparisons, employer-outcome comparisons, employee-experience comparisons, and a qualitative framework map. No regression, correlation, significance test, causal model or national dividend estimate is calculated. The Power BI report and Python reporting layers are presentation artefacts; the notebook and validated source-specific tables remain the analytical source of truth.

The research question is evaluated through three non-substitutable constructs: value creation, represented by organisational productivity, process and cost reports; employee experience, represented by quality, skills, workload and complexity; and value distribution, represented by observable outcomes such as pay, hours, security, progression, autonomy, development or participation. The first two have descriptive indicators; the third has no direct common-population indicator. This is an inferential boundary, not evidence that sharing did not occur.


Several alternative designs were considered. A matched employer–employee panel would permit organisation-level gains to be compared with worker-level changes, but no such linked data exists in the approved sources. A quasi-experimental design could compare adoption timing or exposure with a credible non-adopting counterfactual, but the repeated ONS waves and cross-sectional BIST/PwC releases do not provide the required treatment structure. Regression or machine-learning prediction would add apparent technical complexity without solving the underlying population and denominator mismatch. These methods were therefore excluded on validity grounds rather than because they were unavailable as software options.

### 3.5 Ethical and Legal Considerations

The design has four important validity boundaries. First, the surveys are independent and cannot establish matched employer–employee outcomes. Second, self-reported productivity and experience measures may be affected by perception, framing and common-method bias. Third, denominators and response rules differ, especially for BIST and PwC. Fourth, a cross-sectional or repeated cross-sectional comparison cannot establish the counterfactual outcome without AI.

The use of aggregate published data reduces privacy and re-identification risk, but does not remove ethical responsibility. Organisations and workers may be misrepresented if a reported productivity percentage is presented as a universal gain or if employee concerns are interpreted as resistance to innovation. The analysis therefore uses source attribution, calibrated language and explicit caveats. It also recognises that the absence of a sharing measure is a data limitation, not evidence that sharing did not occur.

From a data-governance perspective, future linked measurement would require data minimisation, purpose limitation, access controls and transparent consent or lawful-use arrangements. Variables such as workload, performance, pay and algorithmic decisions can be sensitive even when they are not directly identifying. A responsible evidence system would report aggregate results by role or worker group only where disclosure risk is controlled, and would allow workers to challenge inaccurate or harmful interpretations. These safeguards are part of the proposed contribution because a productivity-dividend measure that exposed workers to surveillance without participation could reproduce the distribution problem it was intended to diagnose.

## 4. Discussion and Findings

### 4.1 Adoption is progressing, but adoption is not productivity

The ONS trend provides a clear starting point: reported AI adoption among the relevant business population increases from approximately 11.9% to 34.9% across the observed waves (Figure 1). The underlying ONS source analysis also shows sector, purpose and technology-intensity heterogeneity, but those contextual measures are not reproduced as Figures 2–4 in this paper. The paper’s remaining figures focus on employer value, employee experience and organisational conditions. Together, the available ONS results show diffusion and heterogeneity, not a causal productivity effect.

This distinction matters for the research question. A firm that adopts AI has made a capability or investment decision; it has not necessarily improved output, reduced costs or improved work. The adoption trend can therefore establish that the distribution question is becoming more important, but cannot establish that a productivity dividend exists. It also warns against treating a national adoption curve as an employee experience curve: the ONS unit is generally the business, while the employee evidence comes from a separate worker survey.

### 4.2 Organisational value creation is reported, but not yet distribution

BIST provides the strongest direct evidence of reported organisational value creation in the approved data. The processed project record contains a provisional 32% adoption field; the inspected original Table 3 directly reports 29% adopted and 5% in the process of adopting. The approved outcome measures report 71% improved workforce productivity, 60% more efficient or flexible processes and 24% reduced operating costs. These findings are materially relevant because they suggest that AI use is not confined to experimentation; organisations report operational effects. Figure 2 keeps workforce productivity, process efficiency and the separate overall productivity measure distinct. Cost outcomes are also kept separate within Figure 2.

The interpretation must remain disciplined. The 71% is not a measured national productivity increase; it is the response to a specific business question among a specified respondent population. The 60% process measure is not necessarily the same construct as workforce productivity, and the 24% cost figure does not identify whether savings became profit, investment, price reduction, wage growth or employee time. The coexistence of a reported productivity improvement and a reported cost reduction may be consistent with organisational value creation, but it does not reveal the allocation of that value.


This is where the productivity paradox literature is useful. Complementary changes, learning and organisational redesign may be necessary before technology appears in output statistics (Brynjolfsson, 1993). Conversely, self-reported improvement may precede audited productivity or may capture a local perception rather than a realised financial gain. The evidence is therefore meaningful as a map of organisational claims, but insufficient for calculating a productivity dividend.

### 4.3 Employee experience contains benefits and costs

PwC provides evidence that helps answer the employee side of the research question, but not the sharing side. Among the relevant reported measures, 70% report improved work quality, 63% use more skills and 58% say AI adds value to their employers. These outcomes are compatible with augmentation: AI may help workers produce better outputs and contribute more valuable work. This interpretation is consistent with controlled and field evidence showing that AI can raise task productivity, especially for less experienced workers (Brynjolfsson et al., 2025; Noy & Zhang, 2023).

However, 45% also report increased role complexity and 44% increased workload. A worker can produce better work while handling more tasks, verifying AI outputs, learning new tools or absorbing higher expectations. This is not a contradiction; it is a distributional warning. Productivity gains can be converted into additional throughput rather than reduced work intensity. Figure 3 presents reported work quality and employer-value experience, while Figure 4 presents skills, workload and role complexity as separate work-condition measures. Neither figure establishes a joint distribution or proves that a reported experience represents value sharing.

The PwC denominator limitation is decisive. The public evidence identifies 2,023 UK workers overall, but item-specific bases are unavailable for the approved metrics. It is therefore not legitimate to say that 70% of the same employees who experienced a workload increase also experienced improved quality, nor to calculate a net employee benefit by subtracting 44% from 70%. The results establish a mixed set of reported experiences; they do not establish their joint distribution or the extent of value sharing.


### 4.4 Conditions may shape whether value is shared

The conditions evidence suggests plausible organisational mechanisms without testing them. BIST records skills limitations at 67% and bias or accuracy concerns at 56% among the relevant respondents. ONS training evidence distinguishes the response of businesses facing expertise barriers from other measures, and UKBDS Table 49 records formal, informal and absent AI-policy categories (Figures 6, 8 and 5). These results imply that capability and governance are not peripheral. They influence whether workers can use AI safely, whether quality remains controlled and whether organisational changes are deliberate rather than improvised. Figure 5 shows policy formalisation rather than policy effectiveness; Figure 6 shows reported skills and bias/accuracy constraints; and Figure 8 shows training responses across different expertise-barrier groups. Figure 7 adds a deliberately limited employment context: conditional headcount outcomes associated with operational AI use, which cannot establish that AI caused the reported changes. Read together, these figures identify conditions that deserve investigation without treating them as tested mechanisms of value sharing.

Policy presence should not be overinterpreted. A formal policy may be incomplete, unenforced or disconnected from worker participation. Conversely, an organisation without a formal policy may use informal controls that are not captured by the category. The UKBDS measure therefore indicates governance capacity or formalisation, not responsible implementation. Likewise, a skills limitation percentage does not establish that training would solve every problem. Training may be necessary but insufficient if workload, incentives and managerial expectations remain unchanged.

The findings support a conditional interpretation: training, organisational support and governance may help employees benefit from AI-related productivity improvements. The current design cannot test that proposition as a causal hypothesis because it does not link conditions to matched employee outcomes over time. It can nevertheless identify the mechanisms that future research should measure.

### 4.5 The Productivity Dividend Framework

The framework makes the evidence asymmetry explicit. **Organisational value creation** is represented by BIST productivity, process and cost reports and contextual ONS measures. **Employee experience** is represented by PwC quality, skills, workload, complexity and empowerment-related items. **Employee value sharing** would require evidence of what happened to the gain: reduced workload for equivalent output, better pay or security, funded development, greater autonomy, or another tangible improvement attributable to the organisational change.

The first two domains are observable but imperfectly measured. The third is not directly observed. This means that the answer to the research question is necessarily qualified. The evidence suggests that AI can create value for employers and can coincide with benefits for employees, but it does not determine the extent to which the two are connected or how gains are allocated. The framework’s analytical value is precisely that it prevents the missing connection from being hidden by attractive productivity or experience percentages.

Operationally, future studies should treat sharing as a set of observable indicators rather than an attitudinal residual. Relevant measures would include paid or protected time released by automation, workload for a fixed output level, access to employer-funded training, changes in autonomy, job security, pay or progression, and documented worker participation in redesign decisions. The indicators would still require careful causal attribution, but they would make the distribution mechanism testable. This clarifies why the present framework is useful even without producing a score: it specifies what the next evidence collection must observe.

This interpretation also explains why a numerical dividend score would be misleading. A score would require commensurable measures, common populations, consistent denominators, a justified weighting scheme and an explicit distribution mechanism. None is available. A qualitative map is more rigorous because it records evidence strength and unknowns without presenting false precision.


## 5. Conclusions and Recommendations

### 5.1 Conclusion

This paper asked to what extent AI-driven productivity gains in UK organisations translate into benefits for employees as well as employers. The evidence supports three conclusions. First, AI adoption is increasing and differs across sectors, purposes and organisational sizes. Second, UK businesses report organisational value creation through workforce productivity, process efficiency and cost outcomes. Third, workers report mixed experiences: improvements in work quality and skills coexist with increased workload and role complexity.

In direct answer, organisational value creation is moderately to strongly indicated by employer reports, employee experience is moderately indicated but mixed and denominator-limited, and employee value distribution is not directly observed. The evidence therefore supports possible coexistence, not a measured conversion rate.


The evidence does not support a stronger claim that productivity gains have been shared with employees. The surveys are independent, denominators differ, the measures are self-reported, PwC item bases are unresolved, and no source directly measures redistribution into pay, time, workload, security, autonomy or development. Employee experience is therefore not equivalent to employee value sharing. The defensible answer is that AI-related organisational value creation and employee benefits may coexist, but the extent and mechanism of employee value sharing remain unknown.

### 5.2 Recommendations

**Employers and managers** should define the intended destination of productivity gains before deployment. AI business cases should specify whether benefits are expected to appear as increased capacity, shorter working time, improved quality, development opportunities, pay or service improvement. Organisations should publish measures of output alongside workload, working time, error correction, training access and employee experience. This recommendation follows from the evidence gap: without these measures, employers can observe value creation while remaining unable to demonstrate sharing.

**Managers** should involve workers in task redesign and establish human oversight for quality, bias and accuracy. The BIST skills and trust constraints and ONS training evidence suggest that implementation needs more than tool access. Managers should protect learning time, avoid converting every time saving into additional throughput, and monitor whether verification and exception-handling work is being transferred invisibly to employees.

**Employees and worker representatives** should seek transparency about how AI changes task allocation, performance expectations and the use of time savings. Collective consultation can turn employee experience into an input to governance rather than a retrospective satisfaction measure. Worker representatives should ask for disaggregated evidence by role, skill level and contract type, while recognising that this project does not establish a universal effect for all employees.

**Policymakers** should encourage reporting standards that connect AI adoption to job quality and distributional outcomes. Official surveys should retain separate employer and employee instruments but include harmonised concepts, item-level denominators and longitudinal identifiers where privacy allows. Policy should also support training and worker participation, while avoiding the assumption that formal policy presence alone guarantees responsible use.

**Future researchers** should build matched employer–employee panels or linked administrative and survey designs. A stronger study would measure baseline and post-adoption productivity, hours, pay, workload, autonomy, training, job security and quality, with pre-registered causal or quasi-experimental identification. It should report item-specific denominators and distinguish users, non-users, adopters and affected workers. Only such evidence could test whether value creation becomes value sharing.

These recommendations are best implemented as a staged accountability process rather than as a new composite score. Before deployment, an organisation should name the intended destination of any capacity released by AI and identify a responsible owner. During implementation, it should review output, workload, working time, correction effort, training access and employee feedback at agreed intervals. A review threshold should trigger corrective action when workload or correction effort rises without an agreed employee benefit. After implementation, workers should be able to challenge measures that reward throughput while concealing intensified work. These safeguards make the proposed value-sharing evidence operational while recognising that the present study has not tested their effectiveness.


## References

Acemoglu, D., & Restrepo, P. (2018a). Artificial intelligence, automation and work. In A. Agrawal, J. Gans, & A. Goldfarb (Eds.), *The economics of artificial intelligence: An agenda*. University of Chicago Press. https://doi.org/10.3386/w24196

Acemoglu, D., & Restrepo, P. (2018b). The race between man and machine: Implications of technology for growth, factor shares, and employment. *American Economic Review, 108*(6), 1488–1542. https://doi.org/10.1257/aer.20160696

Bank of England. (2026, February 5). *Decision Maker Panel: January 2026*. https://www.bankofengland.co.uk/decision-maker-panel/2026/january-2026

Brynjolfsson, E. (1993). The productivity paradox of information technology. *Communications of the ACM, 36*(12), 66–77. https://doi.org/10.1145/163298.163309

Brynjolfsson, E., Li, D., & Raymond, L. R. (2025). Generative AI at work. *The Quarterly Journal of Economics, 140*(2), 889–942. https://doi.org/10.1093/qje/qjae044

Department for Science, Innovation and Technology. (2026a). *AI adoption survey 2026*. https://www.gov.uk/government/publications/ai-adoption-survey-2026

Department for Science, Innovation and Technology. (2026b). *UK business data survey 2026*. https://www.gov.uk/government/statistics/uk-business-data-survey-2026

Dell’Acqua, F., McFowland, E., Mollick, E., Lifshitz-Assaf, H., Kellogg, K., Rajendran, S., Krayer, L., Candelon, F., & Lakhani, K. R. (2023). *Navigating the jagged technological frontier: Field experimental evidence of the effects of AI on knowledge worker productivity and quality* (Harvard Business School Working Paper 24-013). Harvard Business School. https://www.hbs.edu/ris/download.aspx?name=24-013.pdf

Khalil, A., Agarwal, R., Yaqub, M. Z., & Papa, A. (2025). Unlocking the AI-productivity paradox in HR: Qualitative insights across organizational levels. *Journal of Business Research, 199*, 115456. https://doi.org/10.1016/j.jbusres.2025.115456

Noy, S., & Zhang, W. (2023). Experimental evidence on the productivity effects of generative artificial intelligence. *Science, 381*(6654), 187–192. https://doi.org/10.1126/science.adh2586

Office for National Statistics. (2026). *Artificial intelligence in UK businesses: 2023 to 2026*. https://www.ons.gov.uk/businessindustryandtrade/business/businessservices/articles/artificialintelligenceinukbusinesses/2023to2026

OECD. (2023). *Using AI in the workplace: Opportunities, risks and policy responses*. OECD Artificial Intelligence Papers. https://www.oecd.org/en/publications/using-ai-in-the-workplace_73d417f9-en.html

PwC UK. (2026). *UK hopes and fears survey 2026: AI transformation*. https://www.pwc.co.uk/services/human-resource-services/insights/uk-hopes-and-fears-survey/2026/ai-transformation.html


## Appendix A: Figure and Evidence Traceability

This appendix records the source, measure and principal limitation for each embedded figure. It is included as a reader-facing traceability aid; the figures, captions and source notes remain part of the paper rather than production instructions.


**Figure 1 (V01/N01). UK AI adoption progression across ONS waves.** Source: ONS Figure 1; businesses with 10 or more employees; weighted wave estimates. Caveat: repeated cross-sections, not an identical panel.

**Figure 2 (V05/N03). BIST employer-reported productivity and process value constructs.** Source: DSIT BIST 2026 Tables; AI-using respondents; question-specific weighted bases. Caveat: self-reported and not a single productivity index.

**Figure 3 (V08/N10). PwC employee work quality and employer-value experience.** Source: PwC UK Hopes and Fears 2026; item-specific denominators unavailable.

**Figure 4 (V09/N11). PwC employee skills, workload and role complexity.** Source: PwC UK Hopes and Fears 2026; item-specific denominators unavailable.

**Figure 5 (V12/N05). UKBDS formal, informal and absent AI policy.** Source: UKBDS 2026 Table 49; relevant AI-using business population; policy presence does not establish governance quality.

**Figure 6 (V10/N12). BIST skills and bias/accuracy constraints.** Source: DSIT BIST 2026 Tables; item-specific bases and possible multiple-response interpretation.

**Figure 7 (V07/N08). Conditional ONS headcount outcomes.** Source: ONS Figure 8; conditional valid responses. Caveat: not evidence of AI-caused employment change.

**Figure 8 (V11/N09). ONS training and expertise-barrier context.** Source: ONS Figures 11–12; subgroup denominators differ.
