Limits

GitHub web upload 25 MB per file tak, git push 100 MB per file tak. Free Streamlit apps ke resources limited hain aur inactivity ke baad so jaate hain (wake button dabao). joblib file sirf trusted source se load karo. API keys, passwords ya personal data upload mat karo.

4. Interview preparation
Project explanation (bolne ke liye)

"Maine Ames Housing data par house ki selling price predict karne wala system banaya. Yeh supervised regression problem hai. Data clean kiya, EDA kiya, HouseAge, TotalBath aur TotalSF features banaye, imputation, scaling aur one-hot encoding ek pipeline me rakhe. Linear, Ridge, Decision Tree, Random Forest aur Gradient Boosting ko cross-validation se compare kiya, best model ko Streamlit par deploy kiya. Use: sellers, buyers aur agents ke liye price estimate. Limitation: purana, ek hi city ka data. Aage: zyada features, naya data, price range dikhana."

20 questions aur answers
House price prediction kya hai? Ghar ki details se uski selling price ka estimate.
Regression kya hai? Continuous number predict karna, jaise price.
Supervised learning? Aise data se seekhna jisme sahi answer (SalePrice) diya ho.
Linear Regression? Features aur price ke beech best weighted sum (line) nikalta hai.
Decision Tree? Data ko sawaalon se baant-ta hai. Akela tree aasani se overfit karta hai.
Random Forest? Alag samples par bahut trees, unka average. Variance kam hota hai.
Gradient Boosting? Trees ek ke baad ek; har naya tree pichhli galti sudharta hai.
Feature engineering? Purane columns se useful naye columns banana.
One-Hot Encoding? Har category ke liye alag 0/1 column.
Imputation? Missing value bharna: numbers me median, categories me sabse common value.
Overfitting aur underfitting? Overfit: training achhi, naye data par kharab. Underfit: dono kharab.
MAE? Average absolute galti, dollars me.
MSE? Galti ke square ka average; badi galti par zyada penalty.
RMSE? MSE ka square root, price ki unit me.
R² Score? Price ke variation ka kitna hissa model samjhata hai. 1 best; negative bhi ho sakta hai.
Cross-validation? Training data ke 5 hisse; har baar 4 par train, 1 par check.
Log transform kyun? Price skewed hoti hai; log se mehenge gharon ka asar balanced hota hai.
Test set se model kyun nahi chuna? Tab test score biased ho jata; isliye CV se chuna.
Pipeline kyun? Training aur deployment me same preprocessing, aur data leakage se bachav.
Deployment kaise kiya? Joblib se pipeline save, Streamlit app, GitHub, Streamlit Community Cloud.
