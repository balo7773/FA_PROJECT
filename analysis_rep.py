#!/usr/bin/python3

from .FA import Company

class Analysis(Company):
    RULES = {
        # P & L - PROFITABILITY RATIOS
        'gross_profit_margin' : [
            {
                'condition': lambda v, g: v < 20, 
                'flag' : 'red', 
                'message' : 'Inefficient production or low pricing power; direct manufacturing costs consume too much revenue.'
            },
            {
                'condition': lambda v, g: 20 <= v < 50 and g >= 0,
                'flag': 'yellow',
                'message': "Direct business costs are within an acceptable range, and the expanding growth trend reflects effective cost control. \
                           However, sudden macroeconomic shocks or an unstable local operating environment can cause direct costs to surge, pulling the metric down to red."  
            },
            {
                'condition': lambda v, g: 20 <= v < 50 and g < 0,
                'flag': 'yellow',
                'message': "Gross profit margins sit at an acceptable range but are actively shrinking due to increased direct costs. \
                           If these expenses escalate and local economic conditions become unfavorable, margins will suffer more and drop to red."
            },
            {
                'condition': lambda v, g: v >= 50, 
                'flag' : 'green', 
                'message' : 'Strong pricing power, profitable product and highly scalable cost structure; production expenses are exceptionally low relative to sales price.'
            },
        ],

        'operating_profit_margin' : [
            {
                'condition': lambda v, g: v < 10, 
                'flag' : 'red', 
                'message' : 'Weak business model with high overhead costs; operational expenses leave almost no safety buffer to cover interest and taxes.'
            },
            {
                'condition': lambda v, g: 10 <= v < 20 and g >= 0,
                'flag': 'yellow',
                'message': "Operational expenses are within an acceptable range, and the expanding growth trend reflects effective management control. \
                           However, sharp spikes in operational costs or inflationary pressures and increasedadministrative expenses can quickly inflate overhead, pulling the metric down to red."
            },
            {
                'condition': lambda v, g: 10 <= v < 20 and g < 0,
                'flag': 'yellow',
                'message': "Operational profit margins sit at an acceptable range but are actively shrinking due to expanding operational costs. \
                           If non-essential administrative spending leaks escalate and the domestic business climate worsens, operational efficiency will decay further and drop to red."
            },
            {
                'condition': lambda v, g: v >= 20, 
                'flag' : 'green', 
                'message' : 'Highly scalable business model with immense operational leverage; core corporate engine generates premium returns on daily operations.'
            },
        ],

        'profit_bfor_tax_margin' : [
            {
                'condition': lambda v, g: v < 8, 
                'flag' : 'red', 
                'message' : 'High financial risk; narrow pre-tax margins leave the company highly vulnerable to interest rate hikes or minor operational downturns.'
            },
            {
                'condition': lambda v, g: 8 <= v < 18 and g >= 0,
                'flag': 'yellow',
                'message': "Pre-tax profitability sits within an acceptable boundary, and the expanding growth trend reflects a successful deleveraging strategy or improved treasury yields. \
                           However, aggressive central bank monetary tightening or steep foreign-denominated revaluation losses will balloon financing expenses, pulling the metric down to red."
            },
            {
                'condition': lambda v, g: 8 <= v < 18 and g < 0,
                'flag': 'yellow',
                'message': "Profit before tax margins occupy an acceptable range but are actively shrinking due to financing leaks eating into core operational gains. \
                           If debt-servicing costs continue to compound under a punitive interest rate environment, financial leverage will crush remaining earnings and drop the metric to red."
            },
            {
                'condition': lambda v, g: v >= 18, 
                'flag' : 'green', 
                'message' : 'Excellent capital efficiency; minimal debt burden or exceptional core returns provide a highly secure, premium pre-tax position.'
            },
        ],

        'net_profit_margin' : [
            {
                'condition': lambda v, g: v < 6, 
                'flag' : 'red', 
                'message' : 'Thin bottom-line returns; inadequate cash remaining to reliably pay dividends or build retained earnings for future growth.'
            },
            {
                'condition': lambda v, g: 6 <= v < 14 and g >= 0,
                'flag': 'yellow',
                'message': "Net profitability sits within an acceptable range, and the expanding growth trend reflects improving bottom-line discipline. \
                           However, a sudden spike in financing costs or tax obligations can rapidly erode this buffer and pull the metric toward red."
            },
            {
                'condition': lambda v, g: 6 <= v < 14 and g < 0,
                'flag': 'yellow',
                'message': "Net profit margins occupy an acceptable range but are actively shrinking — bottom-line gains are being quietly consumed by rising costs below the operating line. \
                           If financing expenses or effective tax rates continue to compound, remaining earnings will be squeezed further and drop the metric to red."
            },
            {
                'condition': lambda v, g: v >= 14, 
                'flag' : 'green', 
                'message' : 'Elite bottom-line cash generation; exceptional capacity to maximize both shareholder dividend payouts and corporate retained earnings.'
            },
        ],

        # BALANCE SHEET - LIQUIDITY RATIOS
        'cash_ratio': [
            # 1. Extreme distress – almost no cash buffer
            {
                'condition': lambda v, g: v < 0.10,
                'flag': 'red',
                'message': 'Cash reserves are critically low. The company cannot cover even 10% of its short-term liabilities with cash on hand. It relies entirely on collecting receivables or selling inventory just to pay bills due now.'
            },
            
            # 2. Very low and shrinking – high risk of insolvency
            {
                'condition': lambda v, g: 0.10 <= v < 0.20 and g < 0,
                'flag': 'red',
                'message': 'Cash coverage is dangerously thin and still falling. With less than 20% of current liabilities covered by cash, any unexpected expense or delay in collections could push the company into a liquidity crisis.'
            },
            
            # 3. Very low but improving – fragile, but management is addressing it
            {
                'condition': lambda v, g: 0.10 <= v < 0.20 and g >= 0,
                'flag': 'yellow',
                'message': 'Cash buffer is still weak (below 20% of short-term debt), but the improving trend shows management is building liquidity. The company remains vulnerable until the ratio climbs above 0.20.'
            },
            
            # 4. Acceptable but shrinking – monitor closely
            {
                'condition': lambda v, g: 0.20 <= v < 0.50 and g < 0,
                'flag': 'yellow',
                'message': 'Cash coverage is within a workable range, but the ratio is declining. If cash reserves continue to drop, the company will lose its safety cushion and may struggle to meet upcoming obligations.'
            },
            
            # 5. Acceptable and stable or improving – healthy
            {
                'condition': lambda v, g: 0.20 <= v < 0.50 and g >= 0,
                'flag': 'yellow',
                'message': 'Cash ratio is adequate (20–50% of current liabilities covered by cash). The stable or improving trend indicates good liquidity management, though it still relies partly on receivables and inventory for full coverage.'
            },
            
            # 6. Strong – green zone
            {
                'condition': lambda v, g: 0.50 <= v <= 1.00,
                'flag': 'green',
                'message': 'Strong cash position. The company can cover 50–100% of its short-term liabilities with cash alone, providing a solid buffer against unexpected shocks without hoarding excessive idle cash.'
            },
            
            # 7. Excess cash – inefficient capital deployment
            {
                'condition': lambda v, g: v > 1.00,
                'flag': 'blue',
                'message': 'Excess cash on hand. The company holds more cash than its entire current liabilities, which may indicate poor capital allocation. This cash could be used for debt repayment, reinvestment, dividends, or buybacks to improve returns.'
            },
        ],

        'quick_ratio': [
            {
                'condition': lambda v, g: v < 0.5,
                'flag': 'red',
                'message': 'Cash and receivables alone cannot cover short-term liabilities. The company depends heavily on selling inventory or raising emergency funds.'
            },
            {
                'condition': lambda v, g: 0.5 <= v < 1.0 and g >= 0,
                'flag': 'yellow',
                'message': 'Quick liquidity is acceptable, and the improving trend indicates better cash or receivable management. Still, any delay in collections could strain the position.'
            },
            {
                'condition': lambda v, g: 0.5 <= v < 1.0 and g < 0,
                'flag': 'yellow',
                'message': 'Quick ratio is within a workable range but declining. If receivables slow down or cash reserves drop, the company may fall into red.'
            },
            {
                'condition': lambda v, g: v >= 1.0,
                'flag': 'green',
                'message': 'Excellent immediate liquidity. The company can pay all current liabilities without selling any inventory.'
            },
        ],

        'current_ratio': [
            {
                'condition': lambda v, g: v < 1.0,
                'flag': 'red',
                'message': 'Short-term debts exceed short-term assets. The company may struggle to pay bills due within 12 months.'
            },
            {
                'condition': lambda v, g: 1.0 <= v < 2.0 and g >= 0,
                'flag': 'yellow',
                'message': 'Liquidity is acceptable, and the improving trend shows better short-term coverage. However, a sudden drop in sales or tightening credit can quickly push it below 1.0.'
            },
            {
                'condition': lambda v, g: 1.0 <= v < 2.0 and g < 0,
                'flag': 'yellow',
                'message': 'Liquidity is currently adequate but shrinking. If current liabilities keep growing faster than current assets, the company will face red-zone pressure.'
            },
            {
                'condition': lambda v, g: v >= 2.0,
                'flag': 'green',
                'message': 'Strong short-term safety net. The company holds at least twice as many current assets as current liabilities.'
            },
        ]
    }

    def __init__(self, name: str):
        super().__init__(name)

    def evaluate(self, metric_name, year, quarter):
        value = self.output[year][quarter].get(metric_name)
        
        # Compute growth only if base year is provided
        growth = None
        base_year = year - 1
        growth = self.calculate_yoy_growth(base_year, year, metric_name)
        
        rules = self.RULES.get(metric_name, [])
        for rule in rules:
            if rule['condition'](value, growth):
                return {
                    'flag': rule['flag'],
                    'message': rule['message'],
                    'value': value,
                    'growth': growth
                }

    def cross_check_liquidity(self, current_flag, quick_flag, cash_flag):
        if all(f == 'red' for f in [current_flag, quick_flag, cash_flag]):
            return {
                'flag': 'red',
                'message': 'All three liquidity metrics are in red simultaneously — genuine short-term solvency risk.'
            }
        if current_flag == 'green' and cash_flag == 'red':
            return {
                'flag': 'yellow',
                'message': 'Current ratio is healthy but cash is thin — liquidity depends on inventory conversion or receivables collection speed.'
            }

        