"""بيانات سيناريو تدريبي افتراضي، مش أرقام فعلية من شركة أو سوق."""

# الأسماء والقيم دي للتجربة والتعليم، والفريق يقدر يعدلها من التطبيق.
COMPANY_NAME = "Nile & Bean"
INDUSTRY = "Small online coffee retailer"
BUSINESS_PROBLEM = (
    "The team must choose one first-quarter marketing campaign for a new online store. "
    "The choice should balance campaign fit with uncertain net profit."
)
DECISION_GOAL = "Select a launch campaign that performs well across both strategic criteria and demand outcomes."

CAMPAIGNS = [
    "Creator partnerships",
    "Campus sampling",
    "Paid social and search",
]

CRITERIA = [
    "Budget efficiency",
    "Audience reach",
    "Conversion potential",
    "Launch speed",
]
CRITERION_WEIGHTS_PERCENT = [35, 25, 25, 15]

# الدرجات من 1 لـ 5، وكل ما الدرجة تعلى يبقى الأداء أحسن في المعيار.
DECISION_SCORES = [
    [3, 4, 4, 3],
    [4, 3, 3, 2],
    [2, 5, 3, 5],
]

# الأرباح الصافية بالجنيه المصري بالألف، وهي افتراضات تعليمية قابلة للتعديل.
DEMAND_STATES = ["Low demand", "Base demand", "High demand"]
STATE_PROBABILITIES_PERCENT = [25, 50, 25]
PAYOFFS_EGP_THOUSANDS = [
    [-8, 18, 44],
    [-4, 14, 30],
    [-15, 22, 60],
]
