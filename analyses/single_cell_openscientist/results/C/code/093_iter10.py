# iter10: Reload final scorecard and per-claim result tables for the report

import pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',90)
cs=pd.read_csv('claim_scores.csv'); print(cs.to_string())
print('\n--- uc2_res ---'); print(pd.read_csv('uc2_res.csv').to_string())
print('\n--- own1 ---'); print(pd.read_csv('own1_uc_gradient.csv').to_string())
print('\n--- ps_results ---'); print(pd.read_csv('ps_results.csv').to_string())
