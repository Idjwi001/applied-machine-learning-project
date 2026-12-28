# Grouping US Banks by Type

## Overview
This project sorts US banks into a few simple types. It is an unsupervised learning task (clustering), which means the model looks for similar items without being given the right answers (Jain, 2010). I used the Institution Financial and Regulatory Data from the Federal Deposit Insurance Corporation (FDIC, 2026), available at https://catalog.data.gov/dataset/institution-financial-and-regulatory-data. The model is K-means with three groups.

## Dataset Description
Each row is one insured US bank, as reported on 30 September 2026. The file has 4,214 rows and 161 columns. I used six measures: size, loans, investments, the bank's own money, profit and running costs. There is no target variable, because the goal is to find groups and not to predict a value. The data is public, real, and published by a US government agency.
