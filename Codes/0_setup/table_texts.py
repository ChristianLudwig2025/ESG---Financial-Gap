"""Captions, labels and table notes of the SSRN tables, extracted by code from the
STATIC transcriptions on 09.12.2026. Edit the wording here, not in the generated .tex."""

TEXTS = {'tab_descriptives.tex': {'caption': 'Descriptive Summaries',
                          'label': 'tab:descriptives',
                          'notes': '\\textit{Notes:} This table reports descriptive statistics on '
                                   'target achievement across several panels. For each category, '
                                   'it presents the number of targets (N), the number with '
                                   'reported achievement (n), and summary statistics (mean, '
                                   'standard deviation, median, minimum, and maximum) of '
                                   'achievement measured in percentage terms. It also reports the '
                                   "share of achieved targets (``Achieved in \\%'') based on a "
                                   'binary indicator of target attainment. Panel A distinguishes '
                                   'between ESG and financial targets. Panel B reports results by '
                                   'stock market index. Panel C differentiates between '
                                   'quantitative and qualitative targets. Panel D presents results '
                                   'by goal category. Panel E classifies targets by sub-domain. '
                                   'Panel F distinguishes between short-term (STI) and long-term '
                                   '(LTI) incentive plans. Panel G reports results by ESG '
                                   'integration type, and Panel H provides a breakdown by ESG goal '
                                   'type.'},
 'tab_esg_vs_fin.tex': {'caption': 'ESG vs.\\ Financial Targets and Target Achievement',
                        'label': 'tab:esg_vs_fin',
                        'notes': '\\textit{Notes:} This table reports regression results on target '
                                 'achievement for ESG versus financial goals. Columns (1) and (3) '
                                 'present baseline Logit and OLS estimates, respectively, where '
                                 'the dependent variable is a binary achievement indicator and a '
                                 'continuous measure of achievement intensity. Columns (2) and (4) '
                                 'include interactions between the ESG indicator and stock market '
                                 'index membership (DAX, MDAX, SDAX). Financial goals and DAX '
                                 'firms serve as the reference category. All specifications '
                                 'include industry fixed effects and firm-level controls for size '
                                 '(log revenue) and leverage. R\\textsuperscript{2} denotes '
                                 "McFadden's pseudo-R\\textsuperscript{2} in Logit models and "
                                 'adjusted R\\textsuperscript{2} in OLS models. Standard errors '
                                 'clustered at the firm level are reported in parentheses. ***, '
                                 '**, and * denote statistical significance at the 1\\%, 5\\%, and '
                                 '10\\% levels.'},
 'tab_goal_category.tex': {'caption': 'Goal Category and Target Achievement',
                           'label': 'tab:goal_category',
                           'notes': '\\textit{Notes:} This table reports regression results on the '
                                    'relation between goal category and target achievement. Model '
                                    '(1) presents Logit estimates with a binary achievement '
                                    'indicator as the dependent variable, and Model (2) reports '
                                    'OLS estimates using achievement intensity. Outcome targets '
                                    'serve as the reference category. Panel A reports results for '
                                    'the full sample, while Panel B restricts the sample to ESG '
                                    "targets. R\\textsuperscript{2} denotes McFadden's "
                                    'pseudo-R\\textsuperscript{2} in Logit models and adjusted '
                                    'R\\textsuperscript{2} in OLS models. Standard errors '
                                    'clustered at the firm level are reported in parentheses. ***, '
                                    '**, and * denote statistical significance at the 1\\%, 5\\%, '
                                    'and 10\\% levels.'},
 'tab_horizon.tex': {'caption': 'Incentive Horizon (STI vs.\\ LTI) and Target Achievement',
                     'label': 'tab:horizon',
                     'notes': '\\textit{Notes:} This table examines whether the difference in '
                              'target achievement between ESG and financial goals varies with the '
                              'incentive horizon. Model (1) presents Logit estimates with a binary '
                              'achievement indicator as the dependent variable, and Model (2) '
                              'reports OLS estimates using achievement intensity. The reference '
                              'category is financial goals in short-term incentive (STI) plans. '
                              'All specifications include index and industry fixed effects as well '
                              "as firm-level controls. R\\textsuperscript{2} denotes McFadden's "
                              'pseudo-R\\textsuperscript{2} in Logit models and adjusted '
                              'R\\textsuperscript{2} in OLS models. Standard errors clustered at '
                              'the firm level are reported in parentheses. ***, **, and * denote '
                              'statistical significance at the 1\\%, 5\\%, and 10\\% levels.'},
 'tab_integration.tex': {'caption': 'Additive vs.\\ Factor-Based ESG Integration and Target '
                                    'Achievement',
                         'label': 'tab:integration',
                         'notes': '\\textit{Notes:} This table reports regression results on the '
                                  'relation between ESG target integration design and target '
                                  'achievement. Model (1) presents Logit estimates with a binary '
                                  'achievement indicator as the dependent variable, and Model (2) '
                                  'reports OLS estimates using achievement intensity. The sample '
                                  'is restricted to additively and factor-based integrated '
                                  'targets, with additive integration as the reference category. '
                                  'All specifications include index and industry fixed effects as '
                                  'well as firm-level controls. R\\textsuperscript{2} denotes '
                                  "McFadden's pseudo-R\\textsuperscript{2} in Logit models and "
                                  'adjusted R\\textsuperscript{2} in OLS models. Standard errors '
                                  'clustered at the firm level are reported in parentheses. ***, '
                                  '**, and * denote statistical significance at the 1\\%, 5\\%, '
                                  'and 10\\% levels.'},
 'tab_quant_qual.tex': {'caption': 'Quantitative vs.\\ Qualitative Targets and Target Achievement',
                        'label': 'tab:quant_qual',
                        'notes': '\\textit{Notes:} This table reports regression results on the '
                                 'relation between qualitative and quantitative targets and target '
                                 'achievement. Model (1) presents Logit estimates with a binary '
                                 'achievement indicator as the dependent variable, and Model (2) '
                                 'reports OLS estimates using achievement intensity. Panel A '
                                 'reports results for the full sample, while Panel B restricts the '
                                 "sample to ESG targets. R\\textsuperscript{2} denotes McFadden's "
                                 'pseudo-R\\textsuperscript{2} in Logit models and adjusted '
                                 'R\\textsuperscript{2} in OLS models. Standard errors clustered '
                                 'at the firm level are reported in parentheses. ***, **, and * '
                                 'denote statistical significance at the 1\\%, 5\\%, and 10\\% '
                                 'levels.'},
 'tab_subdomain.tex': {'caption': 'Goal Sub-Domain and Target Achievement',
                       'label': 'tab:subdomain',
                       'notes': '\\textit{Notes:} This table reports regression results on target '
                                'achievement and goal sub-domain indicators. Model (1) presents '
                                'Logit estimates with a binary achievement indicator as the '
                                'dependent variable, and Model (2) reports OLS estimates using '
                                'achievement intensity. Accounting-based financial goals serve as '
                                'the reference category. All specifications include index and '
                                'industry fixed effects as well as firm-level controls. '
                                "R\\textsuperscript{2} denotes McFadden's "
                                'pseudo-R\\textsuperscript{2} in Logit models and adjusted '
                                'R\\textsuperscript{2} in OLS models. Standard errors clustered at '
                                'the firm level are reported in parentheses. ***, **, and * denote '
                                'statistical significance at the 1\\%, 5\\%, and 10\\% levels.'},
 'appendix/tab_a_category_quant.tex': {'caption': 'Goal Category, Target Quantification, and ESG '
                                                  'Target Achievement',
                                       'label': 'tab:a_category_quant',
                                       'notes': '\\textit{Notes:} Model (1) presents Logit '
                                                'estimates with a binary achievement indicator as '
                                                'the dependent variable, and Model (2) reports OLS '
                                                'estimates using achievement intensity. Outcome '
                                                'goals serve as the reference category. '
                                                "R\\textsuperscript{2} denotes McFadden's "
                                                'pseudo-R\\textsuperscript{2} in Logit models and '
                                                'adjusted R\\textsuperscript{2} in OLS models. '
                                                'Standard errors clustered at the firm level are '
                                                'reported in parentheses. ***, **, and * denote '
                                                'statistical significance at the 1\\%, 5\\%, and '
                                                '10\\% levels.'},
 'appendix/tab_a_esg_fin_only.tex': {'caption': 'Target Achievement among ESG Goals and Financial '
                                                'Goals only',
                                     'label': 'tab:a_esg_fin_only',
                                     'notes': '\\textit{Notes:} This table reports regression '
                                              'results on target achievement, with Panel A '
                                              'restricted to ESG goals and Panel B to financial '
                                              'goals. Model (1) presents Logit estimates with a '
                                              'binary achievement indicator as the dependent '
                                              'variable, and Model (2) reports OLS estimates using '
                                              'achievement intensity. DAX firms serve as the '
                                              'reference category. All specifications include '
                                              'industry fixed effects and firm-level controls. '
                                              "R\\textsuperscript{2} denotes McFadden's "
                                              'pseudo-R\\textsuperscript{2} in Logit models and '
                                              'adjusted R\\textsuperscript{2} in OLS models. '
                                              'Standard errors clustered at the firm level are '
                                              'reported in parentheses. ***, **, and * denote '
                                              'statistical significance at the 1\\%, 5\\%, and '
                                              '10\\% levels.'},
 'appendix/tab_a_esg_weight.tex': {'caption': 'ESG Target Weighting and Target Achievement',
                                   'label': 'tab:a_esg_weight',
                                   'notes': '\\textit{Notes:} This table reports regression '
                                            'results on the relation between ESG goal weighting '
                                            'and goal achievement. The sample is restricted to ESG '
                                            'goals with disclosed weights. ESG weight per goal is '
                                            'approximated by dividing the total ESG weight at the '
                                            'firm--incentive-horizon level (STI or LTI) by the '
                                            'number of ESG goals in that component. Model (1) '
                                            'presents Logit estimates with a binary achievement '
                                            'indicator as the dependent variable, and Model (2) '
                                            'reports OLS estimates using achievement intensity. '
                                            'All specifications include index and industry fixed '
                                            'effects as well as firm-level controls. '
                                            "R\\textsuperscript{2} denotes McFadden's "
                                            'pseudo-R\\textsuperscript{2} in Logit models and '
                                            'adjusted R\\textsuperscript{2} in OLS models. '
                                            'Standard errors clustered at the firm level are '
                                            'reported in parentheses. ***, **, and * denote '
                                            'statistical significance at the 1\\%, 5\\%, and 10\\% '
                                            'levels.'},
 'appendix/tab_a_independence.tex': {'caption': 'Tests of Independence between Goal Category and '
                                                'Target Quantification (ESG Targets)',
                                     'label': 'tab:a_independence',
                                     'notes': '\\textit{Notes:} The table reports tests of '
                                              'independence between goal category and goal '
                                              'quantification for ESG targets only. Simulated '
                                              'p-values are used for the chi-squared test due to '
                                              'small cell sizes in some categories. Both tests '
                                              'strongly reject the null hypothesis of '
                                              'independence.'},
 'appendix/tab_a_ntargets_achievement.tex': {'caption': 'Number of Targets and Target Achievement',
                                             'label': 'tab:a_ntargets_achievement',
                                             'notes': '\\textit{Notes:} This table examines '
                                                      'whether the number of goals per firm '
                                                      'affects target achievement and whether '
                                                      'controlling for goal complexity alters the '
                                                      'ESG--financial achievement gap. Panel A '
                                                      'includes the total number of goals per '
                                                      'firm, while Panel B includes the number of '
                                                      'ESG goals. Model (1) presents Logit '
                                                      'estimates with a binary achievement '
                                                      'indicator as the dependent variable, and '
                                                      'Model (2) reports OLS estimates using '
                                                      'achievement intensity. Financial goals '
                                                      'serve as the reference category. All '
                                                      'specifications include index and industry '
                                                      'fixed effects as well as firm-level '
                                                      'controls. R\\textsuperscript{2} denotes '
                                                      "McFadden's pseudo-R\\textsuperscript{2} in "
                                                      'Logit models and adjusted '
                                                      'R\\textsuperscript{2} in OLS models. '
                                                      'Standard errors clustered at the firm level '
                                                      'are reported in parentheses. ***, **, and * '
                                                      'denote statistical significance at the '
                                                      '1\\%, 5\\%, and 10\\% levels.'},
 'appendix/tab_a_ntargets_index.tex': {'caption': 'Number of Targets by Index',
                                       'label': 'tab:a_ntargets_index',
                                       'notes': '\\textit{Notes:} This table reports Poisson '
                                                'regression results on whether the number of goals '
                                                'per firm varies across indices (Panel A). Panel B '
                                                'reports predicted numbers of goals based on these '
                                                'estimates, evaluated at sample means. Column (1) '
                                                'uses the total number of goals per firm as the '
                                                'dependent variable, while column (2) focuses on '
                                                'ESG goals only. Coefficients are reported as log '
                                                'incidence rates. Standard errors are reported in '
                                                'parentheses. ***, **, and * denote statistical '
                                                'significance at the 1\\%, 5\\%, and 10\\% '
                                                'levels.'},
 'appendix/tab_a_quant_by_category.tex': {'caption': 'Distribution of Qualitative and Quantitative '
                                                     'ESG Goals by Goal Category',
                                          'label': 'tab:a_quant_by_category',
                                          'notes': '\\textit{Notes:} This table reports the number '
                                                   'and share of qualitative and quantitative ESG '
                                                   'goals by goal category.'},
 'appendix/tab_a_quant_subdomain.tex': {'caption': 'Quantitative vs.\\ Qualitative Formulation '
                                                   'across ESG Goal Sub-Domains',
                                        'label': 'tab:a_quant_subdomain',
                                        'notes': '\\textit{Notes:} This table reports Logit '
                                                 'regression results on whether ESG goals are '
                                                 'formulated quantitatively across sub-domains. '
                                                 'The dependent variable is an indicator equal to '
                                                 'one if a goal is quantitative. Environmental (E) '
                                                 'goals serve as the reference category. All '
                                                 'specifications include index and industry fixed '
                                                 'effects as well as firm-level controls. '
                                                 "McFadden's pseudo-R\\textsuperscript{2} is "
                                                 'reported. Standard errors clustered at the firm '
                                                 'level are reported in parentheses. ***, **, and '
                                                 '* denote statistical significance at the 1\\%, '
                                                 '5\\%, and 10\\% levels.'},
 'appendix/tab_a_subdomain_category.tex': {'caption': 'ESG Sub-Domain and Goal Category',
                                           'label': 'tab:a_subdomain_category',
                                           'notes': '\\textit{Notes:} This table reports Logit '
                                                    'estimates on the association between ESG '
                                                    'sub-domains and goal category. Column (1) '
                                                    'compares input with outcome goals, column (2) '
                                                    'output with outcome goals. Environmental '
                                                    'goals serve as the reference category. All '
                                                    'specifications include index and industry '
                                                    'fixed effects as well as firm-level controls. '
                                                    "McFadden's pseudo-R\\textsuperscript{2} is "
                                                    'reported. Standard errors are reported in '
                                                    'parentheses [clustering level to be '
                                                    'confirmed]. ***, **, and * denote statistical '
                                                    'significance at the 1\\%, 5\\%, and 10\\% '
                                                    'levels.'}}
