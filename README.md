# ECO346 Assignment 2 — FA24-BED-048

## Question 1
- **Focus country (Hungary) world ranks (out of 137):** I1 = 47, I2 = 47, I3 = 47

Switching from Index 1 to Index 3 moved ranks much more than switching from Index 1 to Index 2, with an average absolute rank shift of 8.5 compared to 2.0 across my six countries (and 4.38 compared to 2.51 across all 137 countries). Moving from the arithmetic mean to the geometric mean of the first five scores causes smaller shifts because core development indicators like income, life expectancy, under-5 survival, tertiary enrollment, and internet use move closely together, so uneven scores only penalize countries moderately. Adding women's labor force participation in Index 3 leads to bigger jumps—such as Iran dropping from 61 to 84 and Tanzania rising from 131 to 118—because women's labor force participation has almost no correlation with the other indicators. A reader of a single league table should not assume that rank measures complete national well-being or policy success, since rankings depend on indicator choices, goalposts, and how scores are combined.

## Question 2
- **Least correlated indicator:** Women's participation (lfp_female; mean |r| = 0.044)

Women's labor force participation is least correlated with the other seven indicators, with an average absolute correlation of 0.044 and individual correlations ranging from -0.07 to 0.13. Putting a weakly correlated indicator into a composite index shifts rankings based on social, cultural, or labor-market patterns rather than broad economic or health progress. Among my six countries, Tanzania breaks away from the heatmap pattern: its goalpost scores for GDP per capita (0.55), tertiary enrollment (0.04), and internet use (0.31) are well below the 137-country medians, yet its women's participation score (0.80) is well above the median. I used small multiples for Figure 2b because showing each country's six bars alongside the red median mark keeps the view clean and easy to read, though comparing exact cross-country differences on a single measure takes slightly more effort than using a shared axis.

## Question 3
- **Base year:** 1989
- **Average annual growth rate of GDP per capita (1950–2022):** 2.79%

Panel (b) gives the truer picture of Hungary's growth because a log scale shows steady percentage growth rates as straight lines, whereas panel (a)'s linear scale makes later percentage gains look bigger simply because Hungary's income level is already higher. I picked 1989 as the base year because it is the last year before Hungary's shift away from central planning; picking a different base year scales the whole index up or down evenly and shifts the 100 reference line, which changes how earlier and later periods look to a reader. Over 2018-2022, the centered 5-year moving average and the HP trend (lambda = 100) behave differently because a centered moving average needs future years and leaves 2021 and 2022 blank, whereas the HP trend runs all the way to 2022 and stays close to recent log GDP per capita values (10.273 HP trend versus 10.291 log GDP per capita in 2022).

## Question 4
- **Focus country (Hungary) doubling year:** 1969
- **Standard deviation of log GDP per capita across the six countries:** 1950 = 0.77, 2022 = 0.91

Across my six countries, the standard deviation of log GDP per capita rose from 0.77 in 1950 to 0.91 in 2022 (after reaching about 1.03 in 1980 and dipping to 0.97 in 2000), showing overall divergence across the full period even after easing from its earlier peak; across all 141 countries, dispersion rose more steadily from 0.94 to 1.27. Figure 4b shows what Figure 4a hides by lining countries up at their own doubling year (year 0) instead of calendar years, making it easier to see how growth diverged after doubling—Lao PDR (312 at year 25) and Tanzania (223 at year 19) pushed well ahead after doubling, while Hungary (121 at year 25) and Iran (122 at year 25) grew much more slowly. Because there are only six countries in the group, any conclusion about convergence has a strong small-sample limitation and may not match global patterns.
