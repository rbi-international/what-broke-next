# Part II. Pattern Classification and Classical Machine Learning

**Driving problem:** hand-written rules break on every case their author did not imagine, and a model that is perfect
on the data it has seen can fail on the data it has not.

The whole part follows **one problem**: predicting which students will be placed, on an invented but realistic dataset
of 1,200 students ([data/README.md](data/README.md)). Every model is built **from scratch in NumPy first**, then with
scikit-learn, and the two must agree. This is also where the scientific Python libraries arrive: pandas, Matplotlib,
SciPy and scikit-learn.

| # | Notebook | What broke | What fixes it | Libraries introduced |
| --- | --- | --- | --- | --- |
| II.0 | [The data toolkit](00_data_toolkit_pandas_sklearn.ipynb) | Spreadsheets break when sorted and cannot be re-run | pandas, cleaning in code, plots, the scikit-learn pattern, a baseline | pandas, Matplotlib, scikit-learn |
| II.1 | [The pattern problem and k-NN](01_pattern_problem_knn.ipynb) | Hand-written rules fail on students nobody imagined | Learning from examples: k-nearest neighbours, standardisation and min-max scaling, Minkowski distances, ties, pipelines | `KNeighborsClassifier`, `StandardScaler`, `Pipeline` |
| II.2 | [Training, testing and overfitting](02_training_testing_overfitting.ipynb) | k = 1 scores 100% on seen data and fails on new students; choosing on the test set inflates it | Three-way splits, cross-validation, grid search, learning curves, leakage | `cross_val_score`, `GridSearchCV`, `learning_curve` |
| II.3 | [Linear regression](03_linear_regression.ipynb) | k-NN predicts no numbers and gives no formula | Least squares, slope as r·s_y/s_x, a full table by hand, the normal equation and the half-MSE gradient (derived), coefficients, MAE, RMSE, R² and adjusted R², VIF, residuals | SciPy `linalg.lstsq`, `LinearRegression` |
| II.4 | [Logistic regression](04_logistic_regression.ipynb) | A straight line predicts "placed" as 1.58 or -0.37 | Linear to logistic in one change, sigmoid and log-odds both ways, likelihood by hand, log loss and its gradient (derived), odds ratios, decision boundary, calibration, one-vs-rest | `LogisticRegression`, `calibration_curve`, `make_pipeline` |
| II.5 | [Regularisation: ridge and lasso](05_regularisation_ridge_lasso.ipynb) | 94 features and 200 students: 100% on training, 64% on new students | L2 and L1 penalties (both derived), ridge and ISTA from scratch, why L1 gives zeros, bias-variance (derived), weight decay | `Ridge`, `Lasso`, `LogisticRegression(C=...)`, `GridSearchCV` |
| II.6 | [Evaluation metrics: precision, recall, F1, ROC](06_evaluation_metrics.ipynb) | 93% accuracy on dream offers, when saying "no" to everyone scores 91% | Confusion matrix, the accuracy paradox by hand, base-rate effect, F1, AUC as a probability, cost-optimal threshold (all derived), PR curves, bootstrap CIs for metrics, pass@k, ranking metrics | `confusion_matrix`, `roc_auc_score`, `average_precision_score`, `precision_recall_curve` |
| II.7 | [Decision trees](07_decision_trees.ipynb) | Logistic regression gets Mrs. Kaur's exact "or/and" rule wrong for 1 student in 10 | Trees as rules, Gini as a probability and information gain (derived), the hostel example by hand, midpoint thresholds, a tree from scratch matching scikit-learn, pruning by cost-complexity (derived), regression trees, honest comparison with logistic regression | `DecisionTreeClassifier`, `DecisionTreeRegressor`, `export_text`, `permutation_importance` |
| II.8 | Ensembles: forests and boosting | One tree flips with every new batch | Coming next | `RandomForestClassifier`, gradient boosting |
| II.9 | SVMs and kernels | Many lines separate the classes; which is safest? | Planned: maximal margin, soft margin and C, kernels, the dot-product form | `SVC` |
| II.10 | Unsupervised learning | The new batch has no labels | Planned: k-means and k-means++, hierarchical, DBSCAN, cluster validation, PCA | `KMeans`, `DBSCAN`, `PCA` |
| II.11 | Real data I: missing values | Drop every row with a gap and a third of the students vanish | Planned: mean, median and mode, random sample, end of distribution, arbitrary value, missing indicator, frequent category, KNN and iterative (MICE) imputation, each with code and its trade-offs | `SimpleImputer`, `KNNImputer`, `IterativeImputer`, `MissingIndicator` |
| II.12 | Real data II: categories | A branch name cannot be multiplied by a weight | Planned: one-hot (and top-k one-hot), ordinal, count or frequency, target-guided ordinal, mean (target) encoding, probability-ratio encoding, the dummy trap and target leakage | `OneHotEncoder`, `OrdinalEncoder`, `TargetEncoder` |
| II.13 | Real data III: scaling and transformations | Skewed features bend lines and slow gradient descent | Planned: standard, min-max and robust scaling, log, reciprocal, square-root, exponential and Box-Cox transforms, Q-Q plots, dates as features | `RobustScaler`, `PowerTransformer`, `QuantileTransformer` |
| II.14 | Real data IV: outliers and imbalance | One typo of 98 in a CGPA column moves the whole line | Planned: z-score, IQR (Tukey), MAD, DBSCAN, isolation forest, LOF, elliptic envelope, one-class SVM, ECOD; class imbalance and SMOTE | `IsolationForest`, `LocalOutlierFactor`, `EllipticEnvelope` |
| II.15 | Real data V: feature selection and tuning, end to end | Fifty columns, a leaking one, and a grid search that takes all night | Planned: filter (chi-square, mutual information, correlation), tree importance, randomised and Bayesian search, Optuna, one leak-free `ColumnTransformer` pipeline | `SelectKBest`, `RandomizedSearchCV`, `ColumnTransformer`, Optuna |

Recommended companions (free): J. VanderPlas, *Python Data Science Handbook*, 2nd edition; G. James, D. Witten,
T. Hastie, R. Tibshirani and J. Taylor, *An Introduction to Statistical Learning with Applications in Python* (ISLP);
the scikit-learn user guide.
