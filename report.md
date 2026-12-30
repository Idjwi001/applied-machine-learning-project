# Grouping US Banks by Type

## Overview
This project sorts US banks into a few simple types. It is an unsupervised learning task (clustering), which means the model looks for similar items without being given the right answers (Jain, 2010). I used the Institution Financial and Regulatory Data from the Federal Deposit Insurance Corporation (FDIC, 2026), available at https://catalog.data.gov/dataset/institution-financial-and-regulatory-data. The model is K-means with three groups.

## Dataset Description
Each row is one insured US bank, as reported on 30 September 2026. The file has 4,214 rows and 161 columns. I used six measures: size, loans, investments, the bank's own money, profit and running costs. There is no target variable, because the goal is to find groups and not to predict a value. The data is public, real, and published by a US government agency.

## Modeling Approach
**Preparing the data.** I removed nine branches of foreign banks, because they do not report profit or own money. I also removed three banks with a running-cost figure of zero or less, which has no useful meaning. This left 4,202 banks. I turned loans and investments into a share of bank size, used a log scale for size, and capped the most extreme 1% at each end. Finally, I put all measures on the same scale, because a measure with much larger values can dominate the others (scikit-learn developers, n.d.-b).

**Why K-means.** It is simple, fast and widely used (Jain, 2010). It also suits this data, where every measure is a number.

**Why these metrics.** There are no right answers to compare with, so accuracy cannot be used. I used the silhouette score, which shows how close each bank is to its own group compared with the nearest other group (Rousseeuw, 1987). It goes from -1 to 1, and higher is better. I also looked at inertia, which measures how tight the groups are (scikit-learn developers, n.d.-a).

**Assumptions.** K-means works best when groups are round and compact (scikit-learn developers, n.d.-a). It also needs me to choose the number of groups. No perfect rule exists for this, so it is common to try several numbers and keep the one that makes the most sense (Jain, 2010).

## Results
I tried 2 to 8 groups. Two groups had the best silhouette score (0.277), but gave only a rough picture. Three groups scored 0.247 and were easier to explain, so I kept three.

| Typical bank in each group | Steady lenders | Investment-focused | High-cost lenders |
|---|---|---|---|
| Number of banks | 2,347 | 1,056 | 799 |
| Size ($ million) | 638 | 221 | 213 |
| Loans (% of size) | 74.0 | 48.8 | 70.6 |
| Investments (% of size) | 13.7 | 35.7 | 12.1 |
| Own money (% of size) | 10.4 | 10.0 | 10.4 |
| Profit (% of size) | 1.42 | 1.29 | 0.45 |
| Running costs (% of income) | 57.6 | 61.6 | 82.4 |

A score of 0.247 is low. The groups are different on average, but they overlap. About 6.7% of banks may fit another group better.

![Figure 1. How each group differs from the average bank (from the notebook).](figures/group_profiles.png)

I also tested if the groups are stable. Other random starts gave almost the same groups (lowest match 0.99 out of 1). Using only half of the banks gave a match of 0.91 on average, and 0.73 at worst.

## Interpretation for a Non-Technical Audience
Imagine sorting 4,202 banks into three boxes, so that banks in the same box look alike.

- **Steady lenders** (more than half of the banks) lend most of their money, earn good profits and control their costs.
- **Investment-focused banks** are smaller. They lend less and keep more money in investments such as bonds.
- **High-cost lenders** also lend a lot, but spend about 82 cents of every dollar they earn on running the bank. Little profit is left.

The boxes are a helpful guide, not a strict rule. Many banks sit near the edge between two boxes. The result can help someone decide which banks to look at first, but it does not say that a bank is good, bad or safe.

## Limitations and Potential Bias
**Limits.** K-means will always create groups, even when the data has no clear ones (Jain, 2010). The low score shows that the borders are soft. The data also covers a single date, so a bank could change group later. Capping extreme values also hides how unusual some banks are.

**Possible bias.** New banks often have high costs while they grow. In my results, 5.8% of the high-cost banks opened since 2015, against less than 1% in the other groups. Calling these banks "weak" would be unfair. The foreign branches are also missing, so the results do not speak for them.

**What I did to reduce the risk.** I chose group names that describe and do not judge, checked the opening dates, and tested the groups on random halves of the data. Next, I would repeat the work on several dates and look at new banks separately. No decision about a bank should rely on its group alone.

## References
Federal Deposit Insurance Corporation. (2026). *Institution financial and regulatory data* [Data set]. Data.gov. Retrieved December 28, 2026, from https://catalog.data.gov/dataset/institution-financial-and-regulatory-data

Jain, A. K. (2010). Data clustering: 50 years beyond K-means. *Pattern Recognition Letters, 31*(8), 651-666. https://doi.org/10.1016/j.patrec.2009.09.011

Rousseeuw, P. J. (1987). Silhouettes: A graphical aid to the interpretation and validation of cluster analysis. *Journal of Computational and Applied Mathematics, 20*, 53-65. https://doi.org/10.1016/0377-0427(87)90125-7

scikit-learn developers. (n.d.-a). *Clustering*. scikit-learn. Retrieved December 28, 2026, from https://scikit-learn.org/stable/modules/clustering.html

scikit-learn developers. (n.d.-b). *Preprocessing data*. scikit-learn. Retrieved December 28, 2026, from https://scikit-learn.org/stable/modules/preprocessing.html
