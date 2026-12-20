from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

from sklearn.linear_model import LogisticRegression
from sklearn.compose import ColumnTransformer
from sklear.preprocessing import OneHotEncoder

categorical_features = df.select_dtypes(include=["object", "category", "string"]).columns.to_list()
numerical_features = df.select_dtypes(include=["int64", "float64"]).columns.to_list()

df_encoded = pd.get_dummies(df, columns=categorical_features, dtype="int")
preprocessor = ColumnTransformer([
 ("categorical", OneHotEncoder(drop="first", handle_unknown="ignore"), categorical_features), ("numerical", StandardScaler(), numerical_features)   
]
)


