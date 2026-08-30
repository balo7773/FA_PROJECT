#!/usr/bin/python3
#analysis_rep.py
from .FA import Company

class Analysis(Company):
    RULES = {
        # P & L 
        # PROFITABILITY RATIOS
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

        # BALANCE SHEET
        # LIQUIDITY RATIOS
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
        ],

        # SOLVENCY RATIOS
        'debt_to_equity': [
            # 1. Negative equity – insolvent
            {
                'condition': lambda v, g: v <= 0,
                'flag': 'red',
                'message': 'Shareholders equity is negative. Liabilities exceed total assets, meaning the company is technically insolvent. This is a critical distress signal.'
            },
            # 2. Very high leverage and rising
            {
                'condition': lambda v, g: v >= 2.0 and g >= 0,
                'flag': 'red',
                'message': 'Extremely high debt relative to equity, and the leverage is still increasing. The company is highly vulnerable to rising interest rates or any drop in earnings.'
            },
            # 3. Very high leverage but declining
            {
                'condition': lambda v, g: v >= 2.0 and g < 0,
                'flag': 'yellow',
                'message': 'Debt is still very high, but the trend is improving compared to the previous year. Management is reducing leverage, but the company remains at risk until the ratio falls below 2.0.'
            },
            # 4. Moderate leverage, rising
            {
                'condition': lambda v, g: 1.0 <= v < 2.0 and g >= 0,
                'flag': 'yellow',
                'message': 'Leverage is within a common range, but debt is growing faster than equity. If this trend continues, the company may become over-leveraged.'
            },
            # 5. Moderate leverage, stable or declining
            {
                'condition': lambda v, g: 1.0 <= v < 2.0 and g < 0,
                'flag': 'yellow',
                'message': 'Leverage is moderate and improving. The company is reducing its reliance on debt, which lowers long-term risk.'
            },
            # 6. Low leverage
            {
                'condition': lambda v, g: 0 < v < 1.0,
                'flag': 'green',
                'message': 'Conservative capital structure. The company uses mostly equity to finance assets, providing a strong buffer against downturns. However, it may be missing opportunities to use cheap debt for growth.'
            },
            # 7. Zero debt – possibly underleveraged
            {
                'condition': lambda v, g: v == 0,
                'flag': 'blue',
                'message': 'The company has no debt at all. While this eliminates default risk, it may indicate an overly cautious management that is not using leverage to maximize shareholder returns.'
            },
        ],

        'debt_to_asset': [
            {
                'condition': lambda v, g: v > 1.0,
                'flag': 'red',
                'message': 'Total liabilities exceed total assets. The company has negative net worth and is insolvent on paper.'
            },
            {
                'condition': lambda v, g: 0.6 <= v <= 1.0 and g >= 0,
                'flag': 'red',
                'message': 'More than 60% of assets are financed by debt, and the ratio is still climbing. The company is highly leveraged and faces severe solvency risk.'
            },
            {
                'condition': lambda v, g: 0.6 <= v <= 1.0 and g < 0,
                'flag': 'yellow',
                'message': 'Debt burden is high but decreasing. The company is paying down liabilities, but it still relies heavily on creditors.'
            },
            {
                'condition': lambda v, g: 0.4 <= v < 0.6 and g >= 0,
                'flag': 'yellow',
                'message': 'Moderate debt-to-assets, but the trend is upward. The company is taking on more debt relative to its assets, which could become problematic.'
            },
            {
                'condition': lambda v, g: 0.4 <= v < 0.6 and g < 0,
                'flag': 'yellow',
                'message': 'Moderate leverage with a positive trend. The company is gradually reducing its debt burden.'
            },
            {
                'condition': lambda v, g: v < 0.4,
                'flag': 'green',
                'message': 'Low debt-to-assets. The company owns most of its assets outright, giving it strong financial stability.'
            },
        ],

        'equity_multiplier': [
            {
                'condition': lambda v, g: v <= 0,
                'flag': 'red',
                'message': 'Negative equity. Total assets are less than total liabilities; the company is insolvent.'
            },
            {
                'condition': lambda v, g: v >= 3.0 and g >= 0,
                'flag': 'red',
                'message': 'High financial leverage and still increasing. Assets are more than three times equity, meaning the company is heavily reliant on debt.'
            },
            {
                'condition': lambda v, g: v >= 3.0 and g < 0,
                'flag': 'yellow',
                'message': 'High leverage but trending down. The company is reducing debt relative to equity, but risk remains elevated.'
            },
            {
                'condition': lambda v, g: 2.0 <= v < 3.0 and g >= 0,
                'flag': 'yellow',
                'message': 'Moderate leverage that is rising. The company is taking on more debt, which increases financial risk.'
            },
            {
                'condition': lambda v, g: 2.0 <= v < 3.0 and g < 0,
                'flag': 'yellow',
                'message': 'Moderate leverage with improving trend. Debt is being paid down relative to equity.'
            },
            {
                'condition': lambda v, g: v == 1.0,
                'flag': 'blue',
                'message': 'Zero debt. Assets are fully financed by equity. While extremely safe, this may indicate missed opportunities to use debt efficiently.'
            },
            {
                'condition': lambda v, g: 1.0 < v < 2.0,
                'flag': 'green',
                'message': 'Low leverage. The company uses mostly equity to finance its assets, providing a solid safety margin.'
            },
        ],

        'interest_coverage': [
            {
                'condition': lambda v, g: v < 0,
                'flag': 'red',
                'message': 'Negative EBIT. The company is losing money before even paying interest, making it impossible to cover debt costs from operations.'
            },
            {
                'condition': lambda v, g: 0 <= v < 1.5 and g >= 0,
                'flag': 'red',
                'message': 'Earnings are insufficient to comfortably cover interest. The coverage ratio is below 1.5 and not improving, leaving the company highly exposed to any downturn.'
            },
            {
                'condition': lambda v, g: 0 <= v < 1.5 and g < 0,
                'flag': 'yellow',
                'message': 'Interest coverage is still weak, but it is improving. The company is generating more earnings relative to its interest expense, but remains at risk.'
            },
            {
                'condition': lambda v, g: 1.5 <= v < 3.0 and g >= 0,
                'flag': 'yellow',
                'message': 'Adequate interest coverage and trending upward. The company can pay its interest, but a significant earnings drop could still cause problems.'
            },
            {
                'condition': lambda v, g: 1.5 <= v < 3.0 and g < 0,
                'flag': 'yellow',
                'message': 'Coverage is acceptable but declining. The company is losing its buffer, and if the trend continues it may struggle to meet interest payments.'
            },
            {
                'condition': lambda v, g: v > 10.0,
                'flag': 'blue',
                'message': 'Extremely high interest coverage (above 10x). While this suggests very low financial risk, it may also indicate the company is underutilizing debt and could safely take on more leverage to boost returns.'
            },
            {
                'condition': lambda v, g: v >= 3.0,
                'flag': 'green',
                'message': 'Strong interest coverage. The company generates at least three times the earnings needed to cover its interest expense, providing a wide safety margin.'
            },
        ],

        # EFFICIENCY RATIOS
        'asset_turnover': [
            {
                'condition': lambda v, g: v < 0.5 and g < 0,
                'flag': 'red',
                'message': 'Assets are generating very little revenue, and efficiency is still declining. The company may be holding unproductive assets or facing weak demand.'
            },
            {
                'condition': lambda v, g: v < 0.5 and g >= 0,
                'flag': 'yellow',
                'message': 'Asset turnover is low, but the trend is improving. Management is starting to use assets more efficiently, though the company still lags behind typical benchmarks.'
            },
            {
                'condition': lambda v, g: 0.5 <= v < 1.0 and g < 0,
                'flag': 'yellow',
                'message': 'Asset turnover is within a normal range but declining. The company is becoming less efficient at converting assets into revenue, which may indicate slowing sales or overinvestment.'
            },
            {
                'condition': lambda v, g: 0.5 <= v < 1.0 and g >= 0,
                'flag': 'yellow',
                'message': 'Asset turnover is moderate and stable or improving. The company is using its assets reasonably well, but there is still room to improve efficiency.'
            },
            {
                'condition': lambda v, g: v > 3.0,
                'flag': 'blue',
                'message': 'Extremely high asset turnover (above 3x). While this suggests exceptional efficiency, it may also indicate the company is stretching its asset base too thin, risking quality or capacity constraints.'
            },
            {
                'condition': lambda v, g: v >= 1.0,
                'flag': 'green',
                'message': 'High asset turnover. The company generates at least one dollar of revenue for every dollar of assets, indicating strong operational efficiency.'
            },
        ],

        'inventory_turnover': [
            {
                'condition': lambda v, g: v < 3 and g < 0,
                'flag': 'red',
                'message': 'Inventory is turning over less than 3 times a year and slowing further. The company likely has excess stock, tying up cash in unsold goods and risking obsolescence.'
            },
            {
                'condition': lambda v, g: v < 3 and g >= 0,
                'flag': 'yellow',
                'message': 'Inventory turnover is low, but improving. The company is beginning to clear stock faster, but it still holds inventory far longer than efficient peers.'
            },
            {
                'condition': lambda v, g: 3 <= v < 6 and g < 0,
                'flag': 'yellow',
                'message': 'Inventory turnover is acceptable but declining. Products are sitting on shelves longer, which could lead to markdowns or write‑offs if the trend continues.'
            },
            {
                'condition': lambda v, g: 3 <= v < 6 and g >= 0,
                'flag': 'yellow',
                'message': 'Inventory turnover is within a normal range and stable or improving. The company is managing its stock adequately, though there is still room for faster turnover.'
            },
            {
                'condition': lambda v, g: 6 <= v < 12,
                'flag': 'green',
                'message': 'Inventory moves quickly. The company sells and replaces its inventory at least 6 times a year, keeping cash free and reducing storage and obsolescence costs.'
            },
            {
                'condition': lambda v, g: v > 12,
                'flag': 'blue',
                'message': 'Extremely high inventory turnover (above 12x). While this indicates very strong demand or minimal inventory, it may also mean the company is understocked and losing sales due to shortages.'
            },
        ],

        'receivables_turnover': [
            {
                'condition': lambda v, g: v < 5 and g < 0,
                'flag': 'red',
                'message': 'Customers are paying very slowly, and the collection period is getting even longer. The company is tying up cash in unpaid invoices and may face rising bad debts.'
            },
            {
                'condition': lambda v, g: v < 5 and g >= 0,
                'flag': 'yellow',
                'message': 'Receivables turnover is low, but improving. The company is starting to collect faster, though it still waits too long to convert sales into cash.'
            },
            {
                'condition': lambda v, g: 5 <= v < 10 and g < 0,
                'flag': 'yellow',
                'message': 'Receivables turnover is acceptable but declining. The company is taking longer to collect, which could strain liquidity if the trend continues.'
            },
            {
                'condition': lambda v, g: 5 <= v < 10 and g >= 0,
                'flag': 'yellow',
                'message': 'Receivables turnover is moderate and stable or improving. The company manages collections reasonably well, but there is still room to speed up cash inflows.'
            },
            {
                'condition': lambda v, g: v > 20,
                'flag': 'blue',
                'message': 'Extremely fast collection (above 20x). This usually means the company has very tight credit terms or mostly cash sales. While great for cash flow, it may also indicate overly strict policies that could be turning away customers.'
            },
            {
                'condition': lambda v, g: v >= 10,
                'flag': 'green',
                'message': 'Fast receivables turnover. The company collects from customers quickly, keeping cash flowing and minimizing the risk of unpaid invoices.'
            },
        ],

        'receivables_days': [
            # Red: extremely slow and not improving
            {
                'condition': lambda v, g: v > 90 and g >= 0,
                'flag': 'red',
                'message': 'Collection takes over 90 days and is not getting better. The company is financing customers for a full quarter or more, tying up critical cash and increasing default risk.'
            },
            # Yellow: extremely slow but improving
            {
                'condition': lambda v, g: v > 90 and g < 0,
                'flag': 'yellow',
                'message': 'DSO remains above 90 days, but the trend is improving. Management is starting to collect faster, though the company still waits far too long for payment.'
            },
            # Red: slow and worsening
            {
                'condition': lambda v, g: 60 < v <= 90 and g >= 0,
                'flag': 'red',
                'message': 'Collection takes 60–90 days and the trend is upward. The company is allowing customers to pay later and later, which will strain liquidity if unchecked.'
            },
            # Yellow: slow but improving
            {
                'condition': lambda v, g: 60 < v <= 90 and g < 0,
                'flag': 'yellow',
                'message': 'DSO is in the slow range (60–90 days) but decreasing. The company is gradually reducing collection times, though it still has a long way to go.'
            },
            # Yellow: acceptable range but rising – heading toward trouble
            {
                'condition': lambda v, g: 30 <= v <= 60 and g >= 0,
                'flag': 'yellow',
                'message': 'Collection period is acceptable (30–60 days) but rising. If this trend continues, DSO will enter the slow zone and pressure cash flow.'
            },
            # Blue: exceptionally fast – possible over-tight credit
            {
                'condition': lambda v, g: v < 15,
                'flag': 'blue',
                'message': 'Extremely fast collections (under 15 days). This likely means mostly cash sales or very tight credit terms. While great for liquidity, it may be limiting sales growth by turning away customers who need longer payment terms.'
            },
            # Green: acceptable range and stable or falling
            {
                'condition': lambda v, g: 30 <= v <= 60 and g < 0,
                'flag': 'green',
                'message': 'Collection period is within a normal range and improving. The company is collecting faster, freeing up cash and reducing credit risk.'
            },
            # Green: fast collection
            {
                'condition': lambda v, g: v < 30,
                'flag': 'green',
                'message': 'Excellent collection speed. The company receives payment in under 30 days, indicating strong credit control and a healthy cash cycle.'
            }
        ],

        'inventory_days': [
            # Red: extremely slow and worsening
            {
                'condition': lambda v, g: v > 90 and g >= 0,
                'flag': 'red',
                'message': 'Inventory sits for over 90 days and the trend is worsening. The company is tying up huge amounts of cash in unsold stock, risking obsolescence and markdowns.'
            },
            # Yellow: extremely slow but improving
            {
                'condition': lambda v, g: v > 90 and g < 0,
                'flag': 'yellow',
                'message': 'Inventory days are still above 90, but the trend is improving. Management is clearing stock faster, though the company still holds goods far longer than efficient peers.'
            },
            # Red: slow and getting worse
            {
                'condition': lambda v, g: 60 < v <= 90 and g >= 0,
                'flag': 'red',
                'message': 'Inventory turnover is slow (60–90 days) and slowing further. Products are piling up, consuming working capital and increasing storage and depreciation costs.'
            },
            # Yellow: slow but improving
            {
                'condition': lambda v, g: 60 < v <= 90 and g < 0,
                'flag': 'yellow',
                'message': 'Inventory days are in the slow range but decreasing. The company is gradually selling through stock faster, though it still has excess inventory relative to sales.'
            },
            # Yellow: acceptable range but rising
            {
                'condition': lambda v, g: 30 <= v <= 60 and g >= 0,
                'flag': 'yellow',
                'message': 'Inventory days are within a normal range but rising. The company is accumulating stock faster than it sells, which could lead to overstocking if not corrected.'
            },
            # Blue: extremely fast – possible stockouts
            {
                'condition': lambda v, g: v < 15,
                'flag': 'blue',
                'message': 'Inventory turns over in under 15 days. This may indicate very strong demand or a lean supply chain, but it could also mean the company is understocked and losing sales due to shortages.'
            },
            # Green: acceptable range and stable or falling
            {
                'condition': lambda v, g: 30 <= v <= 60 and g < 0,
                'flag': 'green',
                'message': 'Inventory turnover is healthy and improving. The company keeps stock moving quickly, minimizing storage costs and obsolescence risk.'
            },
            # Green: very fast turnover
            {
                'condition': lambda v, g: v < 30,
                'flag': 'green',
                'message': 'Excellent inventory management. Products sell within a month on average, keeping cash free and reducing the need for large warehouses.'
            }
        ],

        'payables_days': [
            # Red: extremely slow payment and still delaying further
            {
                'condition': lambda v, g: v > 90 and g >= 0,
                'flag': 'red',
                'message': 'The company takes over 90 days to pay suppliers and the delay is increasing. This aggressive stretching of payables may lead to suppliers cutting off credit or demanding cash upfront, disrupting the supply chain.'
            },
            # Yellow: extremely slow but improving (i.e., paying a bit faster)
            {
                'condition': lambda v, g: v > 90 and g < 0,
                'flag': 'yellow',
                'message': 'Payables days remain above 90, but the company is starting to pay suppliers a little sooner. While still very slow, the trend is reducing the risk of supplier backlash.'
            },
            # Yellow: slow payment and worsening
            {
                'condition': lambda v, g: 60 < v <= 90 and g >= 0,
                'flag': 'yellow',
                'message': 'The company is stretching payables to 60–90 days and the trend is upward. This boosts short-term cash flow but could damage supplier trust and lead to less favorable terms.'
            },
            # Green: slow payment but improving (toward normal)
            {
                'condition': lambda v, g: 60 < v <= 90 and g < 0,
                'flag': 'green',
                'message': 'Payables days are in the extended range (60–90 days) but decreasing. The company is gradually paying suppliers faster, balancing cash flow benefits with relationship management.'
            },
            # Green: normal payment terms and stable or slight improvement
            {
                'condition': lambda v, g: 30 <= v <= 60 and g >= 0,
                'flag': 'green',
                'message': 'Payment terms are within the normal 30–60 day window. The company is using standard supplier credit effectively without straining relationships.'
            },
            # Blue: paying extremely fast – possibly missing free financing
            {
                'condition': lambda v, g: 15 <= v < 30,
                'flag': 'blue',
                'message': 'The company pays suppliers in under 30 days. While this keeps suppliers happy, it may indicate the company is not taking advantage of free trade credit, unnecessarily tying up cash that could be used elsewhere.'
            },
            # Blue: extremely fast payment – possibly cash-rich or weak bargaining power
            {
                'condition': lambda v, g: v < 15,
                'flag': 'blue',
                'message': 'Payables are settled in under 15 days. This is unusually fast and may signal that the company has abundant cash or very little negotiating power with suppliers, sacrificing a valuable source of interest-free financing.'
            },
        ],

        'working_capital_to_assets': [
            # Red: negative working capital and worsening
            {
                'condition': lambda v, g: v < 0 and g <= 0,
                'flag': 'red',
                'message': 'Negative working capital and getting worse. Current liabilities exceed current assets, and the gap is widening. The company is funding long-term assets with short-term debt, a classic sign of financial distress.'
            },
            # Yellow: negative but improving
            {
                'condition': lambda v, g: v < 0 and g > 0,
                'flag': 'yellow',
                'message': 'Working capital is negative, but the trend is improving. The company is gradually closing the gap between current assets and liabilities, though it still relies on short-term borrowing to cover long-term needs.'
            },
            # Red: very thin buffer and shrinking
            {
                'condition': lambda v, g: 0 <= v < 0.10 and g < 0,
                'flag': 'red',
                'message': 'Working capital buffer is less than 10% of total assets and still shrinking. The company has almost no safety cushion for day-to-day operations and is at high risk of a liquidity crunch.'
            },
            # Yellow: thin but growing
            {
                'condition': lambda v, g: 0 <= v < 0.10 and g >= 0,
                'flag': 'yellow',
                'message': 'Working capital is positive but thin (under 10% of assets). The trend is stable or improving, but the company still has little room to absorb unexpected cash needs.'
            },
            # Yellow: adequate but declining
            {
                'condition': lambda v, g: 0.10 <= v < 0.20 and g < 0,
                'flag': 'yellow',
                'message': 'Working capital is at a reasonable level (10–20% of assets) but declining. If the trend continues, the buffer will become dangerously thin.'
            },
            # Blue: excessive working capital – possible inefficiency
            {
                'condition': lambda v, g: v > 0.40,
                'flag': 'blue',
                'message': 'Working capital is very high (over 40% of assets). While this signals extreme liquidity safety, it may also indicate inefficient use of capital—too much cash tied up in inventory or receivables that could be invested more productively.'
            },
            # Green: adequate and stable or improving
            {
                'condition': lambda v, g: 0.10 <= v < 0.20 and g >= 0,
                'flag': 'green',
                'message': 'Healthy working capital buffer. The company holds net short-term assets equal to 10–20% of total assets, providing a solid cushion for operations.'
            },
            # Green: strong buffer
            {
                'condition': lambda v, g: v >= 0.20,
                'flag': 'green',
                'message': 'Strong working capital position. More than 20% of total assets is covered by net short-term capital, giving the company ample liquidity to fund growth and weather downturns.'
            },
        ],

        # CASH FLOW STATEMENT
        # CASH FLOW RATIOS
        'earnings_quality_ratio': [
            # Red: profit positive but operating cash flow negative
            {
                'condition': lambda v, g: v < 0,
                'flag': 'red',
                'message': 'Net profit is positive but operating cash flow is negative. The company reports earnings but is actually burning cash – a classic sign of aggressive accounting or severe working capital problems.'
            },
            # Red: profit positive but cash flow far below profit and worsening
            {
                'condition': lambda v, g: 0 <= v < 0.5 and g < 0,
                'flag': 'red',
                'message': 'Operating cash flow covers less than half of reported profit and the ratio is falling. Earnings quality is deteriorating, suggesting profit is increasingly not backed by actual cash.'
            },
            # Yellow: low but improving
            {
                'condition': lambda v, g: 0 <= v < 0.5 and g >= 0,
                'flag': 'yellow',
                'message': 'Earnings quality is weak (Operating cash flow less than 50% of profit) but improving. The company is starting to convert more profit into cash, though it still relies heavily on non-cash items.'
            },
            # Yellow: moderate but declining
            {
                'condition': lambda v, g: 0.5 <= v < 0.8 and g < 0,
                'flag': 'yellow',
                'message': 'Earnings quality is acceptable but declining. Operating cash flow covers 50–80% of profit, but the trend shows a widening gap between profit and cash generation.'
            },
            # Blue: very high – possibly unsustainably high
                {
                    'condition': lambda v, g: v > 1.2,
                    'flag': 'blue',
                    'message': 'Operating cash flow is much higher than net profit (ratio above 1.2). While this suggests very strong cash generation, it may also result from large non-cash charges or one-time working capital releases. Investigate sustainability.'
                },
            # Green: moderate and stable/improving
            {
                'condition': lambda v, g: 0.5 <= v < 0.8 and g >= 0,
                'flag': 'green',
                'message': 'Healthy earnings quality. Operating cash flow covers 50–80% of net profit and is stable or improving, indicating most earnings are backed by real cash.'
            },
            # Green: strong quality
            {
                'condition': lambda v, g: 0.8 <= v <= 1.2,
                'flag': 'green',
                'message': 'Excellent earnings quality. Operating cash flow closely matches net profit, confirming that reported earnings are real and not an artifact of accounting.'
            },   
        ],

        'cash_flow_interest_coverage_ratio': [
            # Red: cannot cover interest from cash flow
            {
                'condition': lambda v, g: v < 1.0 and g <= 0,
                'flag': 'red',
                'message': 'Operating cash flow does not cover interest expense, and the situation is not improving. The company must rely on external financing or asset sales to pay debt costs.'
            },
            # Yellow: cannot cover but improving
            {
                'condition': lambda v, g: v < 1.0 and g > 0,
                'flag': 'yellow',
                'message': 'Operating cash flow still does not fully cover interest payments, but the trend is improving. The company is gradually moving toward being able to pay interest from operations.'
            },
            # Yellow: barely covers and worsening
            {
                'condition': lambda v, g: 1.0 <= v < 2.0 and g < 0,
                'flag': 'yellow',
                'message': 'Operating cash flow covers interest only 1–2 times, and coverage is declining. Any drop in net operating cash flow could make interest payments unaffordable.'
            },
            # Blue: extremely high coverage – possibly underleveraged
            {
                'condition': lambda v, g: v > 10.0,
                'flag': 'blue',
                'message': 'Operating cash flow interest coverage is above 10x. While this indicates very low financial risk, it may also mean the company is not using debt efficiently and could safely take on more leverage to boost returns.'
            },
            # Green: barely covers but improving
            {
                'condition': lambda v, g: 1.0 <= v < 2.0 and g >= 0,
                'flag': 'green',
                'message': 'Operating cash flow interest coverage is thin (1–2x) but stable or improving. The company is just able to pay interest from operations, though the safety margin is limited.'
            },
            # Green: adequate coverage
            {
                'condition': lambda v, g: 2.0 <= v <= 5.0,
                'flag': 'green',
                'message': 'Adequate operating cash flow interest coverage. The company generates 2–5 times the cash needed to pay interest, providing a reasonable safety buffer.'
            },
            # Green: strong coverage
            {
                'condition': lambda v, g: 5.0 < v <= 10.0,
                'flag': 'green',
                'message': 'Strong interest coverage. Operating cash flow exceeds interest expense by more than 5 times, giving the company ample room to absorb shocks.'
            },
        ],

        'operating_cash_flow_ratio': [
            # Red: very weak and worsening
            {
                'condition': lambda v, g: v < 0.2 and g < 0,
                'flag': 'red',
                'message': 'Operating cash flow covers less than 20% of current liabilities and is declining. The company cannot meet short-term obligations from cash generation alone.'
            },
            # Yellow: very weak but improving
            {
                'condition': lambda v, g: v < 0.2 and g >= 0,
                'flag': 'yellow',
                'message': 'Cash flow coverage of current liabilities is still low, but improving. The company is gradually generating more cash relative to its short-term debts.'
            },
            # Yellow: moderate but declining
            {
                'condition': lambda v, g: 0.2 <= v < 0.5 and g < 0,
                'flag': 'yellow',
                'message': 'Cash flow covers 20–50% of current liabilities but the ratio is falling. Liquidity from operations is shrinking, which could strain the ability to pay short-term bills.'
            },
             # Blue: extremely strong – possibly holding excess cash
            {
                'condition': lambda v, g: v > 1.0,
                'flag': 'blue',
                'message': 'Operating cash flow exceeds all current liabilities. While this indicates exceptional liquidity, it may also suggest the company is accumulating excess cash that could be deployed more productively.'
            },
            # Green: moderate and stable/improving
            {
                'condition': lambda v, g: 0.2 <= v < 0.5 and g >= 0,
                'flag': 'green',
                'message': 'Adequate cash flow coverage of current liabilities. The company generates enough cash to cover 20–50% of its short-term debts, with a stable or improving trend.'
            },
            # Green: strong
            {
                'condition': lambda v, g: 0.5 <= v <= 1.0,
                'flag': 'green',
                'message': 'Strong cash flow liquidity. Operating cash flow covers at least half of current liabilities, giving the company a solid buffer for short-term obligations.'
            },
        ],

        'fcf_margin': [
            # Red: negative and worsening
            {
                'condition': lambda v, g: v < 0 and g < 0,
                'flag': 'red',
                'message': 'Free cash flow is negative and getting worse. The company is burning cash, spending more on operations and investments than it brings in from sales.'
            },
            # Yellow: negative but improving
            {
                'condition': lambda v, g: v < 0 and g >= 0,
                'flag': 'yellow',
                'message': 'Free cash flow is still negative but the trend is improving. The company is moving toward breakeven cash generation.'
            },
            # Yellow: positive but thin and declining
            {
                'condition': lambda v, g: 0 <= v < 0.05 and g < 0,
                'flag': 'yellow',
                'message': 'Free cash flow margin is positive but below 5% and declining. The company has little room to absorb cost increases or revenue dips.'
            },
            # Blue: extremely high – possibly unsustainable
            {
                'condition': lambda v, g: v > 0.25,
                'flag': 'blue',
                'message': 'Free cash flow margin is above 25%. While this is outstanding, it may be the result of unusually low capital expenditures or one-time working capital gains. Verify if this level can be maintained.'
            },
            # Green: thin but stable/improving
            {
                'condition': lambda v, g: 0 <= v < 0.05 and g >= 0,
                'flag': 'green',
                'message': 'Free cash flow margin is modest (under 5%) but stable or improving. The company is generating a small cash surplus from each dollar of sales.'
            },
            # Green: healthy margin
            {
                'condition': lambda v, g: 0.05 <= v <= 0.15,
                'flag': 'green',
                'message': 'Healthy free cash flow margin. The company converts 5–15% of revenue into free cash, providing a solid foundation for growth and shareholder returns.'
            },
            # Green: excellent margin
            {
                'condition': lambda v, g: 0.15 < v <= 0.25,
                'flag': 'green',
                'message': 'Excellent free cash flow margin. More than 15% of revenue becomes free cash, indicating a highly cash-generative business model.'
            },
        ],

        'fcf_to_net_income': [
            # Red: profit positive but FCF negative
            {
                'condition': lambda v, g: v < 0,
                'flag': 'red',
                'message': 'Net profit is positive but free cash flow is negative. The company reports earnings but burns cash after capital expenditures – a serious warning sign.'
            },
            # Red: very low conversion and worsening
            {
                'condition': lambda v, g: 0 <= v < 0.5 and g < 0,
                'flag': 'red',
                'message': 'Less than 50% of net profit converts to free cash flow, and the ratio is falling. Earnings quality is deteriorating, and the company may be overstating its real cash generation.'
            },
            # Yellow: low but improving
            {
                'condition': lambda v, g: 0 <= v < 0.5 and g >= 0,
                'flag': 'yellow',
                'message': 'Free cash flow conversion is weak (under 50% of profit) but improving. The company is gradually turning more profit into cash.'
            },
            # Yellow: acceptable but declining
            {
                'condition': lambda v, g: 0.5 <= v < 1.0 and g < 0,
                'flag': 'yellow',
                'message': 'Cash conversion is acceptable (50–100% of profit) but declining. The gap between profit and free cash flow is widening.'
            },
            # Green: acceptable and stable/improving
            {
                'condition': lambda v, g: 0.5 <= v < 1.0 and g >= 0,
                'flag': 'green',
                'message': 'Good cash conversion. 50–100% of net profit becomes free cash flow, and the trend is stable or improving.'
            },
            # Green: strong conversion
            {
                'condition': lambda v, g: 1.0 <= v <= 2.0,
                'flag': 'green',
                'message': 'Excellent free cash flow conversion. The company generates more free cash than net profit, indicating high earnings quality and low capital intensity.'
            },
            # Blue: extremely high – possibly unsustainable
            {
                'condition': lambda v, g: v > 2.0,
                'flag': 'blue',
                'message': 'Free cash flow is more than double net profit. This may result from very low capex, large non-cash charges, or one-time working capital releases. Such a high ratio is unlikely to persist.'
            },
        ],

        'capex_to_revenue': [
            # Blue: extremely low – possibly underinvesting
            {
                'condition': lambda v, g: v < 0.03,
                'flag': 'blue',
                'message': 'Capital expenditure is less than 3% of revenue. While this may be normal for asset-light businesses, it could also indicate underinvestment in maintenance and future growth.'
            },
            # Green: low and stable/declining
            {
                'condition': lambda v, g: 0.03 <= v < 0.08 and g <= 0,
                'flag': 'green',
                'message': 'Low capital intensity. The company spends 3–8% of revenue on capex, which is manageable and leaves ample cash for other purposes.'
            },
            # Yellow: low but rising
            {
                'condition': lambda v, g: 0.03 <= v < 0.08 and g > 0,
                'flag': 'yellow',
                'message': 'Capital intensity is still moderate but increasing. The company is ramping up investment relative to sales, which could pressure free cash flow if revenue growth does not keep pace.'
            },
            # Green: moderate intensity
            {
                'condition': lambda v, g: 0.08 <= v <= 0.15 and g <= 0,
                'flag': 'green',
                'message': 'Moderate capital intensity. The company reinvests 8–15% of revenue into assets, a healthy level for maintaining and growing the business.'
            },
            # Yellow: moderate but rising
            {
                'condition': lambda v, g: 0.08 <= v <= 0.15 and g > 0,
                'flag': 'yellow',
                'message': 'Capex intensity is in the upper range and still rising. Heavy reinvestment may be necessary for growth but could strain cash flows.'
            },
            # Red: very high intensity
            {
                'condition': lambda v, g: v > 0.15,
                'flag': 'red',
                'message': 'Capital expenditure exceeds 15% of revenue. The company is spending heavily on assets, which may be required for survival in a capital-intensive industry, but it severely limits free cash flow.'
            },
        ],

        'cash_flow_to_debt': [
            # Red: very low and worsening
            {
                'condition': lambda v, g: v < 0.10 and g < 0,
                'flag': 'red',
                'message': 'Operating cash flow is less than 10% of total debt and declining. It would take more than 10 years of cash flow to repay debt, leaving the company highly vulnerable.'
            },
            # Yellow: very low but improving
            {
                'condition': lambda v, g: v < 0.10 and g >= 0,
                'flag': 'yellow',
                'message': 'Cash flow to debt is still weak, but improving. The company is gradually generating more cash relative to its debt load.'
            },
            # Yellow: adequate but declining
            {
                'condition': lambda v, g: 0.10 <= v < 0.30 and g < 0,
                'flag': 'yellow',
                'message': 'Cash flow covers 10–30% of total debt but the ratio is falling. Debt repayment ability is diminishing.'
            },
            # Blue: excellent – possibly underleveraged
            {
                'condition': lambda v, g: v > 0.50,
                'flag': 'blue',
                'message': 'Cash flow to debt is above 50%. The company could repay more than half its debt in one year from operating cash flow. While very safe, it may indicate the company is not using debt efficiently to enhance returns.'
            },
            # Green: adequate and stable/improving
            {
                'condition': lambda v, g: 0.10 <= v < 0.30 and g >= 0,
                'flag': 'green',
                'message': 'Adequate cash flow to debt ratio. The company can repay 10–30% of its debt each year from operations, providing a reasonable cushion.'
            },
            # Green: good
            {
                'condition': lambda v, g: 0.30 <= v <= 0.50,
                'flag': 'green',
                'message': 'Good cash flow to debt coverage. The company could repay 30–50% of total debt within a year from operating cash flow.'
            },
        ],

        # RETURN RATIOS
        'ROE': [
            # Negative: loss or negative equity
            {
                'condition': lambda v, g: v < 0,
                'flag': 'red',
                'message': 'Return on equity is negative. The company is either losing money or its equity base is negative. This signals financial distress or insolvency.'
            },
            # Very weak and worsening
            {
                'condition': lambda v, g: 0 <= v < 0.05 and g < 0,
                'flag': 'red',
                'message': 'ROE is below 5% and declining. The company is generating almost no return for shareholders, and the trend is worsening.'
            },
            # Very weak but improving
            {
                'condition': lambda v, g: 0 <= v < 0.05 and g >= 0,
                'flag': 'yellow',
                'message': 'ROE is still below 5%, but improving. The company is gradually increasing returns to shareholders, though it remains highly inefficient.'
            },
            # Below average
            {
                'condition': lambda v, g: 0.05 <= v < 0.10 and g < 0,
                'flag': 'yellow',
                'message': 'ROE is between 5% and 10% and declining. The company is already below average and losing ground further.'
            },
            {
                'condition': lambda v, g: 0.05 <= v < 0.10 and g >= 0,
                'flag': 'yellow',
                'message': 'ROE is between 5% and 10% but improving. The company is below average but gradually becoming more productive with shareholder capital.'
                },
            # Extraordinarily high – possibly unsustainable
            {
                'condition': lambda v, g: v > 0.30,
                'flag': 'blue',
                'message': 'ROE is above 30%. While this may indicate exceptional profitability, it could also be driven by high financial leverage or one-time gains. Such high returns are rarely sustainable; investigate the source.'
            },
            # Healthy
            {
                'condition': lambda v, g: 0.10 <= v < 0.20,
                'flag': 'green',
                'message': 'ROE is in a healthy range (10–20%). The company is generating solid returns on shareholder equity, indicating good profitability and capital management.'
            },
            # Excellent
            {
                'condition': lambda v, g: 0.20 <= v <= 0.30,
                'flag': 'green',
                'message': 'Excellent ROE (20–30%). The company is highly profitable relative to its equity, likely benefiting from a strong competitive moat or efficient operations.'
            },
        ],

        'ROA': [
            # Negative: loss
            {
                'condition': lambda v, g: v < 0,
                'flag': 'red',
                'message': 'Return on assets is negative. The company is losing money, meaning its assets are destroying value rather than creating it.'
            },
            # Very low and worsening
            {
                'condition': lambda v, g: 0 <= v < 0.03 and g < 0,
                'flag': 'red',
                'message': 'ROA is below 3% and falling. The company is barely generating any profit from its assets, and the trend is negative.'
            },
            # Very low but improving
            {
                'condition': lambda v, g: 0 <= v < 0.03 and g >= 0,
                'flag': 'yellow',
                'message': 'ROA is still below 3%, but improving. The company is gradually becoming more efficient at using its assets to generate profit.'
            },
            # Moderate
            {
                'condition': lambda v, g: 0.03 <= v < 0.05 and g < 0,
                'flag': 'yellow',
                'message': 'ROA is between 3% and 5% and declining. The company is already below average in asset efficiency and losing ground further.'
            },
            {
                'condition': lambda v, g: 0.03 <= v < 0.05 and g >= 0,
                'flag': 'yellow',
                'message': 'ROA is between 3% and 5% but improving. The company is still below average but gradually becoming more efficient at turning assets into profit.'
            },
            # Extraordinarily high
            {
                'condition': lambda v, g: v > 0.15,
                'flag': 'blue',
                'message': 'ROA is above 15%. This is unusually high and may result from one-time gains, minimal assets, or an extremely high-margin niche. Verify if this level can be maintained.'
            },
            # Good
            {
                'condition': lambda v, g: 0.05 <= v < 0.10,
                'flag': 'green',
                'message': 'ROA is solid (5–10%). The company uses its assets efficiently to generate profit, indicating good operational management.'
            },
            # Excellent
            {
                'condition': lambda v, g: 0.10 <= v <= 0.15,
                'flag': 'green',
                'message': 'Excellent ROA (10–15%). The company is highly efficient at converting assets into earnings, often a sign of a strong business model or asset-light operations.'
            },
        ],

        'ROCE': [
            # Negative: operating loss
            {
                'condition': lambda v, g: v < 0,
                'flag': 'red',
                'message': 'ROCE is negative. The company is losing money on its core operations, destroying capital rather than earning a return on it.'
            },
            # Very low and worsening
            {
                'condition': lambda v, g: 0 <= v < 0.08 and g < 0,
                'flag': 'red',
                'message': 'ROCE is below 8% and declining. This is typically below the cost of capital, meaning the company is destroying value for shareholders and debt holders.'
            },
            # Very low but improving
            {
                'condition': lambda v, g: 0 <= v < 0.08 and g >= 0,
                'flag': 'yellow',
                'message': 'ROCE is still below 8%, but improving. The company is moving toward generating returns above its cost of capital, but it is not there yet.'
            },
            # Moderate
            {
                'condition': lambda v, g: 0.08 <= v < 0.12 and g < 0,
                'flag': 'yellow',
                'message': 'ROCE is between 8% and 12% and declining. The company is near the cost of capital but losing ground, which may soon destroy value.'
            },
            {
                'condition': lambda v, g: 0.08 <= v < 0.12 and g >= 0,
                'flag': 'yellow',
                'message': 'ROCE is between 8% and 12% and improving. The company is close to earning its cost of capital and gradually moving toward value creation.'
            },
            # Extraordinarily high
            {
                'condition': lambda v, g: v > 0.25,
                'flag': 'blue',
                'message': 'ROCE is above 25%. While this suggests exceptional profitability, such high returns may be due to low capital intensity or one-time factors. Confirm sustainability.'
            },
            # Good
            {
                'condition': lambda v, g: 0.12 <= v < 0.20,
                'flag': 'green',
                'message': 'ROCE is healthy (12–20%). The company earns a return well above its cost of capital, indicating efficient use of long-term funds.'
            },
            # Excellent
            {
                'condition': lambda v, g: 0.20 <= v <= 0.25,
                'flag': 'green',
                'message': 'Excellent ROCE (20–25%). The company has a strong competitive advantage, generating high returns on the capital it employs.'
            },
        ],

        'ROIC': [
            # Negative: operating loss after tax
            {
                'condition': lambda v, g: v < 0,
                'flag': 'red',
                'message': 'ROIC is negative. The company is not generating enough after-tax operating profit to cover its cost of capital; it is destroying value.'
            },
            # Very low and worsening
            {
                'condition': lambda v, g: 0 <= v < 0.06 and g < 0,
                'flag': 'red',
                'message': 'ROIC is below 6% and falling. This is well below the typical cost of capital, meaning the company cannot earn its required return.'
            },
            # Very low but improving
            {
                'condition': lambda v, g: 0 <= v < 0.06 and g >= 0,
                'flag': 'yellow',
                'message': 'ROIC is still below 6%, but improving. The company is moving toward earning its cost of capital, but it still falls short.'
            },
            # Moderate
            {
                'condition': lambda v, g: 0.06 <= v < 0.10 and g < 0,
                'flag': 'yellow',
                'message': 'ROIC is between 6% and 10% and declining. The company is barely earning its cost of capital, and the trend is moving away from value creation.'
            },
            {
                'condition': lambda v, g: 0.06 <= v < 0.10 and g >= 0,
                'flag': 'yellow',
                'message': 'ROIC is between 6% and 10% but improving. The company is still close to its cost of capital, but the upward trend suggests it is starting to create value.'
            },
            # Extraordinarily high
            {
                'condition': lambda v, g: v > 0.20,
                'flag': 'blue',
                'message': 'ROIC is above 20%. This is remarkable, but such high returns are often due to a temporary market advantage or one-time factors. Verify the durability of this performance.'
            },
            # Good
            {
                'condition': lambda v, g: 0.10 <= v < 0.15,
                'flag': 'green',
                'message': 'ROIC is solid (10–15%). The company is generating returns above its cost of capital, indicating efficient deployment of both equity and debt.'
            },
            # Excellent
            {
                'condition': lambda v, g: 0.15 <= v <= 0.20,
                'flag': 'green',
                'message': 'Excellent ROIC (15–20%). The company has a strong moat and excellent capital allocation skills, consistently earning high returns on invested funds.'
            },
        ],

        # VALUATION AND DIVIDEND RATIOS
        'price_to_earnings': [
            # Red: negative earnings
            {
                'condition': lambda v, g: v <= 0,
                'flag': 'red',
                'message': 'P/E is negative because the company is losing money. The ratio is not meaningful and indicates the company is currently unprofitable.'
            },
            # Green: undervalued
            {
                'condition': lambda v, g: 0 < v <= 8 and g < 0,
                'flag': 'yellow',
                'message': 'P/E is very low and falling. This may indicate earnings are collapsing faster than the share price is adjusting — apparent cheapness masking fundamental deterioration.'
            },
            {
                'condition': lambda v, g: 0 < v <= 8 and g >= 0,
                'flag': 'green',
                'message': 'Low P/E (below 8) and stable or improving. The stock appears genuinely cheap relative to earnings with no deteriorating trend.'
            },
            # Yellow: fair value but rising
            {
                'condition': lambda v, g: 8 < v <= 15 and g >= 0,
                'flag': 'yellow',
                'message': 'P/E is in the fair value range (8–15) but rising. The stock is becoming more expensive relative to earnings, which may reduce future returns.'
            },
            # Green: fair value and stable/declining
            {
                'condition': lambda v, g: 15 < v <= 25 and g < 0,
                'flag': 'green',
                'message': 'P/E is within the typical fair value range (15–25) and stable or declining. The stock is reasonably priced.'
            },
            # Yellow: expensive but improving
            {
                'condition': lambda v, g: 25 < v <= 40 and g < 0,
                'flag': 'yellow',
                'message': 'P/E is high (25–40) but falling. The stock is still expensive, but the trend suggests it may be moving toward fair value.'
            },
            # Red: expensive and rising
            {
                'condition': lambda v, g: 25 < v <= 40 and g >= 0,
                'flag': 'red',
                'message': 'P/E is in the expensive range (25–40) and rising. The stock is becoming more overvalued, which increases downside risk.'
            },
            # Blue: extremely high
            {
                'condition': lambda v, g: v > 40,
                'flag': 'blue',
                'message': 'P/E is above 40, indicating extremely high growth expectations or a speculative bubble. Such valuations are rarely sustainable.'
            },
        ],

        'price_to_book': [
            # Red: negative book value
            {
                'condition': lambda v, g: v <= 0,
                'flag': 'red',
                'message': 'P/B is negative because the company has negative equity (liabilities exceed assets). The company is insolvent on paper.'
            },
            # Green: undervalued
            {
                'condition': lambda v, g: 0 < v <= 1,
                'flag': 'green',
                'message': 'Low P/B (below 1). The stock is trading below its book value, which may indicate undervaluation or concerns about asset quality.'
            },
            # Yellow: Below book value and still falling
            {
                'condition': lambda v, g: 0 < v <= 1 and g < 0,
                'flag': 'yellow',
                'message': 'P/B is below book value and still falling. The discount may reflect deteriorating asset quality or accelerating losses rather than genuine undervaluation.'
            },
            # Yellow: fair value but rising
            {
                'condition': lambda v, g: 1 < v <= 3 and g >= 0,
                'flag': 'yellow',
                'message': 'P/B is in the fair value range (1–3) but rising. The stock is becoming more expensive relative to its net assets.'
            },
            # Green: fair value and stable/declining
            {
                'condition': lambda v, g: 1 < v <= 3 and g < 0,
                'flag': 'green',
                'message': 'P/B is within the typical fair value range (1–3) and stable or declining. The stock is reasonably priced relative to book value.'
            },
            # Yellow: expensive but improving
            {
                'condition': lambda v, g: 3 < v <= 5 and g < 0,
                'flag': 'yellow',
                'message': 'P/B is high (3–5) but falling. The stock remains expensive, but the trend is toward more reasonable valuation.'
            },
            # Red: expensive and rising
            {
                'condition': lambda v, g: 3 < v <= 5 and g >= 0,
                'flag': 'red',
                'message': 'P/B is in the expensive range (3–5) and rising. The stock is becoming overvalued relative to its net assets.'
            },
            # Blue: extremely high
            {
                'condition': lambda v, g: v > 5,
                'flag': 'blue',
                'message': 'P/B is above 5, indicating investors are paying a huge premium over book value. This is common for asset‑light companies with strong intangibles, but it also increases downside risk.'
            },
        ],

        'price_to_sales': [
            # Green: undervalued
            {
                'condition': lambda v, g: v <= 1,
                'flag': 'green',
                'message': 'Low P/S (below 1). The stock is cheap relative to its sales, often indicating undervaluation or low market expectations.'
            },
            # Yellow: fair value but rising
            {
                'condition': lambda v, g: 1 < v <= 3 and g >= 0,
                'flag': 'yellow',
                'message': 'P/S is in the fair value range (1–3) but rising. The stock is becoming more expensive relative to revenue.'
            },
            # Green: fair value and stable/declining
            {
                'condition': lambda v, g: 1 < v <= 3 and g < 0,
                'flag': 'green',
                'message': 'P/S is within the typical fair value range (1–3) and stable or declining. The stock is reasonably priced relative to sales.'
            },
            # Yellow: expensive but improving
            {
                'condition': lambda v, g: 3 < v <= 5 and g < 0,
                'flag': 'yellow',
                'message': 'P/S is high (3–5) but falling. The stock remains expensive, but the trend is toward a more reasonable multiple.'
            },
            # Red: expensive and rising
            {
                'condition': lambda v, g: 3 < v <= 5 and g >= 0,
                'flag': 'red',
                'message': 'P/S is in the expensive range (3–5) and rising. The stock is becoming overvalued relative to sales.'
            },
            # Blue: extremely high
            {
                'condition': lambda v, g: v > 5,
                'flag': 'blue',
                'message': 'P/S is above 5, indicating very high growth expectations. Such valuations are common for early‑stage or hyper‑growth companies but carry substantial risk.'
            },
        ],
        'price_to_fcf': [
            {
                'condition': lambda v, g: v <= 0,
                'flag': 'red',
                'message': 'P/FCF is negative because free cash flow is negative. The company is not generating positive cash after investments, making the multiple meaningless.'
            },
            {
                'condition': lambda v, g: 0 < v <= 15,
                'flag': 'green',
                'message': 'Low P/FCF (below 15). The stock is cheap relative to its free cash flow, potentially undervalued.'
            },
            {
                'condition': lambda v, g: 15 < v <= 25 and g >= 0,
                'flag': 'yellow',
                'message': 'P/FCF is in the fair value range (15–25) but rising. The stock is becoming more expensive relative to cash flow.'
            },
            {
                'condition': lambda v, g: 15 < v <= 25 and g < 0,
                'flag': 'green',
                'message': 'P/FCF is within the typical fair value range (15–25) and stable or declining. Valuation is reasonable.'
            },
            {
                'condition': lambda v, g: 25 < v <= 35 and g < 0,
                'flag': 'yellow',
                'message': 'P/FCF is high (25–35) but falling. The stock remains expensive, but the trend is toward a more reasonable multiple.'
            },
            {
                'condition': lambda v, g: 25 < v <= 35 and g >= 0,
                'flag': 'red',
                'message': 'P/FCF is in the expensive range (25–35) and rising. Overvaluation risk is increasing.'
            },
            {
                'condition': lambda v, g: v > 35,
                'flag': 'blue',
                'message': 'P/FCF is above 35, indicating very high growth expectations or speculative pricing. Such multiples are rarely sustainable.'
            },
        ],
        'ev_to_ebit': [
            # Red: negative EBIT
            {
                'condition': lambda v, g: v <= 0,
                'flag': 'red',
                'message': 'EV/EBIT is negative because operating income is negative. The company is losing money from its core operations.'
            },
            # Green: undervalued
            {
                'condition': lambda v, g: 0 < v <= 10,
                'flag': 'green',
                'message': 'Low EV/EBIT (below 10). The company is trading at a modest multiple of operating profit, suggesting potential undervaluation.'
            },
            # Yellow: fair value but rising
            {
                'condition': lambda v, g: 10 < v <= 15 and g >= 0,
                'flag': 'yellow',
                'message': 'EV/EBIT is in the fair value range (10–15) but rising. The company is becoming more expensive relative to operating earnings.'
            },
            # Green: fair value and stable/declining
            {
                'condition': lambda v, g: 10 < v <= 15 and g < 0,
                'flag': 'green',
                'message': 'EV/EBIT is within the typical fair value range (10–15) and stable or declining. Valuation is reasonable.'
            },
            # Yellow: expensive but improving
            {
                'condition': lambda v, g: 15 < v <= 20 and g < 0,
                'flag': 'yellow',
                'message': 'EV/EBIT is high (15–20) but falling. The stock remains expensive, but the trend is toward a more reasonable multiple.'
            },
            # Red: expensive and rising
            {
                'condition': lambda v, g: 15 < v <= 20 and g >= 0,
                'flag': 'red',
                'message': 'EV/EBIT is in the expensive range (15–20) and rising. Overvaluation risk is increasing.'
            },
            # Blue: extremely high
            {
                'condition': lambda v, g: v > 20,
                'flag': 'blue',
                'message': 'EV/EBIT is above 20, indicating very high expectations or speculative pricing. Such multiples are rarely justified by fundamentals.'
            },
        ],
        'ev_to_sales': [
            # Green: undervalued
            {
                'condition': lambda v, g: v <= 1,
                'flag': 'green',
                'message': 'Low EV/Revenue (below 1). The company is cheap relative to its sales, often indicating undervaluation or low market expectations.'
            },
            # Yellow: fair value but rising
            {
                'condition': lambda v, g: 1 < v <= 3 and g >= 0,
                'flag': 'yellow',
                'message': 'EV/Revenue is in the fair value range (1–3) but rising. The company is becoming more expensive relative to sales.'
            },
            # Green: fair value and stable/declining
            {
                'condition': lambda v, g: 1 < v <= 3 and g < 0,
                'flag': 'green',
                'message': 'EV/Revenue is within the typical fair value range (1–3) and stable or declining. Valuation appears reasonable.'
            },
            # Yellow: expensive but improving
            {
                'condition': lambda v, g: 3 < v <= 5 and g < 0,
                'flag': 'yellow',
                'message': 'EV/Revenue is high (3–5) but falling. The stock remains expensive, but the trend is toward a more reasonable multiple.'
            },
            # Red: expensive and rising
            {
                'condition': lambda v, g: 3 < v <= 5 and g >= 0,
                'flag': 'red',
                'message': 'EV/Revenue is in the expensive range (3–5) and rising. The company is becoming overvalued relative to sales.'
            },
            # Blue: extremely high
            {
                'condition': lambda v, g: v > 5,
                'flag': 'blue',
                'message': 'EV/Revenue is above 5, indicating very high growth expectations. This is common for early‑stage or hyper‑growth companies but carries substantial risk.'
            },
        ],
        'ev_to_fcf': [
            {
                'condition': lambda v, g: v <= 0,
                'flag': 'red',
                'message': 'EV/FCF is negative because free cash flow is negative. The company is not generating positive cash after investments, making the multiple meaningless.'
            },
            {
                'condition': lambda v, g: 0 < v <= 15,
                'flag': 'green',
                'message': 'Low EV/FCF (below 15). The company is cheap relative to its free cash flow, suggesting potential undervaluation or low expectations.'
            },
            {
                'condition': lambda v, g: 15 < v <= 25 and g >= 0,
                'flag': 'yellow',
                'message': 'EV/FCF is in the fair value range (15–25) but rising. The company is becoming more expensive relative to its cash generation.'
            },
            {
                'condition': lambda v, g: 15 < v <= 25 and g < 0,
                'flag': 'green',
                'message': 'EV/FCF is within the typical fair value range (15–25) and stable or declining. Valuation appears reasonable.'
            },
            {
                'condition': lambda v, g: 25 < v <= 35 and g < 0,
                'flag': 'yellow',
                'message': 'EV/FCF is high (25–35) but falling. The company remains expensive, but the trend is toward a more reasonable multiple.'
            },
            {
                'condition': lambda v, g: 25 < v <= 35 and g >= 0,
                'flag': 'red',
                'message': 'EV/FCF is in the expensive range (25–35) and rising. Overvaluation risk is increasing.'
            },
            {
                'condition': lambda v, g: v > 35,
                'flag': 'blue',
                'message': 'EV/FCF is above 35, indicating very high growth expectations or speculative pricing. Such multiples are rarely sustainable.'
            },
        ],
        'dividend_yield': [
            # Blue: no dividend or extremely low
            {
                'condition': lambda v, g: v < 0.02,
                'flag': 'blue',
                'message': 'Dividend yield is below 2%, which is very low. The company may be reinvesting most profits for growth, or it may not prioritize returning cash to shareholders.'
            },
            # Green: moderate yield
            {
                'condition': lambda v, g: 0.02 <= v <= 0.04,
                'flag': 'green',
                'message': 'Dividend yield is moderate (2–4%). This is typical for mature, stable companies that balance payouts with reinvestment.'
            },
            # Yellow: high but rising
            {
                'condition': lambda v, g: 0.04 < v <= 0.06 and g >= 0,
                'flag': 'yellow',
                'message': 'Dividend yield is high (4–6%) and rising. This may be attractive for income, but a rising yield can also signal a falling share price or unsustainable payouts.'
            },
            # Green: high but stable/declining
            {
                'condition': lambda v, g: 0.04 < v <= 0.06 and g < 0,
                'flag': 'green',
                'message': 'Dividend yield is high (4–6%) and stable or declining, suggesting a healthy, well‑covered dividend that the market trusts.'
            },
            # Yellow: very high but improving (i.e., yield falling)
            {
                'condition': lambda v, g: 0.06 < v <= 0.08 and g < 0,
                'flag': 'yellow',
                'message': 'Dividend yield is very high (6–8%) but falling, which may indicate the stock price is recovering or the dividend is being reduced. Caution is warranted.'
            },
            # Red: very high and rising
            {
                'condition': lambda v, g: 0.06 < v <= 0.10 and g >= 0,
                'flag': 'red',
                'message': 'Dividend yield is very high (6–10%) and still rising. This often signals market concern about the sustainability of the dividend or a falling share price.'
            },
            # Red: extremely high
            {
                'condition': lambda v, g: v > 0.10,
                'flag': 'red',
                'message': 'Dividend yield is above 10%, which is extremely high and usually unsustainable. The market likely expects a dividend cut or the company is in distress.'
            },
        ],

        'dividend_payout_ratio': [
            # Red: negative earnings but still paying dividends
            {
                'condition': lambda v, g: v < 0,
                'flag': 'red',
                'message': 'The company has negative earnings but is still paying dividends. This is unsustainable and likely financed by debt or asset sales.'
            },
            # Green: conservative payout
            {
                'condition': lambda v, g: 0 <= v <= 0.30,
                'flag': 'green',
                'message': 'Conservative dividend payout (below 30%). The company retains most earnings for growth, which is healthy for long‑term value creation.'
            },
            # Green: balanced payout
            {
                'condition': lambda v, g: 0.30 < v <= 0.60,
                'flag': 'green',
                'message': 'Balanced dividend payout (30–60%). The company returns a fair portion of earnings to shareholders while keeping enough to reinvest.'
            },
            # Yellow: high but improving (i.e., payout falling)
            {
                'condition': lambda v, g: 0.60 < v <= 0.80 and g < 0,
                'flag': 'yellow',
                'message': 'Dividend payout is high (60–80%) but decreasing. The company is moving toward a more sustainable level, but it still pays out a large share of earnings.'
            },
            # Yellow: high and rising
            {
                'condition': lambda v, g: 0.60 < v <= 0.80 and g >= 0,
                'flag': 'yellow',
                'message': 'Dividend payout is high (60–80%) and rising. The company is distributing an increasing share of earnings, leaving less for reinvestment and future growth.'
            },
            # Red: very high and rising
            {
                'condition': lambda v, g: 0.80 < v <= 1.0 and g >= 0,
                'flag': 'red',
                'message': 'Dividend payout is above 80% and rising. The company is paying out nearly all its earnings, leaving almost no buffer for downturns or investment.'
            },
            # Red: very high but falling
            {
                'condition': lambda v, g: 0.80 < v <= 1.0 and g < 0,
                'flag': 'red',
                'message': 'Dividend payout is above 80% but decreasing. While the trend is improving, the company still pays out far too much of its earnings, risking a dividend cut.'
            },
            # Red: above 100% – unsustainable
            {
                'condition': lambda v, g: v > 1.0,
                'flag': 'red',
                'message': 'Dividend payout exceeds 100% of earnings. The company is paying more in dividends than it earns, which is unsustainable and will force a cut or require borrowing.'
            },
        ]
    }

    def __init__(self, name: str):
        super().__init__(name)

    def evaluate(self, metric_name, year, quarter, growth_mode='yoy_same_quarter'):
        value = self.output[year][quarter].get(metric_name)
        growth = None

        if quarter == 'FY':
            base_year = year - 1
            growth = self.calculate_yoy_growth(base_year, year, metric_name)

        elif quarter in ['Q1', 'Q2', 'Q3', 'Q4']:
            quarter_no = int(quarter[-1])

            if growth_mode == 'yoy_same_quarter':
                # Same quarter prior year — removes seasonality
                growth = self.calculate_qoq_growth(
                    base_year=year - 1,
                    base_quarter=quarter,
                    compare_year=year,
                    compare_quarter=quarter,
                    metric_name=metric_name
                )

            elif growth_mode == 'sequential':
                if quarter_no == 1:
                    # Q1 has no prior quarter in same year
                    # Fall back to Q4 of prior year
                    growth = self.calculate_qoq_growth(
                        base_year=year - 1,
                        base_quarter='Q4',
                        compare_year=year,
                        compare_quarter=quarter,
                        metric_name=metric_name
                    )
                else:
                    prev_quarter = f'Q{quarter_no - 1}'
                    growth = self.calculate_qoq_growth(
                        base_year=year,
                        base_quarter=prev_quarter,
                        compare_year=year,
                        compare_quarter=quarter,
                        metric_name=metric_name
                    )

        rules = self.RULES.get(metric_name, [])
        for rule in rules:
            if rule['condition'](value, growth):
                return {
                    'flag': rule['flag'],
                    'message': rule['message'],
                    'value': value,
                    'growth': growth
                }

    def cross_check_liquidity(self, year, quarter):
    
        current = self.evaluate('current_ratio', year, quarter)
        quick = self.evaluate('quick_ratio', year, quarter)
        cash = self.evaluate('cash_ratio', year, quarter)

        current_flag = current['flag'] if current else None
        quick_flag = quick['flag'] if quick else None
        cash_flag = cash['flag'] if cash else None

        results = []
        if all(f == 'red' for f in [current_flag, quick_flag, cash_flag]):
            results.append({
                'flag': 'red',
                'message': 'All three liquidity metrics are in red simultaneously — genuine short-term solvency risk.'
            })
        if current_flag == 'green' and cash_flag == 'red':
            results.append({
                'flag': 'yellow',
                'message': 'Current ratio is healthy but cash is thin — liquidity depends on inventory conversion or receivables collection speed.'
            })

        return results if results else None

    def cross_check_solvency(self, year, quarter):
    
        de = self.evaluate('debt_to_equity', year, quarter)
        da = self.evaluate('debt_to_asset', year, quarter)
        em = self.evaluate('equity_multiplier', year, quarter)
        ic = self.evaluate('interest_coverage', year, quarter)

        de_flag = de['flag'] if de else None
        da_flag = da['flag'] if da else None
        em_flag = em['flag'] if em else None
        ic_flag = ic['flag'] if ic else None
        de_value = de['value'] if de else None

        results = []
        
        # TENSION 1: High leverage + insufficient earnings to service it
        # The most dangerous solvency combination — stretched on paper AND operationally failing
        if de_flag == 'red' and ic_flag == 'red':
            results.append({
                'flag': 'red',
                'message': 'Critical solvency risk. High debt burden combined with insufficient earnings to cover interest expense — the company cannot service its debt from operations.'
            })
        
        # TENSION 2: High leverage but earnings comfortably cover it
        # Common in Nigerian manufacturing and telecoms — misleading if read in isolation
        if de_flag == 'red' and ic_flag == 'green':
            results.append({
                'flag': 'yellow',
                'message': 'Leverage is high but interest coverage is strong. The company carries significant debt but generates enough operating income to service it comfortably. Monitor whether earnings sustain this buffer.'
            })
        
        # TENSION 3: Extreme leverage + strong coverage (edge case worth isolating)
        # D/E above 4.0 is a different beast even if coverage looks fine
        if de_flag == 'red' and de_value >= 4.0 and ic_flag in ['yellow', 'green']:
            results.append({
                'flag': 'red',
                'message': 'Debt-to-equity is extreme (above 4x). Even with adequate interest coverage, this level of leverage leaves the company structurally fragile — any earnings shock or refinancing risk could trigger insolvency.'
            })
        
        # TENSION 4: Debt-to-assets and equity multiplier disagree
        # They measure the same structural reality — disagreement signals unusual balance sheet composition
        if da_flag == 'red' and em_flag == 'green':
            results.append({
                'flag': 'yellow',
                'message': 'Debt-to-assets signals high leverage but equity multiplier reads conservative. This disagreement suggests unusual balance sheet composition — likely significant non-debt liabilities such as trade payables or deferred obligations inflating total liabilities. Investigate further.'
            })
        
        # TENSION 5: All solvency metrics red simultaneously
        # Escalated signal — genuine structural insolvency risk
        if all(f == 'red' for f in [de_flag, da_flag, em_flag, ic_flag]):
            results.append({
                'flag': 'red',
                'message': 'All four solvency metrics are simultaneously in distress. The company is over-leveraged, asset-heavy on debt, and cannot cover interest from earnings. This is a structural insolvency signal requiring immediate attention.'
            })
        
        # TENSION 6: Capital underutilization — both extremes green/blue
        if de_flag == 'blue' and ic_flag == 'blue':
            results.append({
                'flag': 'blue',
                'message': 'Zero debt and extremely high interest coverage simultaneously. The company is maximally conservative — no leverage risk whatsoever, but significant potential returns are being left on the table by refusing to deploy cheap debt.'
            })
        
        # No meaningful tension detected
        return results if results else None


    def cross_check_efficiency(self, year, quarter):
    
        dso = self.evaluate('days_sales_outstanding', year, quarter)
        inv_days = self.evaluate('inventory_days', year, quarter)
        pay_days = self.evaluate('payables_days', year, quarter)

        dso_flag = dso['flag'] if dso else None
        inv_flag = inv_days['flag'] if inv_days else None
        pay_flag = pay_days['flag'] if pay_days else None

        results = []

        # TENSION 1: Entire working capital cycle is dysfunctional
        if dso_flag == 'red' and inv_flag == 'red' and pay_flag == 'red':
            results.append({
                'flag': 'red',
                'message': 'The entire cash conversion cycle is broken. Inventory is not moving, customers are not paying, and the company is also failing to manage supplier payments. Working capital is under severe stress from all three directions simultaneously.'
            })

        # TENSION 2: Slow collections AND fast supplier payment — cash destruction
        if dso_flag == 'red' and pay_flag in ['blue']:
            results.append({
                'flag': 'red',
                'message': 'The company collects from customers very slowly but pays suppliers extremely quickly. It is financing its customers with its own cash while simultaneously giving up free supplier credit — a capital destruction pattern that will rapidly drain liquidity.'
            })

        # TENSION 3: Slow collections AND slow payment — cycle dysfunction without the offset benefit
        if dso_flag == 'red' and pay_flag == 'red':
            results.append({
                'flag': 'yellow',
                'message': 'Collections are slow and supplier payments are also being stretched. While delayed payables provide some cash flow relief, this is a sign of a dysfunctional working capital cycle — not a managed strategy. Supplier relationships are at risk.'
            })

        # TENSION 4: Stock not moving AND customers not paying — severe cash cycle breakdown
        if inv_flag == 'red' and dso_flag == 'red':
            results.append({
                'flag': 'red',
                'message': 'Inventory is accumulating unsold and receivables are not being collected. Cash is trapped at both ends of the operating cycle simultaneously, creating severe working capital pressure.'
            })

        # TENSION 5: Inventory moving fast but collections are slow — aggressive credit selling
        if inv_flag == 'blue' and dso_flag == 'red':
            results.append({
                'flag': 'yellow',
                'message': 'Inventory is clearing extremely fast but collections are very slow. The company may be offering aggressive credit terms just to move product — revenue is being booked but cash is not arriving, which distorts earnings quality.'
            })

        # TENSION 6: All three metrics green or better — confirm healthy cycle
        if all(f in ['green', 'blue'] for f in [dso_flag, inv_flag, pay_flag] if f is not None):
            results.append({
                'flag': 'green',
                'message': 'The full cash conversion cycle is healthy. Inventory moves quickly, customers pay promptly, and supplier payment terms are well managed. Working capital is being deployed efficiently.'
            })

        return results if results else None

    def cross_check_cashflow(self, year, quarter):

        eq = self.evaluate('earnings_quality_ratio', year, quarter)
        fcf_ni = self.evaluate('fcf_to_net_income', year, quarter)
        fcf_m = self.evaluate('fcf_margin', year, quarter)
        capex = self.evaluate('capex_to_revenue', year, quarter)
        ocf_ic = self.evaluate('ocf_interest_coverage_ratio', year, quarter)

        eq_flag = eq['flag'] if eq else None
        fcf_ni_flag = fcf_ni['flag'] if fcf_ni else None
        fcf_m_flag = fcf_m['flag']  if fcf_m  else None
        capex_flag = capex['flag']  if capex  else None
        ocf_ic_flag = ocf_ic['flag'] if ocf_ic else None

        results = []

        # TENSION 1: Double earnings quality failure
        if eq_flag == 'red' and fcf_ni_flag == 'red':
            results.append({
                'flag': 'red',
                'message': 'Profit is backed by neither operating cash flow nor free cash flow. The income statement is fully detached from cash reality — reported earnings are not translating into any form of real cash generation.'
            })

        # TENSION 2: Operating cash healthy but FCF negative — capex consuming everything
        if eq_flag == 'green' and fcf_ni_flag == 'red':
            results.append({
                'flag': 'yellow',
                'message': 'Operating cash flow is healthy and backs reported profit, but free cash flow is negative. Capital expenditure is consuming all operating cash generated. The business generates real cash but immediately reinvests it — monitor whether this capex is growth investment or maintenance necessity.'
            })

        # TENSION 3: Negative FCF confirmed by extreme capex — heavy investment mode
        if fcf_m_flag == 'red' and capex_flag == 'red':
            results.append({
                'flag': 'red',
                'message': 'Free cash flow margin is negative and capital expenditure is extremely high relative to revenue. The company is in heavy investment mode with no free cash cushion — it is entirely dependent on external financing to fund operations and growth simultaneously.'
            })

        # TENSION 4: Strong operating cash but capex destroys all of it
        if eq_flag == 'blue' and fcf_ni_flag == 'red':
            results.append({
                'flag': 'yellow',
                'message': 'Operating cash flow far exceeds reported profit, signaling very strong cash generation quality. However free cash flow is negative — capital expenditure is entirely consuming and exceeding the operating cash surplus. Investigate whether this capex represents a strategic growth cycle or a structural cash drain.'
            })

        # TENSION 5: Healthy operations but strangled by debt financing costs
        if (eq_flag in ['green', 'blue']) and ocf_ic_flag == 'red':
            results.append({
                'flag': 'red',
                'message': 'Core operations generate healthy cash flow relative to earnings, but the business is structurally over-leveraged. Operating cash flow is insufficient to comfortably cover interest obligations. The company is trapped in a debt cycle where daily cash generation is entirely swallowed up by financiers.'
            })

        return results if results else None

    def cross_check_returns(self, year, quarter):

        roe  = self.evaluate('ROE', year, quarter)
        roa  = self.evaluate('ROA', year, quarter)
        roce = self.evaluate('ROCE', year, quarter)
        roic = self.evaluate('ROIC', year, quarter)

        roe_flag  = roe['flag']  if roe  else None
        roa_flag  = roa['flag']  if roa  else None
        roce_flag = roce['flag'] if roce else None
        roic_flag = roic['flag'] if roic else None

        results = []

        # TENSION 1: High shareholder returns but poor asset efficiency — leverage doing the work
        if roe_flag == 'green' and roa_flag == 'red':
            results.append({
                'flag': 'yellow',
                'message': 'ROE is strong but ROA is weak. Shareholder returns are not coming from efficient asset use — financial leverage is amplifying returns artificially. If debt costs rise or earnings dip, ROE will collapse rapidly.'
            })

        # TENSION 2: Poor shareholder returns despite efficient capital employment — financing or tax drag
        if roe_flag == 'red' and roce_flag == 'green':
            results.append({
                'flag': 'yellow',
                'message': 'ROCE is healthy but ROE is poor. The core business deploys capital efficiently, but returns are being consumed before reaching shareholders — likely by high financing costs, an aggressive tax burden, or both.'
            })

        # TENSION 3: Strong operating returns destroyed by tax or invested capital treatment
        if roce_flag == 'green' and roic_flag == 'red':
            results.append({
                'flag': 'yellow',
                'message': 'ROCE is strong but ROIC is weak. Operating returns look healthy but after-tax returns on invested capital are poor. The tax burden or debt structure is destroying value that operations are generating.'
            })

        # TENSION 4: Complete capital destruction across all levels
        if all(f == 'red' for f in [roe_flag, roa_flag, roce_flag, roic_flag]):
            results.append({
                'flag': 'red',
                'message': 'All four return metrics are simultaneously in distress. The company is destroying value at every level of the capital structure — operations, assets, capital employed, and invested capital. This is a fundamental business viability signal, not a temporary fluctuation.'
            })

        # TENSION 5: Leverage manufacturing returns — most dangerous DuPont distortion
        if roe_flag == 'blue' and roa_flag == 'red':
            results.append({
                'flag': 'red',
                'message': 'ROE is extraordinarily high but ROA is deeply negative. Leverage is not amplifying genuine returns — it is manufacturing the appearance of shareholder value while the underlying asset base destroys value. This is a structural fragility that will unravel under any earnings or refinancing shock.'
            })

        return results if results else None

    def cross_check_valuation(self, year, quarter):

        pe = self.evaluate('price_to_earnings', year, quarter)
        pb = self.evaluate('price_to_book', year, quarter)
        ps = self.evaluate('price_to_sales', year, quarter)
        pfcf = self.evaluate('p_to_fcf', year, quarter)
        ev_ebit = self.evaluate('ev_to_ebit', year, quarter)
        ev_s = self.evaluate('ev_to_sales', year, quarter)
        ev_fcf = self.evaluate('ev_to_fcf', year, quarter)
        dy = self.evaluate('dividend_yield', year, quarter)
        dpr = self.evaluate('dividend_payout_ratio', year, quarter)

        pe_flag = pe['flag'] if pe else None
        pb_flag = pb['flag'] if pb else None
        ps_flag = ps['flag'] if ps else None
        pfcf_flag = pfcf['flag'] if pfcf else None
        ev_ebit_flag = ev_ebit['flag'] if ev_ebit else None
        ev_s_flag = ev_s['flag'] if ev_s else None
        ev_fcf_flag = ev_fcf['flag'] if ev_fcf else None
        dy_flag = dy['flag'] if dy else None
        dpr_flag = dpr['flag'] if dpr else None

        results = []

        # TENSION 1: Cheap on earnings but expensive when debt is included
        if pe_flag == 'green' and ev_ebit_flag == 'red':
            results.append({
                'flag': 'yellow',
                'message': 'The stock appears inexpensive on a price-to-earnings basis but trades at an elevated enterprise value relative to operating income. The divergence indicates significant debt on the balance sheet is obscuring the true cost of acquiring the business. The earnings multiple alone understates the valuation risk.'
            })

        # TENSION 2: Overvalued + distress yield + unsustainable payout
        if pe_flag == 'red' and dy_flag == 'red' and dpr_flag == 'red':
            results.append({
                'flag': 'red',
                'message': 'The stock is trading at an elevated earnings multiple while dividend yield has reached distress levels and the payout ratio is unsustainable. The company is simultaneously overpriced and over-distributing earnings relative to what it generates. This combination reflects deteriorating financial discipline and materially elevated risk of a dividend reduction.'
            })

        # TENSION 3: Distress yield confirmed by unsustainable payout
        if dy_flag == 'red' and dpr_flag == 'red':
            results.append({
                'flag': 'red',
                'message': 'Dividend yield is at a level that signals market concern, and the payout ratio confirms the dividend is not covered by earnings at a sustainable level. The company is distributing more than it can afford to maintain. A dividend reduction is likely unless earnings recover materially.'
            })

        # TENSION 4: Genuinely attractive — cheap and sustainable dividend
        if pe_flag == 'green' and dy_flag == 'green' and dpr_flag == 'green':
            results.append({
                'flag': 'green',
                'message': 'The stock trades at a low earnings multiple while maintaining a sustainable dividend yield backed by a healthy payout ratio. Earnings are not fully distributed, leaving capacity for reinvestment. This combination represents a disciplined capital allocation profile at an undemanding valuation.'
            })

        # TENSION 5: Cheap on accounting earnings but expensive on cash flow
        if pe_flag == 'green' and pfcf_flag == 'red':
            results.append({
                'flag': 'yellow',
                'message': 'The stock is inexpensive relative to reported earnings but expensive relative to free cash flow. Reported profit is not converting into cash at a comparable rate, which suggests earnings quality is weak. The low price-to-earnings multiple may be misleading if cash generation does not improve.'
            })

        # TENSION 6: Price multiples cheap but EV multiples expensive — debt distortion
        if all(f == 'green' for f in [pe_flag, ps_flag, pb_flag] if f is not None) and \
        all(f == 'red' for f in [ev_ebit_flag, ev_s_flag, ev_fcf_flag] if f is not None):
            results.append({
                'flag': 'yellow',
                'message': 'All price-based multiples indicate the stock is inexpensive, but all enterprise value multiples signal overvaluation. The divergence is explained by a heavy debt load that inflates enterprise value without affecting the share price directly. An acquirer of this business would pay a materially higher price than the equity market implies.'
            })

        return results if results else None

    def cross_check_all(self, year, quarter):

        # ── SINGLE CATEGORY CROSS-CHECKS ──────────────────────────────────────
        single_category = {
            'liquidity' : self.cross_check_liquidity(year, quarter),
            'solvency' : self.cross_check_solvency(year, quarter),
            'efficiency' : self.cross_check_efficiency(year, quarter),
            'cashflow' : self.cross_check_cashflow(year, quarter),
            'returns' : self.cross_check_returns(year, quarter),
            'valuation' : self.cross_check_valuation(year, quarter),
        }

        # ── CROSS CATEGORY TENSIONS ───────────────────────────────────────────
        current = self.evaluate('current_ratio', year, quarter)
        cash = self.evaluate('cash_ratio', year, quarter)
        inv_days = self.evaluate('inventory_days', year, quarter)
        dso = self.evaluate('days_sales_outstanding', year, quarter)
        de = self.evaluate('debt_to_equity', year, quarter)
        npm = self.evaluate('net_profit_margin', year, quarter)
        opm = self.evaluate('operating_profit_margin', year, quarter)
        em = self.evaluate('equity_multiplier', year, quarter)
        roe = self.evaluate('ROE', year, quarter)
        eq = self.evaluate('earnings_quality_ratio', year, quarter)
        pe = self.evaluate('price_to_earnings', year, quarter)

        current_flag = current['flag'] if current else None
        cash_flag = cash['flag'] if cash else None
        inv_flag = inv_days['flag'] if inv_days else None
        dso_flag = dso['flag'] if dso else None
        de_flag = de['flag'] if de else None
        npm_flag = npm['flag'] if npm else None
        opm_flag = opm['flag'] if opm else None
        em_flag = em['flag'] if em else None
        roe_flag = roe['flag'] if roe else None
        eq_flag = eq['flag'] if eq else None
        pe_flag = pe['flag'] if pe else None

        cross_category = []

        # TENSION 1: Liquidity × Efficiency
        # Current ratio healthy but built on unsold stock not real cash
        if current_flag == 'green' and inv_flag == 'red':
            cross_category.append({
                'categories': ['liquidity', 'efficiency'],
                'flag': 'yellow',
                'message': 'Current ratio appears healthy but inventory days are critically high. Short-term liquidity is supported by unsold stock rather than cash or receivables. If inventory cannot be converted to sales, the liquidity position will deteriorate rapidly.'
            })

        # TENSION 2: Liquidity × Efficiency
        # Cash thin and collections slow simultaneously
        if cash_flag == 'red' and dso_flag == 'red':
            cross_category.append({
                'categories': ['liquidity', 'efficiency'],
                'flag': 'red',
                'message': 'Cash reserves are critically low and receivables collection is severely delayed simultaneously. The company has neither adequate cash on hand nor the ability to convert outstanding invoices into cash quickly. This is a acute short-term liquidity stress signal.'
            })

        # TENSION 3: Solvency × Profitability
        # High leverage and collapsing margins — debt cannot be serviced
        if de_flag == 'red' and npm_flag == 'red':
            cross_category.append({
                'categories': ['solvency', 'profitability'],
                'flag': 'red',
                'message': 'Debt-to-equity is at a distress level while net profit margins are simultaneously weak. The company carries a heavy debt burden but lacks the profitability to generate sufficient earnings to service it. This combination materially elevates insolvency risk.'
            })

        # TENSION 4: Solvency × Profitability
        # Stretched structure but healthy operations — financing not operations is the problem
        if de_flag == 'red' and opm_flag == 'green':
            cross_category.append({
                'categories': ['solvency', 'profitability'],
                'flag': 'yellow',
                'message': 'Debt-to-equity signals an overleveraged capital structure, but operating profit margin is strong. The core business generates healthy returns from operations — the solvency risk originates from financing decisions, not operational weakness. Deleveraging would materially improve the risk profile.'
            })

        # TENSION 5: Solvency × Return
        # Leverage manufacturing shareholder returns not genuine performance
        if em_flag == 'red' and roe_flag == 'green':
            cross_category.append({
                'categories': ['solvency', 'returns'],
                'flag': 'yellow',
                'message': 'Equity multiplier indicates the company is highly leveraged, yet return on equity appears strong. The ROE is being amplified by financial leverage rather than genuine operational performance. If debt costs rise or earnings compress, shareholder returns will deteriorate sharply.'
            })

        # TENSION 6: Efficiency × Cash flow
        # Slow collections and profit not backed by cash — working capital distorting earnings
        if dso_flag == 'red' and eq_flag == 'red':
            cross_category.append({
                'categories': ['efficiency', 'cashflow'],
                'flag': 'red',
                'message': 'Receivables collection is severely delayed and operating cash flow does not support reported profit simultaneously. Slow collections are preventing earnings from converting into cash, which means reported profitability overstates the true financial position. Working capital management is the primary source of earnings distortion.'
            })

        # TENSION 7: Valuation × Profitability
        # Cheap multiple but margins collapsing — value trap not opportunity
        if pe_flag == 'green' and npm_flag == 'red':
            cross_category.append({
                'categories': ['valuation', 'profitability'],
                'flag': 'yellow',
                'message': 'The stock trades at a low price-to-earnings multiple, but net profit margins are in distress. The apparent cheapness of the valuation reflects deteriorating profitability rather than genuine undervaluation. Unless margins recover, earnings will continue to decline and the low multiple will prove misleading.'
            })

        # TENSION 8: Valuation × Return
        # Cheap on earnings but returns on equity are poor — cheap for a reason
        if pe_flag == 'green' and roe_flag == 'red':
            cross_category.append({
                'categories': ['valuation', 'returns'],
                'flag': 'yellow',
                'message': 'The stock appears inexpensive relative to reported earnings, but return on equity is poor. The company is not generating adequate returns on shareholder capital, which justifies the low market multiple. The valuation discount reflects structural underperformance rather than a mispricing opportunity.'
            })

        return {
            'single_category': single_category,
            'cross_category' : cross_category if cross_category else None
        }