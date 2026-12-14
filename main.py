import pandas as pd
import geopandas as gpd
import numpy as np
import plotly.express as px
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error
from scipy.stats import pearsonr
import json
GEOID_ADJACENCY_FILENAME="countypres_adjacency.csv"

ORIGINAL_FILENAME="countypres_2000-2024.csv"
PARTISAN_FILENAME="county_presidential_output/partisan_aggregate.csv"
TIME_SHIFT_FILENAME="county_presidential_output/dif_lean.csv"
FLOCKING_FILENAME="county_presidential_output/neighboring.csv"
COMBINED_GINI_INDEX="combined_gini.csv"


"""
L=(D-R)/(D+R)
+1 DEMOCRATR
0 TIED
-1 REPUBLICAN
DROP NON MAINLAND

filter into democrat republican other votes purely
county 2000-2024
"""